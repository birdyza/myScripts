import json
import sys

MAX_EMAIL_LENGTH = 250


def convert(input_path: str, output_path: str) -> None:
    with open(input_path, encoding="utf-8") as f:
        emails = [
            line.strip()
            for line in f
            if line.strip() and len(line.strip()) <= MAX_EMAIL_LENGTH
        ]

    data = [{"contains": email, "field": "FROM_EMAIL"} for email in emails]

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


if __name__ == "__main__":
    input_file = sys.argv[1] if len(sys.argv) > 1 else "blacklist_emails.txt"
    output_file = sys.argv[2] if len(sys.argv) > 2 else "blacklist_emails.json"
    convert(input_file, output_file)