# Number Guessing Game (Python)

A console-based number guessing game written in Python. The player chooses a custom range and number of attempts, receives range hints after each guess, and can replay multiple rounds.

## Features
- Custom number range (`first_number` to `last_number`) with validation (`first_number < last_number`).
- Configurable number of attempts (must be greater than `0`).
- Input validation for integer entries and out-of-range guesses without wasting valid turns.
- Dynamic narrowing of the valid range (`low` and `high`) after each guess.
- Replay option (`y`/`n`) and console screen/color helpers (`os`).

## File Structure
- `py.لعبة تخمن ارقام نسخه عربي` — Main Python game script

## How to Run
Make sure Python 3 is installed on your system, then run:

```bash
python "py.لعبة تخمين ارقام نسخه عربي"
