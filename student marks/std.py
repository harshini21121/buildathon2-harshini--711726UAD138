import streamlit as st

st.title("Student Marks Calculator")

name = st.text_input("Enter Student Name")

m1 = st.number_input("Tamil Mark", 0, 100)
m2 = st.number_input("English Mark", 0, 100)
m3 = st.number_input("Python Mark", 0, 100)

if st.button("Calculate"):
    total = m1 + m2 + m3
    average = total / 3

    st.success("Name: " + name)
    st.write("Total Marks:", total)
    st.write("Average:", average)

    if average >= 50:
        st.success("Result: Pass")
    else:
        st.error("Result: Fail")