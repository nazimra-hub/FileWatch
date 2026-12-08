FileWatch — File Integrity Monitor
About the Project

FileWatch is a beginner-friendly Python cybersecurity project that calculates SHA-256 hashes of files to monitor file integrity.

It demonstrates how even a small change in a file can produce a completely different hash.

Features
Calculates SHA-256 hashes of files.
Reads files in binary mode (rb).
Reads files in 4096-byte chunks.
Detects file content changes through hash comparison.
Handles missing folders and unreadable files.
Technologies Used
Python 3
hashlib
os
Project Structure
text
FileWatch/
│
├── main.py
├── README.md
└── test_folder/
    ├── file1.txt
    ├── file2.txt
    ├── file3.txt
    ├── file4.txt
    └── file5.txt

How to Run
Clone or download this repository.
Open the project folder in VS Code.
Run:
bash
python main.py

How to Test File Integrity
Run the script and record the hashes.
Change one character in a test file.
Run the script again.
Compare the old and new hashes.

The modified file should have a different SHA-256 hash.

Ethical and Legal Notice

Scanning or attacking systems and directories that you do not own or do not have written permission to test is illegal.

This tool is intended only for monitoring your own test directory or directories for which you have explicit written authorization.

Learning Outcomes
Understanding cryptographic hashing.
Using Python hashlib.
Reading files in binary mode.
Understanding file integrity monitoring.
Handling file-related errors."# FileWatch" 
