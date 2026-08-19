# JSON to Structured Data Converter

A small Python project that reads JSON records, flattens nested structures, and writes the result to both CSV and Parquet files.

## Features

- Reads JSON data from `data/records.json`
- Validates records to ensure each entry is a non-empty object containing an `id`
- Flattens nested dictionaries into a single-level record using `__` separators
- Serializes simple lists as pipe-separated strings and complex lists as JSON strings
- Writes flattened results to `output/output.csv` and `output/output.parquet`

## Files

- `converter.py` - main script that loads JSON, validates and flattens records, and exports CSV and Parquet output
- `flattener.py` - helper function that converts nested JSON fields and lists into a flat dictionary
- `config.py` - input/output file paths and separator configuration
- `requirements.txt` - Python dependencies required by the project
- `data/records.json` - sample input JSON data
- `output/output.csv` - generated CSV output file

## Requirements

- Python 3.8+ (recommended)
- `pandas`

Install dependencies with:

```bash
pip install -r requirements.txt
```

## Usage

Run the converter from the project root:

```bash
python converter.py
```

The script will:

- read JSON data from `data/records.json`
- print the schema of the first record
- flatten valid records
- save results to `output/output.csv`
- save results to `output/output.parquet`

## Notes

- If a record is missing the `id` field or is not a valid object, it is skipped and counted as invalid.
- Nested dictionaries are flattened using `key__subkey` naming.
- Lists of primitive values are joined with `|`; lists containing complex values are stored as JSON strings.
