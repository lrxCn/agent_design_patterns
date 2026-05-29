"""Unit tests for shell tool."""

from agent.shell_tool import execute_shell_command, run_shell


def test_execute_shell_command_runs_echo() -> None:
    output = execute_shell_command("echo hello")
    assert "hello" in output
    assert "[exit_code] 0" in output


def test_execute_shell_command_rejects_empty_command() -> None:
    assert execute_shell_command("   ") == "[error] command is empty"


def test_run_shell_tool_invokes_command() -> None:
    output = run_shell.invoke({"command": "echo tool"})
    assert "tool" in output
    assert "[exit_code] 0" in output
