import pandas as pd
from typing import Dict
from src.utils import get_openai_client
from src.prompts import CLASSIFICATION_SYSTEM_PROMPT

client = get_openai_client()

def classify_item(text: str) -> Dict:
    messages = [
        {"role": "system", "content": CLASSIFICATION_SYSTEM_PROMPT},
        {"role": "user", "content": f"Item:\n{text}"}
    ]
    resp = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=messages,
        response_format={"type": "json_object"},
        temperature=0.2
    )
    return resp.choices[0].message.parsed

def add_classification(input_path: str, output_path: str) -> None:
    df = pd.read_csv(input_path)
    results = []

    for _, row in df.iterrows():
        info = classify_item(row["text"])
        combined = {**row.to_dict(), **info}
        results.append(combined)

    out_df = pd.DataFrame(results)
    out_df.to_csv(output_path, index=False)
    print(f"Saved classified data to {output_path}")