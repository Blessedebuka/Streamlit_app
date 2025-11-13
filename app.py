import pandas as pd
import streamlit as st
import numpy as np

# --- PAGE SET UP--#
st.set_page_config(page_title='Sales Dashboard',page_icon='❤')
st.title("Sales Dashboard")

# ------LOAD DATA---
Data = "store_sales_csv.csv"
YEAR =2023
CITIES = ['Tokyo','Yokohama','Osaka']

def load_data(Data):
    df = pd.read_csv(Data)
    df["date_of_sale"]=pd.to_datetime(df["date_of_sale"])
    df["month"]=df["date_of_sale"].dt.month
    df["year"]=df["date_of_sale"].dt.year
    return df

df=load_data(Data)
st.dataframe(df)

# CALCULATE TOTAL REVENUE FOR EACH CITY
# AND YEAR, THEN CALCULATE THE % CHANGE
city_revenues = (
df.groupby(["city","year"])["sales_amount"].sum().unstack().assign(change=lambda x: x.pct_change(axis=1)[YEAR]*100)
)
st.dataframe(city_revenues)

# KEY METRICS---

#--KEY METRICS-----c
# DISPLAY EACH CITY AND DATA IN A SEPARATE COLUMN
left_colm, middle_col, right_col = st.columns(3)

# CITY 1 IN THE LEFT COLUMN
with left_colm:
    st.metric(
        label=CITIES[0],
        value=f"${city_revenues.loc[CITIES[0],YEAR]:,.2f}",
        delta=f"{city_revenues.loc[CITIES[0],'change']:.2f}% vs.Last Year",
    )