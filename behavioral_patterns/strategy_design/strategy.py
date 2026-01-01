"""
Strategy Pattern – pre-refactor stage
This example intentionally keeps if/elif to highlight
where the Strategy Pattern should be applied
"""

import os
import csv
from typing import Any
import pandas as pd

from abc import ABC, abstractmethod

from settings import interface_settings


def _read_txt(file_name: str) -> list[str]:
    with open(file_name, "r", encoding="utf-8") as fr:
        return fr.readlines()


def _read_csv(file_name: str) -> list[list[str]]:
    with open(file_name, "r", encoding="utf-8") as fr:
        reader = csv.reader(fr)
        return list(reader)


def _read_excel(file_name: str) -> dict[str, Any]:
    df = pd.read_excel(file_name)
    return df.to_dict()


def read_file(file_name: str) -> list | dict:
    """Read data from different file types"""

    # The conditional logic below is intentionally kept
    # to demonstrate why Strategy Pattern is suitable.
    _, extension = os.path.splitext(file_name.lower())

    if extension == ".txt":
        return _read_txt(file_name)

    elif extension == ".csv":
        return _read_csv(file_name)

    elif extension == ".xlsx":
        return _read_excel(file_name)
    else:
        raise ValueError(f"Unsupported file type: {extension}")


# ==============================================================================================
#                               Strategy Design Pattern

# There is a strategy class (abstract class / interface) -> FileStrategy, which declares operations
# -> read_file(), common to all supported versions (file types in our case)

# Down below there are 3 different file handlers, but more can be added.

# And there is the context class -> FileHandlerContext which defines the interface of interest to
# clients. It maintains a reference to one of the strategy objects
# ==============================================================================================


# ==============================================================================================
#                                   abstract class (interface)
# ==============================================================================================
class FileStrategy(ABC):
    """Strategy interface"""

    @abstractmethod
    def read_file(self, file_name):
        pass

# ===============================================================================================
#                                          File handlers
# ===============================================================================================
class TextHandler(FileStrategy):
    def read_file(self, file_name: str):
        text_data = pd.read_csv(file_name)
        return text_data


class CSVHandler(FileStrategy):
    def read_file(self, file_name: str):
        csv_data = pd.read_csv(file_name)
        return csv_data


class ExcelHandler(FileStrategy):
    def read_file(self, file_name: str):
        excel_data = pd.read_excel(file_name)
        return excel_data

# ==============================================================================================
#                           Context class for the strategy design
# ==============================================================================================
class FileHandlerContext:
    def __init__(self, handler: FileStrategy):
        self._strategy = handler

    def set_strategy(self, handler: FileStrategy):
        """Setter to change the strategy at runtime"""

        self._strategy = handler

    def read_file(self, file_name: str):
        return self._strategy.read_file(file_name)


if __name__ == "__main__":
    # ==========================================================================================
#                               Usage -> without strategy design
    # ==========================================================================================

    txt_result = read_file(f"{interface_settings.DATA_DIR}/test_text.txt")
    csv_result = read_file(f"{interface_settings.DATA_DIR}/test_csv.csv")
    xlsx_result = read_file(f"{interface_settings.DATA_DIR}/test_excel.xlsx")

    print(txt_result)
    print(csv_result)
    print(xlsx_result)

    # =========================================================================================
    #                           Usage -> with strategy design
    #   The client picks a specific strategy and passes it to the FileHandlerContext
    # =========================================================================================
    text = TextHandler()
    csv = CSVHandler()
    strategy = FileHandlerContext(text)
    result = strategy.read_file(f"{interface_settings.DATA_DIR}/test_text.txt")
    print(result)
    strategy.set_strategy(csv)
    result = strategy.read_file(f"{interface_settings.DATA_DIR}/test_csv.csv")
    print(result)