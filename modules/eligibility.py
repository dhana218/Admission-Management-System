import streamlit as st


def eligibility():

    st.title("✅ Admission Eligibility")

    st.header("Eligibility Check")

    percentage = st.number_input(
        "Enter 12th Percentage",
        min_value=0.0,
        max_value=100.0,
        step=0.1
    )

    minimum_percentage = 60.0

    if st.button("Check Eligibility"):

        if percentage >= minimum_percentage:
            st.success("🎉 Congratulations!")

            st.write("### Admission Status")
            st.success("Eligible for Admission")

            st.write(f"12th Percentage : {percentage}%")
            st.write(f"Minimum Required : {minimum_percentage}%")

        else:
            st.error("❌ Sorry!")

            st.write("### Admission Status")
            st.error("Not Eligible for Admission")

            st.write(f"12th Percentage : {percentage}%")
            st.write(f"Minimum Required : {minimum_percentage}%")