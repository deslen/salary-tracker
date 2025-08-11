
import streamlit as st
import sqlite3
from datetime import datetime
import pandas as pd
import os

DB_PATH = "data.db"

def get_conn():
    return sqlite3.connect(DB_PATH, check_same_thread=False)

def init_db():
    conn = get_conn()
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS income (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    date TEXT,
                    amount REAL,
                    description TEXT
                )''')
    conn.commit()
    conn.close()

init_db()

# Авторизация
st.title("💰 Учёт доходов")
password = st.text_input("Введите пароль", type="password")

if password == "446700":
    menu = ["Добавить доход", "Посмотреть доходы", "Экспорт в CSV"]
    choice = st.sidebar.selectbox("Меню", menu)

    if choice == "Добавить доход":
        st.subheader("Добавить доход")
        amount = st.number_input("Сумма", min_value=0.0, step=0.01)
        description = st.text_input("Описание")
        if st.button("Сохранить"):
            conn = get_conn()
            c = conn.cursor()
            c.execute("INSERT INTO income (date, amount, description) VALUES (?, ?, ?)",
                      (datetime.now().strftime("%Y-%m-%d %H:%M:%S"), amount, description))
            conn.commit()
            conn.close()
            st.success("Доход сохранён!")

    elif choice == "Посмотреть доходы":
        st.subheader("История доходов")
        conn = get_conn()
        df = pd.read_sql("SELECT * FROM income ORDER BY date DESC", conn)
        conn.close()
        st.dataframe(df)

    elif choice == "Экспорт в CSV":
        conn = get_conn()
        df = pd.read_sql("SELECT * FROM income", conn)
        conn.close()
        csv = df.to_csv(index=False).encode("utf-8")
        st.download_button("Скачать CSV", csv, "income.csv", "text/csv")
else:
    if password:
        st.error("Неверный пароль")
