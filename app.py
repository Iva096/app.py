import streamlit as st
import pandas as pd
import numpy as np
import os

st.set_page_config(
    page_title="Ivan Arreza Sombilla",
    page_icon="📊",
    layout="wide"
)

PHOTO = "photo.jpg"

def show_photo(width=300):
    if os.path.exists(PHOTO):
        st.image(PHOTO, caption="Ivan Arreza Sombilla", width=width)
    else:
        st.warning("Photo not found. Upload photo.jpg next to app.py.")

st.header("Ivan Arreza Sombilla")

st.title("My First Streamlit Application")

st.write("Welcome to my Streamlit application!")

st.sidebar.title("Navigation")

menu = st.sidebar.selectbox(
    "Choose a section",
    ["Home", "Data Visualization", "About"]
)

if menu == "Home":
    st.subheader("Home")
    st.success("Welcome to my application!")
    show_photo(250)

elif menu == "Data Visualization":
    st.subheader("Data Visualization")

    data = pd.DataFrame(
        np.random.randn(10, 3),
        columns=["A", "B", "C"]
    )

    st.line_chart(data)
    st.dataframe(data)

elif menu == "About":
    st.subheader("About Me")
    show_photo(300)

    st.subheader("Personal Information")
    st.write("**Full Name:** Ivan Arreza Sombilla")
    st.write("**Birthday:** June 09, 2006")
    st.write("**Address:** Lingig, Surigao del sur")
    st.write("**Hobby:** dancing,  singing")

    st.subheader("My Hobbies")
    hobbies = ["Playing video games", "Listening to music", "Watching movies"]
    for hobby in hobbies:
        st.write(f"- {hobby}")

    st.subheader("About This App")
    st.write("Framework: Streamlit")
    st.write("Programming Language: Python")