#!/usr/bin/env python3
"""Create a local team prompt workspace using only the Python standard library."""

import argparse
from datetime import date
from pathlib import Path


def nonempty(text):
    if not text.strip():
        raise argparse.ArgumentTypeError("Enter a value with at least one visible character.")
    return text.strip()


def write_new(path, text):
    with path.open("x", encoding="utf-8", newline="\n") as file:
        file.write(text)


def create_workspace(dest, name, goal, prompt):
    # Read the source first so a missing prompt leaves the destination untouched.
    content = prompt.read_bytes() if prompt is not None else None
    dest.mkdir(parents=True, exist_ok=False)
    (dest / "Inputs").mkdir()
    versions = dest / "Versions"
    versions.mkdir()
    write_new(dest / "Open questions.csv", "Question,Source,Status,Answer\n")
    write_new(dest / "Team guide.md", f"""# Team guide for {name}

## Goal

{goal}

## How to work together

1. Put source material the team can use in [Inputs](Inputs/).
2. Record unresolved questions and their sources in [Open questions](Open%20questions.csv).
3. Give each prompt its own folder in [Versions](Versions/), starting with `v1`.
   Save the prompt as `Prompt.md`, test results in `Runs/` and observations in `Feedback.md`.
4. Keep earlier versions intact. When the team chooses a version, update the link in [Start here](Start%20here.md).
""")
    if content is None:
        current = "There is no current version. Ask Team Prompts to help write the first prompt."
        history = "No versions yet."
    else:
        first = versions / "v1"
        first.mkdir()
        (first / "Runs").mkdir()
        with (first / "Prompt.md").open("xb") as file:
            file.write(content)
        write_new(first / "Feedback.md", """# Feedback on v1

Link to the [run](Runs/) you reviewed. Describe what you expected, what happened
and what you would change next.
""")
        current = """The current version is [v1](Versions/v1/Prompt.md).

Browse [runs](Versions/v1/Runs/) or [leave feedback](Versions/v1/Feedback.md)."""
        history = f"- [v1](Versions/v1/Prompt.md) · {date.today().isoformat()} · Original prompt"
    write_new(dest / "Start here.md", f"""# {name}

{goal}

{current}

Read the [team guide](Team%20guide.md), browse [inputs](Inputs/) or check [open questions](Open%20questions.csv).

## Join this project

Give your assistant access to this folder. In a new chat, try the following.

> Use Team Prompts to join the project in this folder. Read Start here.md and show me how to help.

## Version history

{history}

[All versions](Versions/)
""")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dest", type=Path, metavar="DEST", help="New workspace folder")
    parser.add_argument("--name", required=True, type=nonempty, help="Project name")
    parser.add_argument("--goal", required=True, type=nonempty, help="What the prompt should achieve")
    parser.add_argument("--prompt", type=Path, metavar="FILE", help="Existing prompt to copy into v1")
    args = parser.parse_args()
    try:
        create_workspace(args.dest, args.name, args.goal, args.prompt)
    except FileExistsError as error:
        parser.error(f"{error.filename} already exists. Choose a new destination.")
    except OSError as error:
        parser.error(str(error))
    print(f"Created {args.dest / 'Start here.md'}")


if __name__ == "__main__":
    main()
