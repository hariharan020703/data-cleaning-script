class DataCleanerError(Exception):
    """Base error for this project."""


class InputFileNotFoundError(DataCleanerError):
    """The input file does not exist."""


class EmptyCSVError(DataCleanerError):
    """The CSV file has no data."""


class InvalidCSVStructureError(DataCleanerError):
    """The CSV file has a wrong format."""
