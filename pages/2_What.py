import streamlit as st

x = st.text_input("What?")
st.write(f"You said {x} ")

st.link_button("Hello",url="/Hello")
