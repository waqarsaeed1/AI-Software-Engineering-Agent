from services.openai_service import review_code, generate_tests
from execution.docker_runner import run_tests
from agent.result_analyser import analyse_results


def run_agent(source_code):

    activity_log = []

    # Step 1: Review submitted code

    activity_log.append("Starting AI code review.")

    review_result = review_code(source_code)

    # Step 2: Generate unit tests

    activity_log.append("Generating unit tests.")

    generated_tests = generate_tests(source_code)

    # Step 3: Execute tests

    activity_log.append("Executing tests inside Docker.")

    execution_result = run_tests(
        source_code,
        generated_tests
    )

    # Step 4: Analyse execution results

    activity_log.append("Analysing execution results.")

    analysis_result = analyse_results(execution_result)

    initial_execution_result = execution_result
    retry_count = 0

    # Step 5: Autonomous decision-making

    if analysis_result["next_action"] == "regenerate_tests":

        activity_log.append(
            "No tests collected. Regenerating tests."
        )

        retry_count = 1

        generated_tests = generate_tests(source_code)

        execution_result = run_tests(
            source_code,
            generated_tests
        )

        analysis_result = analyse_results(execution_result)

        activity_log.append("Retry completed.")

    elif analysis_result["next_action"] == "investigate_failures":

        activity_log.append(
            "Failed tests detected. Investigation required."
        )

    elif analysis_result["next_action"] == "complete":

        activity_log.append("All collected tests passed.")

    else:

        activity_log.append(
            "Execution stopped due to an error."
        )

    # Step 6: Complete the workflow

    activity_log.append("Agent workflow completed.")

    return {
        "review": review_result,
        "generated_tests": generated_tests,
        "initial_execution": initial_execution_result,
        "execution": execution_result,
        "analysis": analysis_result,
        "activity_log": activity_log,
        "retry_count": retry_count
    }
