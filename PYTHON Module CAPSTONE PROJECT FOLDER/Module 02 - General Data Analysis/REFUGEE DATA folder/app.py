import streamlit as st
import pandas as pd
from pymongo import MongoClient

uri = "mongodb+srv://gacharijw_db_user:skxrllcsZ5xOfy0e@cluster0.3isv0gh.mongodb.net/"

client = MongoClient(uri)

db = client["unhcr_db"]
collection = db["refugees"]

data = list(collection.find({}, {"_id": 0}))

df = pd.DataFrame(data)

st.title("Refugee Information Reference Tool")

st.write(
    "Documents in MongoDB:",
    collection.count_documents({})
)

total_population = df["obs_value"].sum()

st.metric(
    "Total Refugee Population",
  f"{total_population:,}"
)

display_df = df[
    [
        "time_period",
        "pop_type",
        "ref_area_adm0_label",
        "obs_value"
    ]
].rename(
    columns={
        "time_period": "Year",
        "pop_type": "Population Type",
        "ref_area_adm0_label": "Country",
        "obs_value": "Refugee Population"
    }
)

st.dataframe(display_df)


#st.title("Refugee Information Reference Tool")

st.info(
    """
    A reference tool for refugee population statistics in Kenya. For law students and reserchers writing on refugee issues. 
    
    Data is courtesy of the UN Refugee Agency.

    """
)

st.metric(
    "Total Refugee Population",
    f"{total_population:,}"
)

#st.dataframe(display_df)