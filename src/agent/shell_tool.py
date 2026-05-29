"""Shell execution tool for agent graphs."""

from __future__ import annotations

import subprocess

from langchain_core.tools import tool

DEFAULT_TIMEOUT_SECONDS = 30.0


def execute_shell_command(
    command: str,
    *,
    timeout: float = DEFAULT_TIMEOUT_SECONDS,
    cwd: str | None = None,
) -> str:
    """Run a shell command and return stdout, stderr, and exit code."""
    command = command.strip()
    if not command:
        return "[error] command is empty"

    try:
        result = subprocess.run(
            command,
            shell=True,
            capture_output=True,
            text=True,
            timeout=timeout,
            cwd=cwd,
            check=False,
        )
    except subprocess.TimeoutExpired:
        return f"[error] command timed out after {timeout}s"
    except OSError as exc:
        return f"[error] {exc}"

    parts: list[str] = []
    if result.stdout:
        parts.append(result.stdout.rstrip("\n"))
    if result.stderr:
        stderr = result.stderr.rstrip("\n")
        parts.append(f"[stderr]\n{stderr}")
    parts.append(f"[exit_code] {result.returncode}")
    return "\n".join(parts)


@tool
def run_shell(command: str) -> str:
    """Execute a shell command on the host and return stdout, stderr, and exit code.

    Args:
        command: Shell command string, e.g. ``ls -la`` or ``echo hello``.
    """
    return execute_shell_command(command)


SHELL_TOOLS = [run_shell]
