import ast
import subprocess
import tempfile
from pathlib import Path
import uuid


def run_tests(source_code, generated_tests):

    ast.parse(source_code)
    ast.parse(generated_tests)

    with tempfile.TemporaryDirectory() as temp_dir:

        work_dir = Path(temp_dir)

        (work_dir / "submitted_code.py").write_text(
            source_code,
            encoding="utf-8"
        )

        (work_dir / "test_submitted_code.py").write_text(
            generated_tests,
            encoding="utf-8"
        )

        container_name = f"ai-se-{uuid.uuid4().hex}"

        command = [
            "docker", "run",
            "--rm",
            "--name", container_name,
            "--network", "none",
            "--memory", "256m",
            "--cpus", "1",
            "--pids-limit", "64",
            "--cap-drop", "ALL",
            "--security-opt", "no-new-privileges",
            "--read-only",
            "--tmpfs", "/tmp:size=32m",
            "-v", f"{work_dir}:/app:ro",
            "ai-se-sandbox"
        ]

        try:
            result = subprocess.run(
                command,
                capture_output=True,
                text=True,
                timeout=30,
                encoding="utf-8",
                errors="replace"
            )

            return {
                "stdout": result.stdout[:50000],
                "stderr": result.stderr[:50000],
                "returncode": result.returncode
            }

        except subprocess.TimeoutExpired:

            return {
                "stdout": "",
                "stderr": "Execution exceeded 30 seconds.",
                "returncode": -1
            }

        except FileNotFoundError:

            return {
                "stdout": "",
                "stderr": "Docker could not be found.",
                "returncode": -2
            }

        finally:

            try:
                subprocess.run(
                    ["docker", "rm", "-f", container_name],
                    capture_output=True,
                    timeout=10
                )

            except (FileNotFoundError, subprocess.TimeoutExpired):
                pass