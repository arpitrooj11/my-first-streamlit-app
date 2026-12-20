import streamlit as st

st.set_page_config(
    page_title="My First App",
    page_icon="🚀",
    layout="wide"
)

st.title("🚀 My First Streamlit App")

st.write("Welcome to my first website!")

name = st.text_input("Enter your name")

if name:
    st.success(f"Hello, {name}! Welcome.")

st.subheader("My First Dashboard")

col1, col2, col3 = st.columns(3)

col1.metric("Students", 120)
col2.metric("Projects", 15)
col3.metric("Progress", "85%")

st.balloons()
