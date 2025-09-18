import pandas as pd
import polars as pl
from exception import Exception

class ImportData:

    # Imports data from local path. Supports csv and excel files
    def __init__(self, file_path: str):
        self.file_path = file_path
        try:
            if self.file_path.split()[-1] == 'csv':
                self.data = pl.read_csv(file_path)
            elif file_path.split()[-1] == 'xlsx':
                self.data = pl.read_excel(file_path)
        except:
            raise Exception("File type not accepted. Please upload csv or excel file.")
