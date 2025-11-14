'''
This program extracts emails from .csv files and outputs a unified email list in alphabetical order,
removing any duplicate addresses, in batches of 490 (per column). Offers a basic GUI window.
Can import up to 3 .csv files.
Files must contain a column labeled "email"
Created by Lori Ramey in November 2025 under the BSD-3 clause license.
'''


import tkinter as tk
from tkinter import messagebox, filedialog
import tkinter.font as tkFont
import pandas as pd
import os
import subprocess
import platform
import math
import json
from datetime import datetime
import pyfiglet
import warnings
from pandas.errors import ParserWarning

warnings.simplefilter(action='ignore', category=ParserWarning)


# --------- GLOBAL CONFIG --------
CONFIG_FILE = "cohortemailer_config.json"
BATCH_SIZE = 490
EMAIL_COLUMN_KEYWORD = "email"  #as basis for auto-detect
MESSAGE = "DONE"
goodbye = pyfiglet.figlet_format(MESSAGE)


# ------- useful methods --------

# -- LOAD LAST FOLDER FROM CONFIG, IF EXISTS
def load_last_folder():
    if os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE, "r") as f:
            data = json.load(f)
            return data.get("last_folder", os.path.expanduser("~/Downloads"))
    return os.path.expanduser("~/Downloads")

# -- SAVE LAST FOLDER
def save_last_folder(folder):
    with open(CONFIG_FILE, "w") as f:
        json.dump({"last_folder": folder}, f)


# --------- GUI SETUP --------------
root = tk.Tk()
root.title("Cohort Emailer: D180/D181 Email Merge Tool")
root.geometry("800x700")
default_font = tkFont.Font(family="Arial", size=14, weight="bold")
root.option_add("*Font", default_font)


# --- Variables for GUI
file1_path = tk.StringVar()
file2_path = tk.StringVar()
file3_path = tk.StringVar()

last_folder = load_last_folder()

# --- functions for file selection -----

def select_file(var):
    path = filedialog.askopenfilename(initialdir=last_folder, title="Select CSV File", filetypes=[("CSV files", "*.csv")])
    if path:
        var.set(path)
        save_last_folder(os.path.dirname(path))


def merge_files(paths, BATCH_SIZE):
    try:
        valid_paths = [p for p in paths if p and os.path.exists(p)]
        if not valid_paths:
            return "❌ Please select at least one CSV file."

        all_emails_list = []

        for path in valid_paths:
            df = pd.read_csv(path, on_bad_lines='warn', engine='python')

        # -- helper function: detect email column:
        def detect_email_column(df):
            for col in df.columns:
                if EMAIL_COLUMN_KEYWORD in col.lower():
                    return col
            raise ValueError("No email column found in {os.path.basename(path)}")

        email_col = detect_email_column(df)
        emails = df[email_col].dropna().astype(str).str.strip()
        all_emails_list.append(emails)

        # -- combine both columns, alphabetize list, run de-dup
        all_emails = pd.Series(pd.concat(all_emails_list).unique())
        all_emails = all_emails.sort_values(ignore_index=True)

        num_batches = math.ceil(len(all_emails) / BATCH_SIZE)
        columns = {f"Batch_{i + 1}": all_emails[i * BATCH_SIZE:(i + 1) * BATCH_SIZE].reset_index(drop=True)
                   for i in range(num_batches)}

        result = pd.concat(columns,axis=1)

        #----save output---
        base_folder = os.path.dirname(valid_paths[0])
        timestamp = datetime.now().strftime("%Y-%m-%d")
        output_file = os.path.join(base_folder, f"merged_cohort_emails_{timestamp}.csv")

        result.to_csv(output_file, index=False)

        #--- logic for the "open this folder when done" button
        # Open folder after saving if option enabled
        if open_after_save.get():
            folder_path = os.path.dirname(output_file)

            if platform.system() == "Windows":
                os.startfile(folder_path)  # Windows only
            else:
                subprocess.Popen(["open", folder_path])  # Mac fallback


        ascii_success = r"""     
            ✅ EMAIL MERGE COMPLETE ✅
            """

        return (
                    ascii_success +
                    f"\n✔ {len(all_emails)} unique emails extracted\n"
                    f"✔ {num_batches} send-ready batches (490 max each)\n\n"
                    f"📁 Saved to:\n{output_file}\n"
            )


    except Exception as e:
        return f"⚠️ Error: {str(e)}"


    # ---- helper function that ties merge file function to the GUI
