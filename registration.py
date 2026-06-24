import streamlit as st
st.title("student Registration")
name=st.text_input("Full name")
email=st.text_input("email")
mobile= st.text_input("mobile number")
course=st.selectbox("select course",["python","java","AI"])
if st.button("register"):
    if not name or not email or not mobile or not course:
        st.warning("please fill in all the details")
    else:
        st.success("Registration successful!")