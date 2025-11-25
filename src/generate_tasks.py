import pandas as pd
from typing import Dict
from src.utils import get_openai_client
from src.prompts import TASK_GENERATION_SYSTEM_PROMPT

client = get_openai_client()

def generate_task(row: pd.Series) -> Dict:
    content = (
        f"Message text:\n{row['text']}\n\n"
        f"Metadata:\n"
        f"- Source: {row.get('source', '')}\n"
        f"- Timestamp: {row.get('timestamp', '')}\n"
        f"- Sender: {row.get('sender', '')}\n"
        f"- Category: {row.get('category', '')}\n"
        f"- Priority: {row.get('priority', '')}\n"
        f"- Owner: {row.get('owner', '')}\n"
    )
    messages = [
        {"role": "system", "content": TASK_GENERATION_SYSTEM_PROMPT},
        {"role": "user", "content": content}
    ]
    resp = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=messages,
        response_format={"type": "json_object"},
        temperature=0.4
    )
    return resp.choices[0].message.parsed

def add_tasks(input_path: str, output_path: str) -> None:
    df = pd.read_csv(input_path)
    results = []

    for _, row in df.iterrows():
        task = generate_task(row)
        combined = {**row.to_dict(), **task}
        results.append(combined)

    out_df = pd.DataFrame(results)
    out_df.to_csv(output_path, index=False)
    print(f"Saved task-enriched data to {output_path}")