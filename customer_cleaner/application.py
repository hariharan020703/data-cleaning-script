import logging
from pathlib import Path

from customer_cleaner.data_cleaner import CustomerDataCleaner
from customer_cleaner.exceptions import DataCleanerError
from customer_cleaner.exporter import JSONExporter
from customer_cleaner.reader import CSVReader
from customer_cleaner.validator import CustomerValidator


class DataCleaningApplication:
    """Runs the full data cleaning process."""

    def __init__(self, input_file: Path, output_folder: Path):
        self.reader = CSVReader(input_file)
        self.cleaner = CustomerDataCleaner(CustomerValidator())
        self.exporter = JSONExporter(output_folder)

    def run(self):
        """Read the CSV, clean the records and save the JSON files."""
        logging.info("Application started")
        try:
            records = self.reader.read()
            self.cleaner.clean(records)
            self.exporter.export(self.cleaner.valid_records, "cleaned_customers.json")
            self.exporter.export(self.cleaner.rejected_records, "rejected_customers.json")
        except DataCleanerError as error:
            logging.error(error)
        except Exception:
            logging.exception("Unexpected error")
        else:
            logging.info("Data cleaning completed")
        finally:
            logging.info("Application finished")
