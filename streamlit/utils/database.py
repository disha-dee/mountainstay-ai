from databricks import sql
import pandas as pd
import streamlit as st


@st.cache_resource
def get_connection():
    return sql.connect(
        server_hostname=st.secrets["DATABRICKS_HOST"],
        http_path=st.secrets["DATABRICKS_HTTP_PATH"],
        access_token=st.secrets["DATABRICKS_TOKEN"],
    )


def run_query(query: str):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("USE CATALOG datamodelling")
    cursor.execute("USE SCHEMA default")

    cursor.execute(query)

    rows = cursor.fetchall()

    columns = [col[0] for col in cursor.description]

    cursor.close()

    return pd.DataFrame(rows, columns=columns)