from datetime import datetime


def generate_report(source_code, agent_result):

    execution = agent_result["execution"]
    analysis = agent_result["analysis"]

    activity_log = "\n".join(
        agent_result["activity_log"]
    )

    report = f"""
AI SOFTWARE ENGINEERING AGENT
============================================

Date and Time: {datetime.now().astimezone().isoformat()}

1. SUBMITTED PYTHON CODE
--------------------------------------------
{source_code}

2. AI CODE REVIEW
--------------------------------------------
{agent_result["review"]}

3. GENERATED UNIT TESTS
--------------------------------------------
{agent_result["generated_tests"]}

4. AUTOMATED TEST EXECUTION
--------------------------------------------
Execution Environment: Docker
Exit Code: {execution["returncode"]}

Pytest Output:
{execution["stdout"]}

Execution Errors:
{execution["stderr"]}

5. AUTOMATED RESULT ANALYSIS
--------------------------------------------
Status: {analysis["status"]}

Analysis:
{analysis["analysis"]}

Recommendation:
{analysis["recommendation"]}

6. AUTONOMOUS AGENT DECISION
--------------------------------------------
Next Action: {analysis["next_action"]}
Automatic Retries: {agent_result["retry_count"]}

7. INITIAL EXECUTION RESULTS
--------------------------------------------
Exit Code: {agent_result["initial_execution"]["returncode"]}

{agent_result["initial_execution"]["stdout"]}

{agent_result["initial_execution"]["stderr"]}

8. AGENT ACTIVITY LOG
--------------------------------------------
{activity_log}

============================================
END OF REPORT
============================================
"""

    return report
