import argparse
import os

from src.categorize import add_classification
from src.generate_tasks import add_tasks
from src.generate_report import generate_daily_report

def main():
    parser = argparse.ArgumentParser(
        description="AI Operations Workflow Assistant: classify messages, create tasks, and generate a daily report."
    )
    parser.add_argument(
        "--input",
        type=str,
        default="data/sample_inputs.csv",
        help="Path to input CSV with raw messages"
    )
    parser.add_argument(
        "--output",
        type=str,
        default="data/enriched_outputs.csv",
        help="Path to output CSV with enriched tasks"
    )
    parser.add_argument(
        "--report",
        type=str,
        default="data/daily_report.md",
        help="Path to output daily report (Markdown)"
    )

    args = parser.parse_args()

    os.makedirs(os.path.dirname(args.output), exist_ok=True)

    print("Step 1: Classifying messages...")
    add_classification(args.input, args.output)

    print("Step 2: Generating tasks...")
    add_tasks(args.output, args.output)

    print("Step 3: Generating daily report...")
    generate_daily_report(args.output, args.report)

    print("Done.")

if __name__ == "__main__":
    main()