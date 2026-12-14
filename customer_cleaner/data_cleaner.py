import logging

from customer_cleaner.validator import CustomerValidator


class CustomerDataCleaner:
    """Splits customer records into valid and rejected records."""

    def __init__(self, validator: CustomerValidator):
        self.validator = validator
        self.valid_records = []
        self.rejected_records = []
        self.seen_ids = set()

    def clean(self, records: list):
        """Check every record and put it in the valid or rejected list."""
        for row_number, record in enumerate(records, start=2):
            errors = self.validator.validate(record)

            customer_id = self.validator.get_value(record, "customer_id")
            if customer_id in self.seen_ids:
                errors.append("duplicate customer_id")
            elif customer_id != "":
                self.seen_ids.add(customer_id)

            if len(errors) == 0:
                self.valid_records.append(self.make_clean_record(record))
            else:
                rejected = {"row_number": row_number, "record": record, "reasons": errors}
                self.rejected_records.append(rejected)
                logging.warning(f"Row {row_number} rejected: {', '.join(errors)}")

        logging.info(f"Valid records: {len(self.valid_records)}")
        logging.info(f"Rejected records: {len(self.rejected_records)}")

    def make_clean_record(self, record: dict) -> dict:
        """Return a clean copy of a valid record."""
        return {
            "customer_id": record["customer_id"].strip(),
            "name": record["name"].strip(),
            "email": record["email"].strip(),
            "age": int(record["age"]),
            "city": record["city"].strip(),
            "signed_date": record["signed_date"].strip(),
        }
