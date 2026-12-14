import logging
import sys
from pathlib import Path

from customer_cleaner.application import DataCleaningApplication

BASE_FOLDER = Path(__file__).parent
INPUT_FILE = BASE_FOLDER / "data" / "customers.csv"
OUTPUT_FOLDER = BASE_FOLDER / "output"
LOG_FOLDER = BASE_FOLDER / "logs"


def setup_logging():
    """Write log messages to logs/cleaner.log and to the screen."""
    LOG_FOLDER.mkdir(exist_ok=True)
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        handlers=[
            logging.FileHandler(LOG_FOLDER / "cleaner.log", encoding="utf-8"),
            logging.StreamHandler(),
        ],
    )


def main():
    setup_logging()

    if len(sys.argv) > 1:
        input_file = Path(sys.argv[1])
    else:
        input_file = INPUT_FILE

    app = DataCleaningApplication(input_file, OUTPUT_FOLDER)
    app.run()


if __name__ == "__main__":
    main()
