import streamlit as st


def course_selection():

    st.title("📚 Course Selection")

    st.header("Select Your Preferred Course")

    course = st.selectbox(
        "Available Courses",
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

    if st.button("Confirm Course"):

        st.success("Course Selected Successfully!")

        st.subheader("Selected Course")

        st.write(f"📖 Course : **{course}**")