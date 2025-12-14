from __future__ import annotations #this is a future import, it is used to make the code compatible with Python 3.7 and later

import logging #this is used to log messages to the console
from dataclasses import dataclass #this is used to create a class
from pathlib import Path #this is used to create a path
from typing import Optional #this is used to create a type

import pandas as pd #this is used to create a pandas dataframe

logger = logging.getLogger(__name__)#this is used to log messages to the console

REQUIRED_COLUMNS = ("internal_id", "part_number", "description")


def _default_excel_path() -> Path: #this is used to create a path to the excel file
    # backend/app/services/metadata_store.py -> backend/app -> backend -> visual_cad_match -> data/metadata.xlsx
    return (Path(__file__).resolve().parents[3] / "data" / "metadata.xlsx").resolve()
    #tstarting from this python file go up three folders then go into a folder called data and open metadata.xlsx


@dataclass #this is used to create a class
class MetadataStore:

    excel_path: Path = _default_excel_path()#this is used to create a path to the excel file
    _df_cache: Optional[pd.DataFrame] = None#this is used to cache the dataframe

    def _load_df(self) -> pd.DataFrame: #this is used to load the dataframe from the excel file
        if self._df_cache is not None:
            return self._df_cache #if the dataframe is already cached, return it

        if not self.excel_path.exists():
            logger.warning(
                "Metadata Excel file not found at %s. Returning empty metadata.",
                self.excel_path, #log the path to the excel file
            )
            self._df_cache = pd.DataFrame(columns=list(REQUIRED_COLUMNS)) #create a new dataframe with the required columns
            return self._df_cache #return the new dataframe

        try: #try to read the excel file
            df = pd.read_excel(self.excel_path) #read the excel file into a dataframe
        except Exception as exc: #if the excel file fails to read, log an exception
            logger.exception(
                "Failed to read metadata Excel file at %s. Returning empty metadata. Error: %s",
                self.excel_path, #log the path to the excel file
                exc, #log the exception
            )
            self._df_cache = pd.DataFrame(columns=list(REQUIRED_COLUMNS)) #create a new dataframe with the required columns
            return self._df_cache #return the new dataframe

        # Normalize column names (strip whitespace from column headers)
        df.columns = df.columns.str.strip()
        
        missing = [c for c in REQUIRED_COLUMNS if c not in df.columns] #check if the required columns are in the dataframe  
        if missing: #if the required columns are not in the dataframe, log an error
            logger.error(
                "Metadata Excel is missing required columns %s. Found columns: %s. Returning empty metadata.",
                missing, #log the missing columns
                list(df.columns), #log the columns in the dataframe
            )
            self._df_cache = pd.DataFrame(columns=list(REQUIRED_COLUMNS)) #create a new dataframe with the required columns
            return self._df_cache #return the new dataframe

        # Normalize types and whitespace
        df = df.copy() #copy the dataframe  
        for col in ("internal_id", "part_number", "description"):
            df[col] = df[col].astype(str).str.strip() #convert the columns to strings and strip the whitespace

        self._df_cache = df #store the dataframe in the class
        return self._df_cache #return the dataframe

    def list_subassemblies(self) -> list[str]: #this is used to list the subassemblies in the dataframe
        df = self._load_df() #load the dataframe
        if df.empty: #if the dataframe is empty, return an empty list
            return []
        return sorted([s for s in df["internal_id"].dropna().unique().tolist() if str(s).strip()]) #return the subassemblies in the dataframe

    def get_components(self, subassembly_id: str) -> list[dict]: #this is used to get the components in the dataframe
        df = self._load_df()
        if df.empty: #if the dataframe is empty, return an empty list
            return []

        sid = str(subassembly_id).strip() #strip the whitespace from the subassembly_id
        rows = df[df["internal_id"] == sid] #get the rows in the dataframe that match the subassembly_id
        if rows.empty:
            return [] #if the rows are empty, return an empty list

        # Include optional columns if present
        cols = list(REQUIRED_COLUMNS) + [c for c in ("category",) if c in rows.columns]
        rows = rows[cols].copy() #copy the rows in the dataframe

        return rows.to_dict(orient="records") #return the rows in the dataframe as a dictionary


store = MetadataStore() #create a new metadata store


def list_subassemblies() -> list[str]:
    return store.list_subassemblies() #return the subassemblies in the dataframe


def get_components(subassembly_id: str) -> list[dict]:
    return store.get_components(subassembly_id=subassembly_id)


