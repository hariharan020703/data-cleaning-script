import re
from datetime import datetime

EMAIL_PATTERN = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"


class CustomerValidator:
    """Checks if a customer record is valid."""

    def __init__(self):
        self.min_age = 1
        self.max_age = 120

    def get_value(self, record: dict, field: str) -> str:
        value = record.get(field)
        if value is None:
            return ""
        return value.strip()

    def is_valid_email(self, email: str) -> bool:
        return re.match(EMAIL_PATTERN, email) is not None

    def is_valid_age(self, age: str) -> bool:
        try:
            age_number = int(age)
        except ValueError:
            return False
        return self.min_age <= age_number <= self.max_age

    def is_valid_date(self, date_text: str) -> bool:
        if len(date_text) != 10:
            return False
        try:
            datetime.strptime(date_text, "%Y-%m-%d")
        except ValueError:
            return False
        return True

    def validate(self, record: dict) -> list:
        """Return a list of errors. An empty list means the record is valid."""
        errors = []

        if None in record:
            errors.append("row has too many values")

        if self.get_value(record, "customer_id") == "":
            errors.append("customer_id is empty")

        if self.get_value(record, "name") == "":
            errors.append("name is empty")

        if not self.is_valid_email(self.get_value(record, "email")):
            errors.append("email is invalid")

        if not self.is_valid_age(self.get_value(record, "age")):
            errors.append("age must be a number between 1 and 120")

        if self.get_value(record, "city") == "":
            errors.append("city is empty")

        if not self.is_valid_date(self.get_value(record, "signed_date")):
            errors.append("signed_date must be a real date in YYYY-MM-DD format")

        return errors
