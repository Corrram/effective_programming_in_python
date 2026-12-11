# agent.py
import json
import os
import platform
import subprocess
from pathlib import Path

from openai import OpenAI

KEY_FILE = Path.home() / ".config" / "opencode" / "ufr-key.txt"
client = OpenAI(
    base_url="https://openwebui.uni-freiburg.de/api",
    api_key=os.environ.get("OWUI_KEY") or KEY_FILE.read_text().strip(),
)
MODEL = "ufr/coding-fast"

INSTRUCTIONS = (
    "You work in the folder of a small Python project. "
    f"The computer runs {platform.system()}. "
    "Use the tools to look things up instead of guessing. Answer briefly."
)


# --- The tools: ordinary Python functions --------------------------------
def read_file(path):
    return Path(path).read_text(encoding="utf-8")


def run_command(command):
    done = subprocess.run(
        command,
        shell=True,
        capture_output=True,
        text=True,
        errors="replace",
        check=False,  # a failing command is an answer for the model too
        timeout=120,
    )
    return done.stdout + done.stderr


def list_files(folder):
    return "\n".join(sorted(entry.name for entry in Path(folder).iterdir()))


FUNCTIONS = {
    "read_file": read_file,
    "run_command": run_command,
    "list_files": list_files,
}


# --- What the model is told about the tools ------------------------------
def describe(name, description, parameter):
    """The description of a tool with one text parameter."""
    return {
        "type": "function",
        "function": {
            "name": name,
            "description": description,
            "parameters": {
                "type": "object",
                "properties": {parameter: {"type": "string"}},
                "required": [parameter],
            },
        },
    }


TOOLS = [
    describe("read_file", "Read a text file of the project.", "path"),
    describe("run_command", "Run a shell command and return its output.", "command"),
    describe("list_files", "List the names of the files in a folder.", "folder"),
]


# --- The program decides whether a call runs -----------------------------
def run_tool(name, arguments):
    """Ask the user, then run the tool. `arguments` is JSON text."""
    print(f"-> {name}({arguments})")
    if input("   allow? [y/n] ").strip().lower() != "y":
        return "The user did not allow this call."
    try:
        return FUNCTIONS[name](**json.loads(arguments))[:4000]
    except Exception as error:  # noqa: BLE001 - the model reads the error and can react
        return f"Error: {error}"


# --- The loop -------------------------------------------------------------
def agent(task, max_steps=10):
    messages = [
        {"role": "system", "content": INSTRUCTIONS},
        {"role": "user", "content": task},
    ]
    for step in range(max_steps):
        response = client.chat.completions.create(
            model=MODEL, messages=messages, tools=TOOLS
        )
        reply = response.choices[0].message
        messages.append(reply)
        if not reply.tool_calls:  # no tool call: done
            return reply.content
        for call in reply.tool_calls:
            result = run_tool(call.function.name, call.function.arguments)
            messages.append(
                {"role": "tool", "tool_call_id": call.id, "content": result}
            )
    return "Stopped: step limit reached."


if __name__ == "__main__":
    print(agent(input("Task: ")))
