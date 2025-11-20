#!/usr/bin/env python3
"""
hash_task1.py
Simple Hash Type Detector & MD5 Generator
Requirements: Python 3 standard library only.
"""

import sys
import re
import hashlib

HASH_TYPES = {
    32: "MD5",
    40: "SHA1",
    64: "SHA256",
    96: "SHA384",
    128: "SHA512",
}

HEX_RE = re.compile(r'^[0-9a-fA-F]+$')

def is_hex(s: str) -> bool:
    return bool(HEX_RE.fullmatch(s))

def detect_hash_type(s: str):
    """
    s: candidate hash string (whitespace already stripped)
    returns: list of possible types (possibly empty)
    """
    if not s:
        return []
    if not is_hex(s):
        return []
    length = len(s)
    possibles = []
    # direct mapping by length
    if length in HASH_TYPES:
        possibles.append(HASH_TYPES[length])
    return possibles

def generate_md5(plaintext: str) -> str:
    b = plaintext.encode('utf-8')
    return hashlib.md5(b).hexdigest()

def interactive_menu():
    menu = """
==== Hash Tool ====
1) Detect hash type (interactive)
2) Generate MD5 from plaintext
3) Exit
Choose an option (1-3): """
    while True:
        try:
            choice = input(menu).strip()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting.")
            return
        if choice == '1':
            s = input("Enter suspected hash (hex): ").strip()
            s_clean = ''.join(s.split())  # remove whitespace/newlines
            if not s_clean:
                print("Error: Empty input.")
                continue
            if not is_hex(s_clean):
                print("Result: Input is NOT valid hexadecimal. Unable to detect.")
                continue
            results = detect_hash_type(s_clean)
            if results:
                print(f"Length: {len(s_clean)} hex chars. Possible type(s): {', '.join(results)}")
            else:
                print("Unknown/unrecognized hash length. Not one of MD5/SHA1/SHA256/SHA384/SHA512.")
        elif choice == '2':
            text = input("Enter plaintext to MD5-hash: ")
            if text is None:
                print("No input.")
                continue
            md5 = generate_md5(text)
            print(f"MD5 (utf-8): {md5}")
        elif choice == '3':
            print("Goodbye.")
            return
        else:
            print("Invalid choice. Pick 1, 2, or 3.")

def cli_one_shot(arg: str):
    s_clean = ''.join(arg.split())
    print("Input:", arg)
    if not s_clean:
        print("Error: Empty input after removing whitespace.")
        return
    if not is_hex(s_clean):
        print("Result: Input is NOT valid hexadecimal. Unable to detect.")
        return
    results = detect_hash_type(s_clean)
    if results:
        print(f"Length: {len(s_clean)} hex chars. Possible type(s): {', '.join(results)}")
    else:
        print("Unknown/unrecognized hash length. Not one of MD5/SHA1/SHA256/SHA384/SHA512.")

def print_usage():
    print("Usage:")
    print("  Interactive: python3 hash_task1.py")
    print("  One-shot detect: python3 hash_task1.py <hash_string>")
    print("  Generate MD5 (interactive): run and choose option 2")

def main():
    if len(sys.argv) == 1:
        interactive_menu()
    elif len(sys.argv) == 2:
        # single arg => detect mode (one-shot)
        cli_one_shot(sys.argv[1])
    else:
        print("Too many arguments.")
        print_usage()

if __name__ == "__main__":
    main()
