import pandas as pd
import re
import os

def generate_code(name: str, max_length: int = 8) -> str:
    """
    Generate a compact uppercase code (max length including underscores).
    Example: 'American Continental Ins Co' -> 'AM_CON_IN'
    """
    if not name or not isinstance(name, str) or not name.strip():
        return ""

    # Clean input: remove parentheses and punctuation
    name = re.sub(r"\(.*?\)", "", name)             # remove parentheses
    name = re.sub(r"[^A-Za-z0-9\s]", "", name)      # remove punctuation
    words = name.split()

    # Skip filler words
    skip_words = {"the", "and", "of", "co", "company", "inc", "llc", "ltd", "insurance", "ins", "corp"}
    words = [w for w in words if w.lower() not in skip_words and not w.isdigit()]

    if not words:
        return ""

    parts = []
    for w in words:
        part = w[:3].upper()
        tentative = "_".join(parts + [part])
        if len(tentative) <= max_length:
            parts.append(part)
        else:
            break

    code = "_".join(parts)

    # Trim if still too long
    if len(code) > max_length:
        code = code[:max_length].rstrip("_")

    return code


def add_codes_to_csv(input_path: str, output_path: str, column_name: str, max_length: int):
    """
    Reads a CSV file, generates codes for the given column,
    and writes a new CSV with the codes added as the last column.
    """
    if not os.path.exists(input_path):
        raise FileNotFoundError(f" File not found: {input_path}")

    df = pd.read_csv(input_path)

    if column_name not in df.columns:
        raise ValueError(f"Column '{column_name}' not found in CSV. Available columns: {df.columns.tolist()}")

    # Generate codes for the specified column
    df["code"] = df[column_name].apply(lambda x: generate_code(str(x), max_length))

    # Ensure output directory exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    # Write the updated CSV
    df.to_csv(output_path, index=False)
    print(f"✅ Generated: {os.path.basename(output_path)}")
