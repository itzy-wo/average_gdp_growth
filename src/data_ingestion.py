#Loading and cleaning of the csv file
#Run it from average_gdp_growth folder 
#python -m src.data_ingestion.py

#This is used to make numerical ops on arrays
import numpy as np
#used for data set
import pandas as pd
from src.logger import logger
from src.exception import CustomException
#if the file is not found then custom error would be raised
    #reads and saves csv file into datafrome(df)
try:
    df = pd.read_csv("data/world_data.csv")
    #prints records and columns of the csv
    logger.info(f"Loaded data: {df.shape}")
    #takes the time col and replaces year with 0 and saves the type of the col as integer
    df["year"] = df["time"].str.replace("YR", "").astype(int)
    #deletes col time
    df = df.drop(columns="time")
    #indexing 
    #selects research expenditure if row is >100 and replace with nan
    df.loc[df["GB.XPD.RSDV.GD.ZS"] > 100, "GB.XPD.RSDV.GD.ZS"] = np.nan
    shares = ["NE.GDI.TOTL.ZS", "NV.AGR.TOTL.ZS",
            "NV.IND.MANF.ZS", "NV.SRV.TOTL.ZS"]
    ven = df["economy"] == "VEN"
    df.loc[ven, shares] = df.loc[ven, shares].replace(0, np.nan)
    df.to_csv("data/world_clean.csv", index=False)
    logger.info(f"Saved clean data: {df.shape}")
except Exception as e:
    logger.error(CustomException(e))
    raise
try:
    import wbgapi as wb
    # Step 1: Rename columns
    df = df.rename(columns={
        "NY.GDP.MKTP.KD.ZG": "gdp_growth",
        "NY.GDP.PCAP.KD": "gdp_per_capita",
        "NE.GDI.TOTL.ZS": "investment",
        "NV.AGR.TOTL.ZS": "agriculture",
        "NV.IND.MANF.ZS": "manufacturing",
        "NV.SRV.TOTL.ZS": "services",
        "GB.XPD.RSDV.GD.ZS": "research_spending",
        "IT.NET.USER.ZS": "internet_users",
        "TX.VAL.TECH.MF.ZS": "high_tech_exports",
        "SE.XPD.TOTL.GD.ZS": "education_spending",
        "SP.DYN.LE00.IN": "life_expectancy",
        "MS.MIL.XPND.GD.ZS": "military_spending",
    })

    # Step 2: Convert country codes into names
    names = wb.economy.DataFrame()["name"]

    df["economy"] = df["economy"].map(names).fillna(df["economy"])

    # Step 3: Rename economy to country
    df = df.rename(columns={"economy": "country"})

    # Step 4: Save
    df.to_csv("data/world_clean.csv", index=False)

    print(df.head())
    print("Columns:", df.columns.tolist())

except Exception as e:
    print("ERROR:", repr(e))
    raise
   