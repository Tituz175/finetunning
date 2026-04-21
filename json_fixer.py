import json
import re

input_file = "structured_squad.jsonl"
output_file = "fixed.json"

with open(input_file, "r", encoding="utf-8") as f:
    data = f.read()

# Step 1: Extract JSON objects using regex
objects = re.findall(r'\{.*?\}(?=,?\s*\{|\s*\]|\s*$)', data, re.DOTALL)

clean_data = []

for obj in objects:
    try:
        parsed = json.loads(obj)
        clean_data.append(parsed)
    except json.JSONDecodeError as e:
        print("Skipping broken entry:", e)

# Step 2: Save clean JSON array
with open(output_file, "w", encoding="utf-8") as f:
    json.dump(clean_data, f, indent=2, ensure_ascii=False)

print(f"Fixed JSON saved to {output_file}")