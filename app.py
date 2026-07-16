import streamlit as st

from modules.student_info import student_information
from modules.scholarship import scholarship
from modules.eligibility import eligibility
from modules.course_selection import course_selection
from modules.fee_details import fee_details


st.set_page_config(
    page_title="Admission Management System",
    page_icon="🎓",
    layout="wide"
)

st.sidebar.title("🎓 Admission Management System")

menu = st.sidebar.radio(
    "Select Module",
    [
        "Student Information",
        "Scholarship",
        "Eligibility",
        "Course Selection",
        "Fee Details"
    ]
)

if menu == "Student Information":
    student_information()

elif menu == "Scholarship":
    scholarship()

elif menu == "Eligibility":
    eligibility()

elif menu == "Course Selection":
    course_selection()

elif menu == "Fee Details":
    fee_details()