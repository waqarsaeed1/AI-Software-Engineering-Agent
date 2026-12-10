import streamlit as st
import ast
from datetime import datetime
from openai import OpenAIError
from agent.agent_controller import run_agent
from reports.report_generator import generate_report


st.set_page_config(
    page_title="AI Software Engineering Agent",
    layout="wide"
)

st.title("AI Software Engineering Agent")

st.subheader(
    "Automated Python Code Review & Unit Test Generation"
)

st.write(
    "An AI-powered software engineering agent designed "
    "to review Python source code, generate unit tests, "
    "execute tests inside Docker, analyse execution results "
    "and make autonomous decisions."
)

# Section 1: Code submission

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

if st.button("Run Software Engineering Agent"):

    st.session_state.pop("agent_result", None)
    st.session_state.pop("report", None)

    try:

        if uploaded_file is not None:
            source_code = uploaded_file.getvalue().decode("utf-8")
        else:
            source_code = pasted_code

        if not source_code.strip():

            st.warning("Please submit Python code.")

        else:

            ast.parse(source_code)

            with st.spinner("AI agent is processing your code..."):

                agent_result = run_agent(source_code)

                st.session_state["agent_result"] = agent_result

                st.session_state["report"] = generate_report(
                    source_code,
                    agent_result
                )

                st.session_state["report_filename"] = (
                    "AI_Agent_Report_"
                    + datetime.now().strftime("%Y%m%d_%H%M%S")
                    + ".txt"
                )

    except SyntaxError as error:

        st.error(
            f"Python syntax error on line "
            f"{error.lineno}: {error.msg}"
        )

    except UnicodeDecodeError:

        st.error("Please upload a valid UTF-8 Python file.")

    except (OpenAIError, RuntimeError):

        st.error(
            "An application or OpenAI API error occurred."
        )


# Display saved agent results

if "agent_result" in st.session_state:

    agent_result = st.session_state["agent_result"]

    st.success("Source code accepted and agent workflow completed.")

    # Section 2: AI code review

    st.subheader("2. AI Code Review")

    st.markdown(agent_result["review"])

    # Section 3: Generated unit tests

    st.subheader("3. Generated Unit Tests")

    st.code(
        agent_result["generated_tests"],
        language="python"
    )

    # Section 4: Automated test execution

    st.subheader("4. Automated Test Execution")

    execution_result = agent_result["execution"]

    st.write("Execution environment: Docker")

    st.write(
        "Exit code:",
        execution_result["returncode"]
    )

    if execution_result["stdout"]:

        st.code(
            execution_result["stdout"],
            language="text"
        )

    if execution_result["stderr"]:

        st.code(
            execution_result["stderr"],
            language="text"
        )

    # Section 5: Automated result analysis

    st.subheader("5. Automated Result Analysis")

    analysis = agent_result["analysis"]

    if analysis["status"] == "Passed":

        st.success(analysis["status"])

    elif analysis["status"] == "Failed":

        st.warning(analysis["status"])

    else:

        st.error(analysis["status"])

    st.write("Analysis:", analysis["analysis"])

    st.write(
        "Recommendation:",
        analysis["recommendation"]
    )

    # Section 6: Agent decision-making

    st.subheader("6. Autonomous Agent Decision")

    st.write(
        "Recommended next action:",
        analysis["next_action"]
    )

    st.metric(
        "Automatic Retries",
        agent_result["retry_count"]
    )

    if agent_result["retry_count"] > 0:

        with st.expander("Initial Execution Results"):

            st.write(
                "Initial exit code:",
                agent_result["initial_execution"]["returncode"]
            )

            st.code(
                agent_result["initial_execution"]["stdout"],
                language="text"
            )

    # Section 7: Agent activity log

    st.subheader("7. Agent Activity Log")

    for number, activity in enumerate(
        agent_result["activity_log"], start=1
    ):

        st.write(f"{number}. {activity}")

    # Section 8: Downloadable report

    st.subheader("8. Download Analysis Report")

    st.write(
        "Download the complete software engineering "
        "analysis report for documentation and evaluation."
    )

    if "report" in st.session_state:

        st.download_button(
            label="Download Complete Report",
            data=st.session_state["report"],
            file_name=st.session_state["report_filename"],
            mime="text/plain"
        )
        