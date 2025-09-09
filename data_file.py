import pandas as pd
import os
EXCEL_FILE="sensor_data.xlsx"#
if not os.path.exists(EXCEL_FILE):
    raise FileNotFoundError(f"{EXCEL_FILE} not found! Please place your Excel file in the same folder.")
def get_latest_readings():
    df=pd.read_excel(EXCEL_FILE)
    temp=df[df["Sensor"]=="Temperature"].iloc[-1]["Value"]
    light=df[df["Sensor"]=="Light Intensity"].iloc[-1]["Value"]
    obj=df[df["Sensor"]=="Object Detection"].iloc[-1]["Value"]
    return temp,light,obj
def get_all_data():
    df=pd.read_excel(EXCEL_FILE)
    return df
