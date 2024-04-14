#!/bin/bash
# can_log_filter.sh — Filter .asc CAN logs by message ID range
# Usage: ./can_log_filter.sh input.asc 0x2B3 0x4FF
INPUT=$1; FROM=$2; TO=$3
[ -z "$INPUT" ] && echo "Usage: $0 input.asc 0xSTART 0xEND" && exit 1
FROM_DEC=$((FROM)); TO_DEC=$((TO))
awk -v from="$FROM_DEC" -v to="$TO_DEC" '
  /^[0-9]/ {
    id=strtonum("0x"$2)
    if (id>=from && id<=to) print $0
  }' "$INPUT"
