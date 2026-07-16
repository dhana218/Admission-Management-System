import streamlit as st
from datetime import date

def student_information():

    st.title("📋 Student Information Form")

    st.header("Student Details")

    student_name = st.text_input("Student Name")

    gender = st.selectbox(
        "Gender",
        ["Male", "Female", "Other"]
    )

    from datetime import date

    from datetime import date

    dob = st.date_input(
    "Date of Birth",
    min_value=date(1990, 1, 1),
    max_value=date(2010, 12, 31),
    value=date(2007, 1, 1)
    )

    email = st.text_input("Email")

    mobile = st.text_input("Mobile Number")

    address = st.text_area("Address")

    st.divider()

    st.header("Parent Details")

    father_name = st.text_input("Father's Name")

    mother_name = st.text_input("Mother's Name")

    parent_mobile = st.text_input("Parent Mobile Number")

    annual_income = st.number_input(
        "Annual Family Income",
        min_value=0
    )

    st.divider()

    st.header("Academic Details")

    tenth_percentage = st.number_input(
        "10th Percentage",
        min_value=0.0,
        max_value=100.0,
        step=0.1
    )

    twelfth_percentage = st.number_input(
        "12th Percentage",
        min_value=0.0,
        max_value=100.0,
        step=0.1
    )

    board = st.selectbox(
        "Board",
        ["CBSE", "State Board", "ICSE", "Other"]
    )

    school_name = st.text_input("School Name")

    st.divider()

    if st.button("Submit"):

        st.success("Student Information Submitted Successfully!")

        st.subheader("Entered Details")

        st.write("### Student Details")
        st.write("Name :", student_name)
        st.write("Gender :", gender)
        st.write("DOB :", dob)
        st.write("Email :", email)
        st.write("Mobile :", mobile)
        st.write("Address :", address)

        st.write("### Parent Details")
        st.write("Father :", father_name)
        st.write("Mother :", mother_name)
        st.write("Parent Mobile :", parent_mobile)
        st.write("Annual Income :", annual_income)

        st.write("### Academic Details")
        st.write("10th % :", tenth_percentage)
        st.write("12th % :", twelfth_percentage)
        st.write("Board :", board)
        st.write("School :", school_name)