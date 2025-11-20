# Hash Type Detector & MD5 Generator

A simple educational cybersecurity tool for detecting common hash types and generating MD5 hashes.  
Created for Field Training / Cybersecurity coursework.

## Usage

### Interactive Mode
```bash
python3 hash_task1.py

One-Shot Hash Detection

python3 hash_task1.py <hash_string>

Features

Detects the following hash types based on length:

MD5 (32)

SHA1 (40)

SHA256 (64)

SHA384 (96)

SHA512 (128)

Validates hexadecimal input.

Generates MD5 from plaintext using UTF-8 encoding.

Supports interactive menu mode and CLI mode.

Uses Python standard library only (hashlib, sys, re).

Design

The tool detects hash types by:

Checking if the input string contains only valid hexadecimal characters.

Matching the length of the string with known standard hash lengths.

MD5 generation is implemented using the Python hashlib library.

Installation

Requires:

Python 3
No external libraries needed.

Screenshots

All required screenshots (hash detection, MD5 generation, error handling) are located in the screenshots/ folder.

License

This project is released under the MIT License.
Name: <Munther Ibrahim Ayed AL-Khlaif>
Student ID: <202220225>
University: <IRBID NATIONAL UNIVERSITY>
