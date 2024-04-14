#!/usr/bin/env python3
"""
hex_diff.py — Diff two BMW .ncd coding dumps and highlight changes
Usage: python hex_diff.py baseline.ncd modified.ncd
"""

import sys
import re
from pathlib import Path


def parse_ncd(filepath: str) -> dict:
    """Parse a .ncd coding file into a dict of {module: {key: value}}"""
    result = {}
    current_module = None
    
    with open(filepath, 'r') as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            if line.startswith('[') and line.endswith(']'):
                current_module = line[1:-1]
                result[current_module] = {}
            elif '=' in line and current_module:
                key, _, val = line.partition('=')
                result[current_module][key.strip()] = val.strip()
    
    return result


def diff_ncd(file_a: str, file_b: str):
    a = parse_ncd(file_a)
    b = parse_ncd(file_b)
    
    all_modules = set(a.keys()) | set(b.keys())
    changes_found = False

    print(f"\n{'═'*60}")
    print(f"  NCD DIFF: {Path(file_a).name} → {Path(file_b).name}")
    print(f"{'═'*60}\n")

    for module in sorted(all_modules):
        if module not in a:
            print(f"[+] NEW MODULE: [{module}]")
            for k, v in b[module].items():
                print(f"    + {k} = {v}")
            changes_found = True
            continue
        if module not in b:
            print(f"[-] REMOVED MODULE: [{module}]")
            changes_found = True
            continue

        mod_a = a[module]
        mod_b = b[module]
        all_keys = set(mod_a.keys()) | set(mod_b.keys())
        module_header_printed = False

        for key in sorted(all_keys):
            val_a = mod_a.get(key)
            val_b = mod_b.get(key)

            if val_a != val_b:
                if not module_header_printed:
                    print(f"[~] [{module}]")
                    module_header_printed = True
                    changes_found = True

                if val_a is None:
                    print(f"    + {key} = {val_b}  (added)")
                elif val_b is None:
                    print(f"    - {key} = {val_a}  (removed)")
                else:
                    print(f"    ~ {key}: {val_a} → {val_b}")

    if not changes_found:
        print("  ✓ No differences found.")
    
    print()


if __name__ == '__main__':
    if len(sys.argv) != 3:
        print("Usage: python hex_diff.py baseline.ncd modified.ncd")
        sys.exit(1)
    diff_ncd(sys.argv[1], sys.argv[2])
