import streamlit as st
import pandas as pd
import os

st.set_page_config(page_title="BTC Price Tracker", layout="wide")
st.title(" BTC Price Tracker")

CSV_FILE = "prices.csv"

if not os.path.exists(CSV_FILE):
    st.warning("Файл prices.csv ещё не создан. Запусти main.py и подожди пару минут.")
    st.stop()

# Читаем CSV
df = pd.read_csv(CSV_FILE, parse_dates=["time"])

# Показываем статистику
col1, col2, col3, col4 = st.columns(4)
col1.metric("Последняя цена", f"${df['price'].iloc[-1]:,.2f}")
col2.metric("Минимум", f"${df['price'].min():,.2f}")
col3.metric("Максимум", f"${df['price'].max():,.2f}")
col4.metric("Записей", len(df))

# График
st.subheader("Динамика цены")
st.line_chart(df.set_index("time")["price"])

# Таблица
st.subheader("История")
st.dataframe(df.sort_values("time", ascending=False), use_container_width=True)
