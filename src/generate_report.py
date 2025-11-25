import pandas as pd
from src.utils import get_openai_client
from src.prompts import REPORT_SYSTEM_PROMPT

client = get_openai_client()

def build_stats_text(df: pd.DataFrame) -> str:
    total = len(df)
    by_category = df["category"].value_counts().to_dict() if "category" in df.columns else {}
    by_priority = df["priority"].value_counts().to_dict() if "priority" in df.columns else {}

    lines = [f"Total tasks: {total}", "\nBy category:"]
    for cat, cnt in by_category.items():
        lines.append(f"- {cat}: {cnt}")
    lines.append("\nBy priority:")
    for pr, cnt in by_priority.items():
        lines.append(f"- {pr}: {cnt}")

    return "\n".join(lines)

def build_tasks_preview(df: pd.DataFrame, max_rows: int = 30) -> str:
    cols = ["id", "timestamp", "category", "priority", "owner",
            "task_title", "task_description"]
    available_cols = [c for c in cols if c in df.columns]
    sample = df[available_cols].head(max_rows)
    return sample.to_csv(index=False)

def generate_daily_report(csv_path: str, output_path: str) -> None:
    df = pd.read_csv(csv_path)

    stats_text = build_stats_text(df)
    tasks_preview = build_tasks_preview(df)

    user_content = (
        "Here are today's tasks in CSV format:\n\n"
        f"{tasks_preview}\n\n"
        "And here are some aggregate stats:\n\n"
        f"{stats_text}\n\n"
        "Please write the daily operations report."
    )

    messages = [
        {"role": "system", "content": REPORT_SYSTEM_PROMPT},
        {"role": "user", "content": user_content}
    ]

    resp = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=messages,
        temperature=0.5
    )
    report_text = resp.choices[0].message.content

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(report_text)

    print(f"Saved daily report to {output_path}")