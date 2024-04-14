#!/usr/bin/env python3
"""
ncd_parser.py — Parse BMW .ncd coding data to human-readable JSON
Usage: python ncd_parser.py input.ncd [--out output.json]
"""

import sys
import json
import argparse
from pathlib import Path


KNOWN_VALUES = {
    "DRL_MODE": {"00": "Off", "01": "Full brightness", "02": "Dimmed"},
    "GATEWAY_MODE": {"00": "Normal", "01": "Transport mode"},
    "REAR_FOG_LOGIC": {"00": "EU spec", "01": "US spec", "02": "Disabled"},
    "MATRIX_LED_LOGIC": {"00": "Basic LED", "01": "Full matrix"},
    "AUTO_UNLOCK_PARK": {"00": "Disabled", "01": "Unlock on park"},
    "MIRROR_FOLD_LOCK": {"00": "No fold on lock", "01": "Fold on lock"},
    "ADAPTIVE_LED_ENABLE": {"00": "Disabled", "01": "Enabled"},
    "CORNERING_ENABLE": {"00": "Disabled", "01": "Enabled"},
    "M_LIGHT_LOGIC_EN": {"00": "Standard lighting", "01": "M Sport lighting"},
    "ICON_LIGHT_ANIM": {"00": "No animation", "01": "Animated (LCI only)"},
    "M_SPORT_TAIL_SIG": {"00": "Standard", "01": "M sequential"},
    "COMFORT_ACCESS_EN": {"00": "Disabled", "01": "Enabled"},
}


def parse_ncd(filepath: str) -> dict:
    result = {"source_file": Path(filepath).name, "modules": {}}
    current_module = None
    
    with open(filepath, 'r') as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            if line.startswith('[') and line.endswith(']'):
                current_module = line[1:-1]
                result["modules"][current_module] = {}
            elif '=' in line and current_module:
                key, _, val = line.partition('=')
                key = key.strip()
                val = val.strip()
                
                entry = {"raw": val}
                if key in KNOWN_VALUES and val.upper() in KNOWN_VALUES[key]:
                    entry["decoded"] = KNOWN_VALUES[key][val.upper()]
                
                # Try to interpret hex numerics
                try:
                    int_val = int(val, 16)
                    entry["decimal"] = int_val
                    if 0 <= int_val <= 100:
                        entry["percent"] = f"{int_val}%"
                except (ValueError, TypeError):
                    pass
                
                result["modules"][current_module][key] = entry
    
    return result


def main():
    parser = argparse.ArgumentParser(description='Parse BMW .ncd coding files to JSON')
    parser.add_argument('input', help='Input .ncd file')
    parser.add_argument('--out', help='Output JSON file (default: stdout)')
    args = parser.parse_args()
    
    data = parse_ncd(args.input)
    output = json.dumps(data, indent=2)
    
    if args.out:
        with open(args.out, 'w') as f:
            f.write(output)
        print(f"✓ Parsed {args.input} → {args.out}")
        print(f"  Modules found: {', '.join(data['modules'].keys())}")
    else:
        print(output)


if __name__ == '__main__':
    main()
