
import json
from pathlib import Path


class DataProvider:

    @staticmethod
    def load_json(file_path):
        path = Path(file_path)

        with path.open("r", encoding="utf-8-sig") as file:
            return json.load(file)

    @staticmethod
    def get_test_data(file_path, category):
        data = DataProvider.load_json(file_path)

        if category not in data:
            raise KeyError(
                f"Test data category not found: {category}"
            )

        return data[category]
