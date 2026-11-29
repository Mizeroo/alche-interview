# Rain

## Description

This project implements an algorithm that calculates the amount of rainwater that can be retained between walls after it rains.

Each wall is represented by a non-negative integer indicating its height. All walls have a width of one unit.

The goal is to determine the total amount of water trapped between the walls.

## Requirements

- Python 3.4.3
- Ubuntu 14.04 LTS compatibility
- No external modules or imports
- All Python files must be executable.
- Code must follow PEP 8 style guidelines.

## Files

| File | Description |
|---|---|
| `0-rain.py` | Contains the `rain(walls)` function that calculates the total trapped rainwater. |
| `0_main.py` | Test file used to verify the implementation. |

## Algorithm

The solution uses three main steps:

1. Calculate the maximum wall height to the left of each position.
2. Calculate the maximum wall height to the right of each position.
3. Calculate the water trapped at each position using the smaller of the two maximum heights, then add the results.

The formula used is:

`water = min(left_max, right_max) - current_height`

The total water is the sum of the water trapped at every position.

## Usage

Run the test file using:

```bash
python3 0_main.py
```

Or execute it directly:

```bash
./0_main.py
```

## Example

Input:

```python
