import os
from dotenv import load_dotenv

load_dotenv()

import streamlit as st
import psycopg2
import pandas as pd

# ------------------------
# DATABASE CONNECTION
# ------------------------
def get_connection():
    return psycopg2.connect(
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT")
    )

# ------------------------
# FETCH DATA
# ------------------------
def load_data():
    conn = get_connection()
    df = pd.read_sql("SELECT * FROM expenses ORDER BY id DESC", conn)
    conn.close()
    return df

# ------------------------
# INSERT DATA
# ------------------------
def add_expense(item, category, amount):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO expenses (item, category, amount) VALUES (%s, %s, %s)",
        (item, category, amount)
    )
    conn.commit()
    conn.close()

# ------------------------
# STREAMLIT UI
# ------------------------
st.title("💰 Expense Tracker Demo")

st.subheader("Add New Expense")

item = st.text_input("Item")
category = st.selectbox("Category", ["Food", "Transport", "Utilities", "Other"])
amount = st.number_input("Amount", min_value=0.0)

if st.button("Add Expense"):
    add_expense(item, category, amount)
    st.success("Expense added!")

st.subheader("All Expenses")

data = load_data()
st.dataframe(data)