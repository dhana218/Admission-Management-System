import streamlit as st


def fee_details():

    st.title("💰 Fee Details")

    st.header("Course Fee Details")

    course = st.selectbox(
        "Select Course",
        [
            "B.Sc Computer Science",
            "B.Sc Data Science",
            "B.Sc Artificial Intelligence",
            "B.Sc Information Technology",
            "BCA",
            "B.Com",
            "BBA"
        ]
    )

    fees = {
        "B.Sc Computer Science": 80000,
        "B.Sc Data Science": 100000,
        "B.Sc Artificial Intelligence": 110000,
        "B.Sc Information Technology": 85000,
        "BCA": 90000,
        "B.Com": 55000,
        "BBA": 60000
    }

    scholarship = st.number_input(
        "Scholarship Percentage",
        min_value=0,
        max_value=100,
        value=0
    )

    if st.button("Calculate Fee"):

        course_fee = fees[course]

        discount = (course_fee * scholarship) / 100

        final_fee = course_fee - discount

        st.success("Fee Calculated Successfully!")

        st.subheader("Fee Summary")

        st.write(f"**Selected Course:** {course}")
        st.write(f"**Course Fee:** ₹{course_fee:,.0f}")
        st.write(f"**Scholarship:** {scholarship}%")
        st.write(f"**Discount Amount:** ₹{discount:,.0f}")
        st.write(f"**Final Fee to Pay:** ₹{final_fee:,.0f}")