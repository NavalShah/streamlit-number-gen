import streamlit as st
import random

st.title("Number Generator")

st.write("Press the button to generate a random number.")

if st.button("Generate Number"):
    number = random.randint(1, 100)
    st.success(f"Your number is: {number}")
