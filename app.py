
import streamlit as st
import ast
from openai import OpenAIError
from services.openai_service import review_code, generate_tests

st.set_page_config(
    page_title="AI Software Engineering Agent",
    layout="wide"
)
st.title("AI Software Engineering Agent")

st.subheader("Automated Python Code Review & Unit Test Generation")

st.write(
    "A research prototype designed to automate key software "
    "engineering tasks using an AI-powered agent. It analyses "
    "Python source code, identifies potential code quality issues, "
    "generates unit tests, executes them in a controlled environment, "
    "and evaluates the results to provide actionable feedback."
)

st.subheader("1. Submit Python Code")

pasted_code = st.text_area(
    "Paste Python source code",
    height=250,
    placeholder="Paste your Python code here..."
)

uploaded_file = st.file_uploader(
    "Or upload a Python file",
    type=["py"],
    max_upload_size=1
)

if st.button("Analyse Python Code"):

    if uploaded_file is not None:
        source_code = uploaded_file.getvalue().decode("utf-8")
    else:
        source_code = pasted_code

    if not source_code.strip():
        st.warning("Please submit Python code.")

    else:
        try:
            syntax_tree = ast.parse(source_code)
            st.success("Valid Python syntax!")

            with st.spinner("Analysing Python code..."):
                review_result = review_code(source_code)

            st.subheader("2. AI Code Review")
            st.markdown(review_result)
            with st.spinner("Generating unit tests..."):
                generated_tests = generate_tests(source_code)

            st.subheader("3. Generated Unit Tests")
            st.code(generated_tests, language="python")

        except SyntaxError as error:
            st.error(
                f"Syntax error on line {error.lineno}: {error.msg}"
            )

        except (OpenAIError, RuntimeError):
            st.error(
                "OpenAI API request failed. "
                "Please check your API configuration and credits."
            )


