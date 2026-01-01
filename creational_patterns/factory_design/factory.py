"""Factory design pattern - For deciding during runtime what objects to create"""
import csv
import pathlib
from abc import ABC, abstractmethod

from settings import interface_settings


# ===========================================================================
#                               abstract class
# ===========================================================================
class FileHandler(ABC):
    def __init__(self, file: str):
        self.file = file

    @abstractmethod
    def read_file(self):
        pass


# ===========================================================================
#                                file types
# ===========================================================================
class TextFile(FileHandler):
    def read_file(self) -> str:
        with open(self.file, "r") as fr:
            data = fr.read()
        return data

class CSVFile(FileHandler):
    def read_file(self) -> list[list[str]]:
        with open(self.file, "r", encoding="utf-8") as fr:
            reader = csv.reader(fr)
            return list(reader)


# ===========================================================================
#                                factory implementation
# ===========================================================================
class ChooserFactory(ABC):
    # this class is not mandatory in this example because we only have one
    # ChooserFactory which is FileChooser (implemented below), but this is
    # a good choice if multiple ChooserFactory subclasses will exist, like
    # DatabaseFileChooser, SharePointFileChooser, etc
    @abstractmethod
    def get_file(self, file_type: str, file_path: pathlib.Path) -> FileHandler:
        pass

class FileChooser(ChooserFactory):
    def get_file(self, file_type: str, file_path: pathlib.Path) -> FileHandler:
        """Factory method that creates appropriate FileHandler based on file_type"""

        file_types = {
            "text": TextFile,
            "csv": CSVFile
        }

        try:
            handler_class = file_types[file_type]
            return handler_class(file_path)
        except KeyError:
            raise ValueError(f"Wrong file type {file_type}")


if __name__ == '__main__':
    # =============================================================================
    #                       This is NOT Factory Design Pattern usage
    # =============================================================================
    file_type = input("File type: ")
    if file_type == "text":
        text = TextFile(f"{interface_settings.DATA_DIR}/test_text.txt")
        data = text.read_file()
    elif file_type == "csv":
        csv_data = CSVFile(f"{interface_settings.DATA_DIR}/test_csv.csv")
        data = csv_data.read_file()
    else:
        raise ValueError("Wrong File Handler!")


    # =============================================================================
    #                       This is Factory Design Pattern usage
    # =============================================================================
    choice = input("What is the file type [text or csv]: ")
    file_name = input("enter the file name: ")
    file_path = interface_settings.DATA_DIR / file_name

    file_chooser = FileChooser()
    file_handler = file_chooser.get_file(choice, file_path)
    data = file_handler.read_file()
    print(data)