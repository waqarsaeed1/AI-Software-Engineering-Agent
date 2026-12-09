def analyse_results(execution_result):

    exit_code = execution_result["returncode"]

    if exit_code == 0:

        status = "Passed"

        analysis = (
            "All collected unit tests passed successfully."
        )

        recommendation = (
            "Review test coverage and consider additional "
            "boundary and edge cases."
        )

        next_action = "complete"

    elif exit_code == 1:

        status = "Failed"

        analysis = (
            "One or more unit tests failed. "
            "The submitted code or generated tests "
            "may contain logical errors."
        )

        recommendation = (
            "Investigate failed assertions and determine "
            "whether the source code or tests require correction."
        )

        next_action = "investigate_failures"

    elif exit_code == 5:

        status = "No Tests Found"

        analysis = (
            "Pytest could not collect any unit tests."
        )

        recommendation = (
            "Regenerate valid Pytest unit tests."
        )

        next_action = "regenerate_tests"

    elif exit_code == -1:

        status = "Timeout"

        analysis = (
            "Execution exceeded the permitted time limit."
        )

        recommendation = (
            "Investigate infinite loops or expensive operations."
        )

        next_action = "stop_execution"

    else:

        status = "Execution Error"

        analysis = (
            "An error occurred during test execution."
        )

        recommendation = (
            "Inspect the execution output, generated tests "
            "and Docker configuration."
        )

        next_action = "diagnose_error"

    return {
        "status": status,
        "analysis": analysis,
        "recommendation": recommendation,
        "next_action": next_action
    }
