#!/usr/bin/env python3
"""
Hack assembler for the Nand to Tetris capstone.
Usage: python assembler.py Assembly/Box.asm
Optional output: python assembler.py Assembly/Box.asm -o Assembly/Box.hack

Capstone extra feature for K=65 (65 mod 3 = 2):
warn when a label is declared more than once. The first declaration wins.
"""
import argparse
import re
import sys
from pathlib import Path

PREDEFINED = {
    "SP": 0, "LCL": 1, "ARG": 2, "THIS": 3, "THAT": 4,
    "SCREEN": 16384, "KBD": 24576,
}
for i in range(16):
    PREDEFINED[f"R{i}"] = i

COMP = {
    "0":"0101010", "1":"0111111", "-1":"0111010",
    "D":"0001100", "A":"0110000", "M":"1110000",
    "!D":"0001101", "!A":"0110001", "!M":"1110001",
    "-D":"0001111", "-A":"0110011", "-M":"1110011",
    "D+1":"0011111", "A+1":"0110111", "M+1":"1110111",
    "D-1":"0001110", "A-1":"0110010", "M-1":"1110010",
    "D+A":"0000010", "D+M":"1000010",
    "D-A":"0010011", "D-M":"1010011",
    "A-D":"0000111", "M-D":"1000111",
    "D&A":"0000000", "D&M":"1000000",
    "D|A":"0010101", "D|M":"1010101",
}
DEST = {"": "000", "M":"001", "D":"010", "MD":"011",
        "A":"100", "AM":"101", "AD":"110", "AMD":"111"}
JUMP = {"": "000", "JGT":"001", "JEQ":"010", "JGE":"011",
        "JLT":"100", "JNE":"101", "JLE":"110", "JMP":"111"}

def clean_lines(path):
    result = []
    for line_no, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        line = raw.split("//", 1)[0].strip()
        line = re.sub(r"\s+", "", line)
        if line:
            result.append((line_no, line))
    return result

def assemble(source):
    lines = clean_lines(source)
    symbols = dict(PREDEFINED)
    instructions = []
    rom = 0

    # Pass 1: labels
    for line_no, line in lines:
        if line.startswith("(") and line.endswith(")"):
            label = line[1:-1]
            if not label or not re.fullmatch(r"[A-Za-z_.$:][\w.$:]*", label):
                raise ValueError(f"Line {line_no}: invalid label {line}")
            if label in symbols:
                print(f"Warning: Line {line_no}: duplicate label '{label}' "
                      f"(first definition kept)", file=sys.stderr)
            else:
                symbols[label] = rom
        else:
            instructions.append((line_no, line))
            rom += 1

    # Pass 2: translate instructions
    next_variable = 16
    machine = []
    for line_no, line in instructions:
        if line.startswith("@"):
            value = line[1:]
            if value.isdigit():
                address = int(value)
            else:
                if not re.fullmatch(r"[A-Za-z_.$:][\w.$:]*", value):
                    raise ValueError(f"Line {line_no}: invalid A-instruction {line}")
                if value not in symbols:
                    symbols[value] = next_variable
                    next_variable += 1
                address = symbols[value]
            if not 0 <= address <= 32767:
                raise ValueError(f"Line {line_no}: A-instruction value out of range: {address}")
            machine.append(f"{address:016b}")
            continue

        if line.count(";") > 1 or line.count("=") > 1:
            raise ValueError(f"Line {line_no}: malformed C-instruction {line}")
        if ";" in line:
            left, jump = line.split(";", 1)
        else:
            left, jump = line, ""
        if "=" in left:
            dest, comp = left.split("=", 1)
        else:
            dest, comp = "", left
        if comp not in COMP:
            raise ValueError(f"Line {line_no}: unknown comp mnemonic '{comp}'")
        if dest not in DEST:
            raise ValueError(f"Line {line_no}: invalid dest mnemonic '{dest}'")
        if jump not in JUMP:
            raise ValueError(f"Line {line_no}: invalid jump mnemonic '{jump}'")
        machine.append("111" + COMP[comp] + DEST[dest] + JUMP[jump])

    return machine, symbols

def main():
    parser = argparse.ArgumentParser(description="Assemble Hack .asm into .hack machine code.")
    parser.add_argument("input", help="input .asm file")
    parser.add_argument("-o", "--output", help="output .hack file (default: same basename)")
    args = parser.parse_args()
    source = Path(args.input)
    if not source.is_file():
        parser.error(f"input file not found: {source}")
    output = Path(args.output) if args.output else source.with_suffix(".hack")
    try:
        machine, symbols = assemble(source)
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text("\n".join(machine) + "\n", encoding="utf-8")
        print(f"Assembly successful: {len(machine)} instructions")
        print(f"Output: {output}")
        print("Capstone extra feature: duplicate-label warnings enabled (K mod 3 = 2).")
    except (ValueError, OSError) as exc:
        print(f"Assembler error: {exc}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
