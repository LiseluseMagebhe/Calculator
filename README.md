# Calculator v0.1

A small Python experiment that implements calculator operations using bit manipulation instead of normal arithmetic.

## Overview

This project explores how addition and subtraction can be built from bitwise operators such as `&`, `^`, and `<<`.
It is intentionally minimal and serves as a learning exercise rather than a full calculator application.

## Features

- Bitwise addition using carry and XOR logic
- Bitwise subtraction built on top of the addition routine
- Simple console output examples when the script is run directly

## How It Works

### Addition

The `addition(a, b)` function repeatedly computes:

- `carry = a & b`
- `add = a ^ b`
- `carry << 1` for the next step

This mimics how binary addition works at the bit level.

### Subtraction

The `subtraction(a, b)` function uses two's complement style logic:

- Invert `b` with `~b`
- Add `1`
- Add the result to `a`

The result is then masked with `0x7f`, which keeps the output within 7 bits.

## Usage

Run the script with Python:

```bash
python BitManipulation.py
```

Example output from the current file:

```text
3
8
```

## Notes

- The current implementation is experimental.
- The addition loop is fixed to 3 iterations, so it may not behave like a general-purpose adder for all inputs.
- The subtraction function currently applies a 7-bit mask, which affects larger results and negative values.
- The script prints sample results immediately when run.

## Project Goal

The goal of this project is to build a calculator using bit manipulation alone and expand it over time.

## File

- [BitManipulation.py](BitManipulation.py)
