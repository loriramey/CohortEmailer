# CohortEmailer

## Overview

CohortEmailer is a lightweight desktop utility that extracts email addresses from CSV files and prepares them for batch email sends. It is designed for situations where a user needs to quickly combine multiple lists, remove duplicates, and output send-ready batches.

The tool was originally created to support instructional teams working with large student cohorts in online education environments.

***

## Features

Import **up to three CSV files**

Automatically **detects an email column** (any column containing the word email)

**Combines and deduplicates** all email addresses

Outputs **alphabetized lists**

Automatically splits results into **send-ready batches (490 per column)**

Optional setting to **open the output folder after processing**

Simple **GUI interface** (no coding required)

***

## What This Tool Does

CohortEmailer merges one to three CSV files of student data, extracts the email column, removes duplicates, alphabetizes the list, and outputs clean batches of 490 emails per column (Outlook-safe).  
No coding required—just point and click. This program runs only on Windows.

**Note:** The output file will be stored in the same folder which contained the files you are uploading.

**Note:** Built for internal use at my institution but all are welcome to download and enjoy!

***

## Input Requirements

Your CSV file must include **one column containing email addresses.**

The column name must contain the word:

> email

Examples that work:

- email

- student_email

- StudentEmail

- email_address

***

## Output

The tool generates a CSV file in the same folder as the input file:

> merged_cohort_emails_YYYY-MM-DD.csv

Emails are:

- deduplicated

- sorted alphabetically

- split into columns of up to 490 addresses per batch

This format is convenient for pasting directly into most email clients.

***

# SETUP AND INSTALLATION

# WINDOWS OS (built for Windows 11)

## FIRST: Package as an Executable with PyInstaller

You can generate a standalone `.exe` for Windows using [PyInstaller](https://pyinstaller.org/).

### Steps

1. **Install PyInstaller** (if not already installed):

   ```
   pip install pyinstaller
   ```

2. **Ensure your icon file (`.ico`) is in the repository** (e.g., `icon.ico`).

3. **Run PyInstaller with the icon option** from your project folder:

   ```
    pyinstaller --noconsole --onefile --name CohortEmailer --icon=icon.ico CohortEmailer.py --hidden-import pandas --hidden-import numpy

4. **Your executable will be generated** in the `dist` subfolder as `CohortEmailer.exe`.

#### Notes

- If your icon does not appear right away, try moving the `.exe` to a different folder or restarting Windows Explorer, as Windows may cache icons.[1]
- For more customization (like splash screen or adding metadata), refer to the [PyInstaller documentation](https://pyinstaller.org/en/stable/usage.html).

***

## Installation of .exe

### Windows Defender SmartScreen Notice

Because this tool was created in-house and is not code-signed (signing certificates cost money), Windows may try to block it when you run it the first time. This is normal for custom internal tools.

#### To run CohortEmailer.exe safely on your Windows machine:

1. Double-click `CohortEmailer.exe`.  
   If you see a “Windows protected your PC” message:
2. Click **More info** (small text under the warning).
3. Click **Run anyway**.  
   The app will launch normally from now on.

##### _Optional but recommended: Permanently disable the warning for this app_

1. Right-click on `CohortEmailer.exe`.
2. Choose **Properties**.
3. At the bottom of the window, look for Security: “This file came from another computer.”
4. Check **Unblock**.
5. Click **Apply**.

Windows will trust the file permanently.

***

# DOCUMENTATION FOR END USERS (once program has been installed)

## How to Use the CohortEmailer App

1. Click **Upload File 1, 2, and/or 3** (You can use just 1 file or up to 3).
2. Ensure your `.csv` files have a column with the word “email” and only one column of emails.  
   - Example: `StudentEmail`
   - You can change the variable name for the column by modifying the constant in the code.
3. Choose whether the app should (optional):
   - Remember your working folder (saves time if you always use the same location, such as Downloads).
   - Open the output folder when finished to quickly locate the new file.
4. Click **Merge and Extract Emails**.
5. The app creates a new CSV in the same folder as your inputs:  
   - `mergedemailsYYYY-MM-DD.csv`
6. The result area at the bottom of the app will show in black with green text:
   - How many files were merged
   - How many emails were found
   - How many batches were created
   - The path to your output file

***

# Project Info

- Created by Dr. Lori Ramey at WGU in Python 3.14 with the assistance of ChatGPT.
- Licensed under the terms of the BSD 3-Clause License for open-source software development.

***
