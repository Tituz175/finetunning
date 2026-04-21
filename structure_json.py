import json
import re

def extract_reasoning_and_answer(output_text):
    # Split on "Final Answer:"
    parts = re.split(r'Final Answer:\s*', output_text, maxsplit=1)

    if len(parts) == 2:
        reasoning = parts[0].strip()
        answer = parts[1].strip()
    else:
        # fallback if format is broken
        reasoning = output_text.strip()
        answer = ""

    return reasoning, answer


def transform_dataset(data):
    new_data = []

    for item in data:
        instruction = item["instruction"]
        output = item["output"]

        reasoning, answer = extract_reasoning_and_answer(output)

        new_item = {
            "instruction": instruction,
            "reasoning": reasoning,
            "answer": answer
        }

        new_data.append(new_item)

    return new_data


# Example usage
with open("structured_squad.json", "r", encoding="utf-8") as f:
    data = json.load(f)

new_data = transform_dataset(data)

with open("output.json", "w", encoding="utf-8") as f:
    json.dump(new_data, f, indent=2, ensure_ascii=False)