import csv
import logging
from pathlib import Path

from customer_cleaner.exceptions import EmptyCSVError
from customer_cleaner.exceptions import InputFileNotFoundError
from customer_cleaner.exceptions import InvalidCSVStructureError

REQUIRED_COLUMNS = ["customer_id", "name", "email", "age", "city", "signed_date"]


class CSVReader:
    """Reads customer records from a CSV file."""

    def __init__(self, file_path: Path):
        self.file_path = file_path

    def read(self) -> list:
        """Return all rows of the CSV file as a list of dictionaries."""
        try:
            with open(self.file_path, "r", encoding="utf-8-sig", newline="") as file:
                reader = csv.DictReader(file, strict=True)
                records = list(reader)
                columns = reader.fieldnames
        except FileNotFoundError:
            raise InputFileNotFoundError(f"File not found: {self.file_path}")
        except csv.Error:
            raise InvalidCSVStructureError("CSV file is broken")
        except UnicodeDecodeError:
            raise InvalidCSVStructureError("CSV file is not UTF-8")

        if columns is None:
            raise EmptyCSVError("CSV file is empty")

        for column in REQUIRED_COLUMNS:
            if column not in columns:
                raise InvalidCSVStructureError(f"Missing column: {column}")

        if len(records) == 0:
            raise EmptyCSVError("CSV file has no customer records")

        logging.info(f"CSV file loaded: {len(records)} records read")
        return records
