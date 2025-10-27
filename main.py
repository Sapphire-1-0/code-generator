import os
import json
import pandas as pd
from generate_codes import add_codes_to_csv


def load_config(config_filename: str = "config.json") -> dict:

    script_dir = os.path.dirname(os.path.abspath(__file__))  # directory of main.py
    config_path = os.path.join(script_dir, config_filename)
    if not os.path.exists(config_path):
        raise FileNotFoundError(f"Configuration file not found: {config_path}")

    with open(config_path, "r") as f:
        return json.load(f)


def main():
    config = load_config()

    input_dir = config.get("input_dir", "input")
    output_dir = config.get("output_dir", "output")
    max_length = config.get("max_length", 8)
    file_column_map = config.get("files", {})

    script_dir = os.path.dirname(os.path.abspath(__file__))
    input_dir = os.path.join(script_dir, input_dir)
    output_dir = os.path.join(script_dir, output_dir)

    os.makedirs(output_dir, exist_ok=True)

    csv_files = [f for f in os.listdir(input_dir) if f.lower().endswith(".csv")]

    if not csv_files:
        print("⚠️ No CSV files found in input directory.")
        return

    for file_name in csv_files:
        input_path = os.path.join(input_dir, file_name)
        output_file = file_name.replace(".csv", "_with_codes.csv")
        output_path = os.path.join(output_dir, output_file)

        column_name = file_column_map.get(file_name)

        if not column_name:
            print(f"⚠️ Skipping '{file_name}' — no column name configured in config.json.")
            continue

        try:
            print(f"🧩 Processing '{file_name}' using column '{column_name}'")
            add_codes_to_csv(input_path, output_path, column_name, max_length)
        except Exception as e:
            print(f"❌ Error processing {file_name}: {e}")

    print("\n✅ All configured files processed successfully!")


if __name__ == "__main__":
    main()
