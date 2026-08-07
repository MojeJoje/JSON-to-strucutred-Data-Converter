import json
from config import INPUT_FILE, OUTPUT_CSV_FILE, OUTPUT_PARQUET_FILE, SEPERATOR
from flattener import flattener
import csv
import pandas as pd
import logging


logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def read_json_file():
    logging.info(f"Reading JSON data from {INPUT_FILE}")
    with open(INPUT_FILE, 'r') as file:
        return json.load(file)


def get_schema(data):
    logging.info("Printing Schema")
    for key, value in data.items():
        if isinstance(value, dict):
            for sub_key, sub_value in value.items():
                print(f"{key}{SEPERATOR}{sub_key}: {type(sub_value)}")

        print(f"{key}: {type(value)}")


def flatten_data(data):
    logging.info("flattening data....")
    invalid_records = 0
    flattened_data = []
    for record in data:
        if validate_record(record):
            flattened_record = flattener(record)
            flattened_data.append(flattened_record)
        else:
            invalid_records += 1
    return invalid_records, flattened_data

def validate_record(record):

    if not isinstance(record, dict):
        return False

    if not record:
        return False

    if "id" not in record:
        return False

    return True

def get_columns(records):
    columns = set()

    for record in records:
        columns.update(record.keys())

    return sorted(columns)

def write_csv(records, file = OUTPUT_CSV_FILE):
    logging.info("writing data to CSV file....")
    if not records:
        print("No records to write.")
        return

    columns = get_columns(records)

    with open(file, 'w', newline='') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=columns)
        writer.writeheader()
        writer.writerows(records)


def write_parquet(records, file = OUTPUT_PARQUET_FILE):
    logging.info("writing data to Parquet file....")
    dataframe = pd.DataFrame(records)
    dataframe.to_parquet(file, index=False)

def main():
    data = read_json_file()
    get_schema(data[0])
    invalid_records, flattened_data = flatten_data(data)
    logging.info(f"Number of invalid records: {invalid_records}")
    logging.info(f"Number of valid records: {len(flattened_data)}")
    write_csv(flattened_data)
    write_parquet(flattened_data)



    # print("Data read from JSON file:")
    # print(data)


if __name__ == "__main__":
    main()