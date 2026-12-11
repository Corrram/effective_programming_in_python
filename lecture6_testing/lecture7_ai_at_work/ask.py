import os
from pathlib import Path

from openai import OpenAI

# The key of Lecture 3: the variable OWUI_KEY, or the file you made for OpenCode.
KEY_FILE = Path.home() / ".config" / "opencode" / "ufr-key.txt"
client = OpenAI(
    base_url="https://openwebui.uni-freiburg.de/api",
    api_key=os.environ.get("OWUI_KEY") or KEY_FILE.read_text().strip(),
)


def ask(question, model="ufr/chat-fast", instructions=None):
    if instructions is None:
        messages = [{"role": "user", "content": question}]
    else:
        messages = [
            {"role": "system", "content": instructions},
            {"role": "user", "content": question},
        ]
    response = client.chat.completions.create(
        model=model,
        messages=messages,
    )
    print(response.choices[0].message.content)


if __name__ == "__main__":
    question = "*Name one risk measure for a share portfolio."
    ask(question)
    ask(
        question,
        instructions="answer in at most five words",
    )
    ask("Which files are in the folder in which this program runs?")
