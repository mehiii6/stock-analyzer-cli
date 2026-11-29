# Stock Analyzer CLI - User Guide

A Python command-line tool for analyzing historical
stock prices from CSV files.

## Features

- Average, minimum and maximum prices
- Total percentage return
- Daily percentage returns
- Input validation
- Automated unit tests

## Requirements

- Python 3.12
- Git
- Bash

## Setup

    bash setup.sh

## Activate Virtual Environment

Windows (Git Bash):

    source .venv/Scripts/activate

Linux/macOS:

    source .venv/bin/activate

## Usage

    python src/analyzer.py data/stock.csv

## Daily Returns

    python src/analyzer.py data/stock.csv --daily

## Testing

    python -m pytest -v

## Code Quality

    ruff check .
    ruff format --check .

## Profiling

    python -m cProfile -s cumulative src/analyzer.py data/stock.csv

## References

- MIT Missing Semester 2026
- Pro Git, Chapters 1-3

This project uses synthetic stock data for
educational purposes.
EOFcat > README.md <<'EOF'
# Stock Analyzer CLI

A Python command-line tool for analyzing historical
stock prices from CSV files.

## Features

- Average, minimum and maximum prices
- Total percentage return
- Daily percentage returns
- Input validation
- Automated unit tests

## Requirements

- Python 3.12
- Git
- Bash

## Setup

    bash setup.sh

## Activate Virtual Environment

Windows (Git Bash):

    source .venv/Scripts/activate

Linux/macOS:

    source .venv/bin/activate

## Usage

    python src/analyzer.py data/stock.csv

## Daily Returns

    python src/analyzer.py data/stock.csv --daily

## Testing

    python -m pytest -v

## Code Quality

    ruff check .
    ruff format --check .

## Profiling

    python -m cProfile -s cumulative src/analyzer.py data/stock.csv

## References

- MIT Missing Semester 2026
- Pro Git, Chapters 1-3

This project uses synthetic stock data for
educational purposes.
EOFcat > README.md <<'EOF'
# Stock Analyzer CLI

A Python command-line tool for analyzing historical
stock prices from CSV files.

## Features

- Average, minimum and maximum prices
- Total percentage return
- Daily percentage returns
- Input validation
- Automated unit tests

## Requirements

- Python 3.12
- Git
- Bash

## Setup

    bash setup.sh

## Activate Virtual Environment

Windows (Git Bash):

    source .venv/Scripts/activate

Linux/macOS:

    source .venv/bin/activate

## Usage

    python src/analyzer.py data/stock.csv

## Daily Returns

    python src/analyzer.py data/stock.csv --daily

## Testing

    python -m pytest -v

## Code Quality

    ruff check .
    ruff format --check .

## Profiling

    python -m cProfile -s cumulative src/analyzer.py data/stock.csv

## References

- MIT Missing Semester 2026
- Pro Git, Chapters 1-3

This project uses synthetic stock data for
educational purposes.
EOFcat > .gitattributes <<'EOF'
* text=auto
*.sh text eol=lf

## Learning Resources

- https://missing.csail.mit.edu/2026/
- https://git-scm.com/book/en/v2
