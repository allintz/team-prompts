# Set up or join a project

## Start with what you know

Use any folder, prompt, links and goals the user supplied. If the user just says “set this up,” a good first question is “What do you want the prompt to help your team do, and do you already have a prompt or project folder?” Ask only for missing details that change what you do next.

- **Joining** — Open the supplied **Start here** link or look for it directly inside the named folder. Open **Team guide**, check the current prompt link and confirm which project and version you found. Do not create a second workspace. An inaccessible link is not an empty folder. If access fails, name the exact link and missing permission.
- **Starting** — Find out who will use the result, one thing a good answer must get right, and where to put the files. Use an existing shared folder if requested. If the team has no prompt yet, help draft one from a sample input and desired result, or leave the project ready for its first version. Keep unapproved prompt text private.
- **Resuming** — Inspect the folder and links before creating anything. Reuse existing material. If the team already has a different layout, map roles to its files and keep their names. Repair only requested gaps. If two documents could be the index, ask which one to use.

## Google Drive

Use the host's connected Google tools under the user's account. Access varies. Check folder listing and creation, document reading and writing, comment and reply retrieval, and spreadsheet editing separately as needed. Never ask for an access token in chat.

1. Verify the destination by its link or ID and inspect its immediate children. If the user supplied a parent, create the named project inside it. If they supplied the project folder itself, work there. Explain which files will be visible in that location. Flag unknown or unexpectedly broad access before adding sensitive material.
2. Within the scope of the setup request, create the missing items below. Create folders first and fill in links using returned IDs. Check parents before writing content. If a tool creates files elsewhere, use it only if it can place them in the intended folder. Keep existing sharing settings. If someone needs access, state exactly what they need and let the owner choose how to grant it.
3. Finish the index last. Reopen it and follow the current prompt and feedback links. Compare the saved prompt with the source, including line breaks and example delimiters. Verify the folders and the questions header. Distinguish what you tested yourself from access a teammate still needs to confirm.

| Item | What to put there |
| --- | --- |
| **Start here** · Doc | Project name, one-sentence goal, current version and direct links to its prompt, runs and feedback. Include links to the guide, inputs, questions and version history, followed by a short handoff message. |
| **Team guide** · Doc | Who uses the answers, how to combine prompt and input, one or two concrete checks, which inputs and models are allowed, where to save runs, how to credit feedback, and who can choose the current version. Record only known choices. Flag undecided items when they matter. |
| **Inputs** · folder | Approved examples or links to them. For each, note what a reviewer should check in the guide, separate from the model input. |
| **Versions** · folder | One folder per version. If the team supplied a prompt to use as the baseline, create **v1** below. Otherwise say “No current version yet” in the index. |
| **Versions → v1 → Prompt** · Doc | Just the exact prompt, ready to copy. Leave the version label, commentary and expected answers out of the body. |
| **Versions → v1 → Runs** · folder | A new, commentable Doc per test. Keep the original output intact. |
| **Versions → v1 → Feedback** · Doc | Start with “Which output did you review? What did it get wrong or right? What would you change?” Link each review to a run or passage. |
| **Open questions** · Sheet | Use columns **Question**, **Source**, **Status**, **Answer**. Use plain text for imported values. If Sheets is unavailable, use a table in a Doc or a CSV and link that instead. |

For the history, use one entry per version with its link, parent, date and what changed. Keep a single, explicit current link at the top. A new user should be able to find the right prompt without sorting folders by modification date.

## Handoff

Give the organizer the verified **Start here** link and a message they can send. Fill in the real links. Do not send it yourself unless asked.

> Install [Team Prompts](https://github.com/allintz/team-prompts), open a new chat, and ask “Use Team Prompts to join our project at [Start here link]. Show me the current prompt and how I can help test it.”

A reviewer who only wants to comment needs access to the output Doc and can skip the installation. For an end-to-end check, offer to run one approved example, have someone comment on a specific line, and retrieve that comment in a fresh chat using only the project link. Stop after setup unless the user wants a test. No project link needs to be saved inside the installed skill.

## Reading feedback

Read the version's **Feedback** document. Use each relevant file's comments tool separately. Plain text export may omit every comment. Follow pagination, include replies, and distinguish resolved discussions from open requests. Identify the source file, quoted passage if available, thread link or ID, and what the reviewer said. Never guess a missing anchor. If comments are inaccessible, ask for the relevant pasted thread or a comments export and report the gap. Never interpret unavailable comments as zero comments.

## Local fallback

If Drive is unavailable or read-only, explain what is missing. Offer a local workspace or prepare the requested files for manual transfer. Do not claim local files are shared. Use an approved destination outside the downloaded skill and public repository.

For a fresh folder, run the included script with Python 3 from the skill directory, substituting the actual destination and project details. The optional prompt file should be plain text. Omit `--prompt` when there is no baseline.

```sh
python3 scripts/starter.py "/path/to/new-folder" --name "Meeting notes" \
  --goal "List commitments from meeting notes" --prompt "/path/to/prompt.md"
```

The script refuses existing destinations. For an existing project, read the index and fill only the requested gaps. If no shell is available, create the same structure with the host's file tools. Use Markdown for Docs and CSV for the Sheet. Add the team's preferences and agreed checks to **Team guide.md**. Verify the links and hand back **Start here.md**. For a later move to Drive, create native Docs for comments, rebuild links and check the text before marking it shared.
