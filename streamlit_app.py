
import streamlit as st
from datetime import date

st.set_page_config(
    page_title="Age Calculator",
    page_icon="🎂",
    layout="centered"
)

st.title("🎂 Age Calculator")
st.write("Calculate your age easily!")

birth_year = st.number_input(
    "Enter your birth year:",
    min_value=1900,
    max_value=date.today().year,
    step=1
)

if st.button("Calculate Age"):
    age = date.today().year - int(birth_year)

    if age < 0:
        st.error("Invalid birth year!")
    elif age > 45:
        st.success(f"You are {age} years old. Category: Elder")
    else:
        st.success(f"You are {age} years old. Category: Youth")

st.caption("Created by Matty Kizzy")
