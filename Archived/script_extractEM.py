# Authored by Lori Ramey, Oct 2025,  using ChatGPT
# This script takes in 2 .csv files of student information, extracts the individual email addresses,
# then combines all unique emails into a single list, and outputs them to .csv
# in batches of 490 per column (for easy use in mass email actions).

# IN YOUR IDE USE THE RUN COMMAND TO EXECUTE THIS SCRIPT. UPDATE YOUR FILE PATHS FIRST.


import pandas as pd
import math

file1 = r"C:\Users\lori.ramey\Downloads\D180.csv"  # <-- YOUR FILE PATH HERE
file2 = r"C:\Users\lori.ramey\Downloads\D181.csv" # <-- YOUR FILE PATH HERE
email_column_name = "StudentEmail"   # <-- change this to match your CSV header exactly
output_file = r"C:\Users\lori.ramey\Downloads\merged_emails.csv" # <-- YOUR FILE PATH HERE
batch_size = 490

# === 1. Read CSVs ===
d180 = pd.read_csv(file1)
d181 = pd.read_csv(file2)

# === 2. Extract email columns ===
emails_180 = d180[email_column_name].dropna().astype(str).str.strip()
emails_181 = d181[email_column_name].dropna().astype(str).str.strip()

# === 3. Combine and deduplicate ===
all_emails = pd.Series(pd.concat([emails_180, emails_181]).unique())

# === 4. Split into columns of [batch_size] ===
num_batches = math.ceil(len(all_emails) / batch_size)
columns = {}

for i in range(num_batches):
    start = i * batch_size
    end = start + batch_size
    columns[f"Batch_{i+1}"] = all_emails.iloc[start:end].reset_index(drop=True)

# Combine into DataFrame
result = pd.concat(columns, axis=1)

# === 5. Export to CSV ===
result.to_csv(output_file, index=False)

print(f"✅ Done! Wrote {len(all_emails)} unique emails across {num_batches} columns to '{output_file}'.")


