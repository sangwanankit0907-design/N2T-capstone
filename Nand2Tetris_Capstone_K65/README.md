# Nand to Tetris Capstone — Make the Computer Draw a Box

**Student roll number:** `2501010165`  
**Personal number K:** `65`  
**K mod 4:** `1` → width = `16 × (1 + 1) = 32 pixels`  
**K mod 3:** `2` → assembler warns about duplicate labels.

## Included
- `HDL/` — HDL source files for the gates, ALU, registers, RAM, PC, CPU, Memory and Computer.
- `assembler.py` — two-pass Hack assembler with duplicate-label warning.
- `Assembly/Box.asm` — draws a 32-pixel-wide, 20-row-high rectangle beginning at screen row 65 while a key is held; clears it when no key is held.
- `Assembly/Box.hack` — create this by running the assembler.
- `Tests/` — space for screenshots/test output.

## Requirements
1. Install Python 3 (for the assembler).
2. Download and extract the official Nand2Tetris Software Suite.
3. Use the official Hardware Simulator, CPU Emulator and supplied built-in chips (`Screen`, `Keyboard`, `ROM32K`, `DFF`, `Nand`).

## Step 1 — Assemble Box.asm
Open a terminal/Command Prompt in this project folder:

```bash
python assembler.py Assembly/Box.asm
```

On some systems use `python3` instead of `python`.

Expected result:
```text
Assembly successful: ... instructions
Output: Assembly/Box.hack
Capstone extra feature: duplicate-label warnings enabled (K mod 3 = 2).
```

## Step 2 — Test the assembler
Open the CPU Emulator from the Nand2Tetris tools. Load `Assembly/Box.hack` (or load `Assembly/Box.asm` if your emulator supports assembling it automatically). Click **Run**. Hold a key in the keyboard input area to show the box; release it to clear the box.

If the emulator accepts only `.hack`, run Step 1 first and load the generated `Box.hack`.

## Step 3 — Test the HDL chips
Open the Hardware Simulator. For each chip, open its `.hdl` file from `HDL/`, then load the matching official `.tst` test script from the Nand2Tetris project test suite. Run the test and save screenshots. The supplied official tests are not copied into this package; use the ones distributed with your course/Nand2Tetris software.

**Important:** the HDL `Computer` chip is intended to be tested in the official Hardware Simulator with the official built-in chips available. If your lab repository already has working versions of lower-level chips, you may use those instead, as your assignment permits.

## Step 4 — Report
Include:
- Name, roll number and K=65
- Box size: 32 pixels × 20 rows; top row 65
- HDL test screenshots
- Assembler output / test screenshots
- CPU Emulator screenshot showing the box
- A short paragraph describing any issue you fixed

## Notes
- The Hack screen is 512 × 256 pixels. Each screen word represents 16 horizontal pixels; therefore 32 pixels means two consecutive words per row.
- The program polls the keyboard continuously. Any positive keyboard value is treated as pressed.
- The assembler preserves the first occurrence of a duplicate label and prints a warning for later occurrences.
