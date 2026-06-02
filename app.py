import streamlit as st
from career_bot import retrieve

st.set_page_config(
    page_title="AI Career Counselor",
    layout="wide"
)

st.title(
    "🎓 AI Career Counselor for Rural Youth"
)

st.write(
    "Get career guidance based on Government Schemes, Scholarships and Skill Development Programs"
)

name = st.text_input(
    "Enter Your Name"
)

education = st.selectbox(
    "Education Level",
    [
        "Class 10",
        "Class 12",
        "Diploma",
        "Graduate"
    ]
)

interest = st.text_input(
    "Your Interest"
)

question = st.text_area(
    "Ask Career Question"
)

if st.button(
    "Get Career Guidance"
):

    if question == "":

        st.warning(
            "Please enter a question"
        )

    else:

        result = retrieve(question)

        st.success(
            "Guidance Generated"
        )

        st.subheader(
            "Career Recommendations"
        )

        st.write(result)