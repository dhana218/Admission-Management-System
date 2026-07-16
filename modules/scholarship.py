import streamlit as st


def scholarship():

    st.title("🎓 Scholarship Eligibility")

    st.header("Enter Scholarship Details")

    percentage = st.number_input(
        "12th Percentage",
        min_value=0.0,
        max_value=100.0,
        step=0.1
    )

    sports = st.selectbox(
        "Sports Quota",
        [
            "None",
            "District",
            "State",
            "National"
        ]
    )

    first_graduate = st.radio(
        "First Graduate",
        ["Yes", "No"]
    )

    if st.button("Check Scholarship"):

        scholarship_percent = 0
        scholarship_name = []

        # Merit Scholarship
        if percentage >= 90:
            scholarship_percent += 50
            scholarship_name.append("Merit Scholarship (50%)")

        # Sports Scholarship
        if sports == "District":
            scholarship_percent += 10
            scholarship_name.append("Sports Scholarship (10%)")

        elif sports == "State":
            scholarship_percent += 20
            scholarship_name.append("Sports Scholarship (20%)")

        elif sports == "National":
            scholarship_percent += 40
            scholarship_name.append("Sports Scholarship (40%)")

        # First Graduate Scholarship
        if first_graduate == "Yes":
            scholarship_percent += 25
            scholarship_name.append("First Graduate Scholarship (25%)")

        # Limit maximum scholarship to 100%
        if scholarship_percent > 100:
            scholarship_percent = 100

        st.subheader("Scholarship Result")

        if scholarship_percent > 0:
            st.success("Congratulations! You are eligible for scholarship.")

            st.write("### Scholarships Awarded")
            for item in scholarship_name:
                st.write("✔", item)

            st.write("### Total Scholarship")
            st.success(f"{scholarship_percent}%")

        else:
            st.error("No Scholarship Applicable.")