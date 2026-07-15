"file"
from os import getcwd
from os.path import exists
from pathlib import Path

class File:
    __slots__ = ("path",)
    def __init__(self):
        self.path = Path(getcwd()) / "datas"

    def read_data(self) -> bytes:
        with open(self.path,mode="rb") as file:
            return file.read()

    def write_data(self,data:bytes) -> None:
        with open(self.path,mode="wb") as file:
            file.write(data)

    def add_data(self,data:bytes) -> None:
        if not(exists(self.path)):
            return self.write_data(data=data)
        with open(self.path,mode="ab") as file:
            file.write(data)
        