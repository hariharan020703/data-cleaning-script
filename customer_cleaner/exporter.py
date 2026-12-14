import json
import logging
from pathlib import Path


class JSONExporter:
    """Saves records to JSON files."""

    def __init__(self, output_folder: Path):
        self.output_folder = output_folder

    def export(self, records: list, file_name: str):
        """Save the records to a JSON file in the output folder."""
        self.output_folder.mkdir(parents=True, exist_ok=True)
        file_path = self.output_folder / file_name

        with open(file_path, "w", encoding="utf-8") as file:
            json.dump(records, file, indent=4)

        logging.info(f"Saved {len(records)} records to {file_path}")
