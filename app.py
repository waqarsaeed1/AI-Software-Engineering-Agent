import streamlit as st
import ast
import re
from datetime import datetime
from openai import OpenAIError
from agent.agent_controller import run_agent
from reports.report_generator import generate_report


st.set_page_config(
    page_title="AI Software Engineering Agent",
    page_icon="🤖",
    layout="wide"
)


# Extract test statistics

def extract_test_statistics(output):

    statistics = {
        "passed": 0,
        "failed": 0,
        "errors": 0,
        "skipped": 0
    }

    summary = re.search(
        r"(?m)^=+\s*(.*?)\s+in\s+[\d.]+s\s*=+\s*$",
        output
    )

    if summary is None:
        return None

    summary_text = summary.group(1)

    for key in statistics:

        match = re.search(
            rf"\b(\d+)\s+{key}\b",
            summary_text
        )

        if match:
            statistics[key] = int(match.group(1))

    if sum(statistics.values()) == 0:
        return None

    return statistics


# Sidebar

with st.sidebar:

    st.title(" AI-Powered software Agent")

  

    st.divider()

    st.subheader("Project Information")

    st.write("Developer: Waqar Saeed")
    st.write("Module: 605IT")
    st.write("Coventry University")

    st.divider()

    st.subheader("System Technologies")

    st.write("• Python")
    st.write("• Streamlit")
    st.write("• OpenAI API")
    st.write("• Docker")
    st.write("• Pytest")
    st.write("• GitHub")

    st.divider()

    st.subheader("Agent Capabilities")

    st.write("✓ Automated Code Review")
    st.write("✓ Unit Test Generation")
    st.write("✓ Sandboxed Execution")
    st.write("✓ Result Analysis")
    st.write("✓ Autonomous Decisions")
    st.write("✓ Report Generation")

    st.divider()

    st.caption("Research Prototype | Version 1.0")

    if st.button("Clear Analysis Results"):

        st.session_state.pop("agent_result", None)
        st.session_state.pop("report", None)
        st.session_state.pop("report_filename", None)

        st.rerun()


# Main application heading

st.title("AI Software Engineering Agent")

st.markdown(
    "#### Intelligent Code Review, Automated Testing "
    "& Sandboxed Execution"
)

st.write(
    "An AI-powered research prototype that reviews Python "
    "source code, generates unit tests, executes tests inside "
    "Docker and makes decisions based on execution feedback."
)

st.divider()


# Python code submission

st.header("Python Code Workspace")

pasted_code = st.text_area(
    "Paste Python source code",
    height=280,
    placeholder="Enter your Python code here..."
)

uploaded_file = st.file_uploader(
    "Or upload a Python file",
    type=["py"],
    max_upload_size=1
)

st.caption(
    "Use trusted Python research samples only. "
    "Submitted code is processed using the OpenAI API."
)


# Execute agent

if st.button(
    "Run Software Engineering Agent",
    type="primary",
    use_container_width=True
):

    st.session_state.pop("agent_result", None)
    st.session_state.pop("report", None)

    try:

        if uploaded_file is not None:

            source_code = uploaded_file.getvalue().decode(
                "utf-8"
            )

        else:

            source_code = pasted_code

        if not source_code.strip():

            st.warning("Please submit Python code.")

        elif len(source_code.encode("utf-8")) > 1048576:

            st.error("Submitted code exceeds the 1 MB limit.")

        else:

            ast.parse(source_code)

            with st.spinner(
                "AI agent is analysing, generating "
                "and executing tests..."
            ):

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


# Display agent results

if "agent_result" in st.session_state:

    agent_result = st.session_state["agent_result"]

    execution = agent_result["execution"]
    analysis = agent_result["analysis"]

    st.divider()

    st.header("Analysis Dashboard")

    statistics = extract_test_statistics(
        execution["stdout"]
    )

    if analysis["status"] == "Passed":

        st.success("All collected tests passed.")

    elif analysis["status"] == "Failed":

        st.warning("One or more tests failed.")

    else:

        st.error(analysis["status"])


    # Dashboard metrics

    if statistics is not None:

        passed = statistics["passed"]
        failed = statistics["failed"]
        errors = statistics["errors"]
        skipped = statistics["skipped"]

        total = passed + failed + errors + skipped

        pass_rate = (passed / total * 100) if total else 0

        col1, col2, col3, col4, col5 = st.columns(5)

        col1.metric("Reported Tests", total)
        col2.metric("Passed", passed)
        col3.metric("Failed", failed)
        col4.metric("Errors", errors)
        col5.metric("Skipped", skipped)

        st.metric("Test Pass Rate", f"{pass_rate:.1f}%")

        st.progress(pass_rate / 100)

        st.caption(
            "Statistics are extracted from the Pytest "
            "text summary and are indicative."
        )

    else:

        st.info("Test statistics are unavailable.")

    st.metric(
        "Automatic Retries",
        agent_result["retry_count"]
    )

    st.divider()


    # Organised result tabs

    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "Code Review",
        "Unit Tests",
        "Test Execution",
        "Agent Analysis",
        "Activity Log"
    ])


    # Code review

    with tab1:

        st.subheader("AI Code Review Findings")

        st.markdown(agent_result["review"])


    # Generated tests

    with tab2:

        st.subheader("Automatically Generated Unit Tests")

        st.code(
            agent_result["generated_tests"],
            language="python"
        )


    # Execution results

    with tab3:

        st.subheader("Docker Execution Results")

        st.write("Execution Environment: Docker")

        st.write("Exit Code:", execution["returncode"])

        if execution["stdout"]:

            st.code(
                execution["stdout"],
                language="text"
            )

        if execution["stderr"]:

            st.subheader("Execution Errors")

            st.code(
                execution["stderr"],
                language="text"
            )

        if agent_result["retry_count"] > 0:

            with st.expander("Initial Execution Results"):

                initial = agent_result["initial_execution"]

                st.write(
                    "Initial Exit Code:",
                    initial["returncode"]
                )

                st.code(
                    initial["stdout"],
                    language="text"
                )

                if initial["stderr"]:

                    st.code(
                        initial["stderr"],
                        language="text"
                    )


    # Agent analysis

    with tab4:

        st.subheader("Automated Result Analysis")

        st.write("Status:", analysis["status"])

        st.write("Analysis:", analysis["analysis"])

        st.subheader("Recommendations")

        st.write(analysis["recommendation"])

        st.subheader("Autonomous Agent Decision")

        st.info(
            analysis["next_action"]
            .replace("_", " ")
            .title()
        )

        st.write(
            "Automatic Retries:",
            agent_result["retry_count"]
        )


    # Activity log

    with tab5:

        st.subheader("Agent Activity Log")

        for number, activity in enumerate(
            agent_result["activity_log"],
            start=1
        ):

            st.write(f"{number}. {activity}")


    # Download report

    st.divider()

    st.header("Download Analysis Report")

    st.write(
        "Download the complete agent analysis for "
        "research documentation and evaluation."
    )

    if "report" in st.session_state:

        st.download_button(
            label="Download Complete Report",
            data=st.session_state["report"],
            file_name=st.session_state["report_filename"],
            mime="text/plain",
            use_container_width=True
        )


# Application footer

st.divider()

st.caption(
    "AI Software Engineering Agent | "
    "605IT Individual Computing Project | "
    "Coventry University | 2026"
)