def handle_merge():
    paths = [file1_path.get(), file2_path.get(), file3_path.get()]
    message = merge_files(paths, BATCH_SIZE)
    result_label.config(text=message)
    merge_button.config(bg="green", fg="white")
    root.after(2000, lambda: merge_button.config(bg="SystemButtonFace", fg="black"))



def reset_fields():
    file1_path.set("")
    file2_path.set("")
    file3_path.set("")
    result_label.config(text="", bg="black", fg="lime")
    merge_button.config(bg="SystemButtonFace", fg="black")


#------------ UI LAYOUT --------
frame = tk.Frame(root, padx=20, pady=20)
frame.pack(fill="both", expand=True)

tk.Label(frame, text="Upload CSV files: ").grid(row=0, column=0, sticky="w")

instruction_label = tk.Label(
    frame,
    text='Your CSV must contain an email column labeled with some form of the word "email" (e.g., StudentEmail).',
    font=("Segoe UI", 11),
    fg="gray20",
    wraplength=500,
    justify="left",
)
instruction_label.grid(row=1, column=0, columnspan=2, sticky="w", pady=(0, 10))
tk.Label(frame, text="").grid(row=0, column=1)

tk.Button(frame, text="Upload File 1", command=lambda: select_file(file1_path)).grid(row=2, column=0, pady=5, sticky="w")
tk.Label(frame, textvariable=file1_path, fg="gray").grid(row=2, column=1, sticky="w")

tk.Button(frame, text="Upload File 2", command=lambda: select_file(file2_path)).grid(row=3, column=0, pady=5, sticky="w")
tk.Label(frame, textvariable=file2_path, fg="gray").grid(row=3, column=1, sticky="w")

tk.Button(frame, text="Upload File 3", command=lambda: select_file(file3_path)).grid(row=4, column=0, pady=5, sticky="w")
tk.Label(frame, textvariable=file3_path, fg="gray").grid(row=4, column=1, sticky="w")


# -- optional features: add choices to open resulting file after save and/or remember folder for next time
open_after_save = tk.BooleanVar(value=False)
remember_folder = tk.BooleanVar(value=True)

tk.Checkbutton(frame, text="Remember last used folder?", variable=remember_folder).grid(row=6, column=0, sticky="w", pady=5)
tk.Checkbutton(frame, text="Open this folder after saving?", variable=open_after_save).grid(row=7, column=0, sticky="w", pady=5)

merge_button = tk.Button(root, text="Merge and Extract Emails", command=handle_merge)
merge_button.pack(pady=10)

reset_button = tk.Button(root, text="Reset Form", command=reset_fields, font=("Arial", 12))
reset_button.pack(pady=(0,15))


#set up the results area in the UI with bright green text on a black background to communicate to user
result_label = tk.Label(
    root,
    text="",
    justify="left",
    wraplength=600,
    bg="black",
    fg="lime",
    font=("Consolas", 13, "bold"),
    padx=15,
    pady=15,
    borderwidth=4,
    relief="solid"
)
result_label.pack(pady=20, fill="both")

creator_label = tk.Label(
    root,
    text="Created by Lori Ramey",
    font=("Segoe UI", 9, "italic"),
    fg="gray40",
    pady=5
)
creator_label.pack(side="bottom")



#-----EXECUTE-------
root.mainloop()
