# Team Prompts

[**Download the skill (.zip)**](https://github.com/allintz/team-prompts/releases/latest/download/team-prompts.zip) · [Read the instructions your assistant will follow](team-prompts/SKILL.md)

One person tests a prompt in Codex. A colleague highlights a sentence in the output in Google Docs and writes “Where did Friday come from? We never agreed on a deadline.” A third person asks Claude Code to read the comments and suggest a better prompt.

Team Prompts helps you set this up in a shared Google Drive folder. Each version keeps its own prompt, test results and feedback. Anyone with access can start from one **Start here** link, even in a brand-new chat.

## What the skill does

1. **Set up or join a project.** Tell the assistant what the prompt should do and how you'll know if it worked. It can build the shared folder around an existing prompt or help you write the first one. A teammate can join with the **Start here** link and see which version the team is using.
2. **Test a prompt.** Pick a version and an example. The assistant tries the prompt in a fresh session when possible, keeping past reviews out of the test. It saves the original answer alongside a record of the input, version and model so a teammate can check the result.
3. **Review the output.** Discuss it in chat or highlight a passage in Google Docs and leave a comment. The assistant can read the discussion, connect each suggestion to the example that prompted it and record feedback you choose to share. Questions that need a person with the right expertise go on a separate list.
4. **Draft a revision.** Ask what the team would change. The assistant points out disagreements, shows the old and proposed wording side by side and explains what each edit might make worse. You can test the draft on the original failure and a case that already worked.
5. **Publish to the team.** When asked, the assistant makes a new version folder, records what changed and links it from the index. You choose when to make it current. Teammates can still inspect every earlier prompt and its original results.

### Where everything goes

```text
Project folder
├── Start here         Current prompt, links and version history
├── Team guide         Goals, checks and team preferences
├── Inputs             Examples to test
├── Versions
│   ├── v1
│   │   ├── Prompt     Exactly what the model receives before the input
│   │   ├── Runs       One document per test, with comments on the output
│   │   └── Feedback   Reviews and links to the relevant passages
│   └── v2             Same layout, with its own runs and feedback
└── Open questions     Questions, sources, status and answers
```

You can ask for any one step. Reviewing an output doesn't start a rewrite, and drafting a change leaves the team's current prompt in place.

## Get started

1. Download the [skill ZIP](https://github.com/allintz/team-prompts/releases/latest/download/team-prompts.zip). Unzip it and keep the whole `team-prompts` folder together. You can ask your assistant to install it for you, or put the folder in the location below.
2. Connect your assistant to Google Drive and give it access to the folder you want to use. To set up a project it needs to create folders and edit Docs. Reading comments and editing Sheets depend on the specific tools your account has enabled.
3. Start a new chat. Replace the example with your project and paste the folder link. Attach your prompt if you already have one.

> Use Team Prompts to set up a project in [my Google Drive folder]. We want to turn meeting notes into a list of commitments. It's important that the model never makes up a deadline. Help us write a first prompt and give me a link I can send to my team.

| App | Where the file should end up | How to call it |
| --- | --- | --- |
| [Codex](https://learn.chatgpt.com/docs/build-skills) | `~/.agents/skills/team-prompts/SKILL.md` | `$team-prompts` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/team-prompts/SKILL.md` | `/team-prompts` |

## Invite a teammate

Share **Start here** with someone who has access to the project folder. They can install the same download, connect their account and ask the following.

> Use Team Prompts to join [Start here link]. Run the current prompt on the example in Inputs and save the output as a Google Doc.

Someone who just wants to review can comment directly on the output Doc. They only need permission to comment. Then any teammate with access to those comments can ask for a revision.

> Read the feedback and comments on v1. Show me which edits you'd make, what they might make worse and a draft of v2. Leave v1 current.

The team decides what to adopt. Earlier prompts and original outputs stay available. Questions that need a human decision can go in a shared **Open questions** sheet.

## Try it without Google Drive

> Use Team Prompts to set up a local practice project called Meeting notes. Use “List the commitments and deadlines” as v1. Save “Jo will send the slides. Pat will book a room by Thursday.” as a test input. Show me how to check the result.

A good answer should give Pat a Thursday deadline and leave Jo's deadline open. The optional [local starter](team-prompts/scripts/starter.py) uses only Python 3 and writes to a new folder. Local files stay on your machine until you share them.

## What's shared

GitHub hosts the skill. Your team's workspace is separate. The skill uses the assistant and connected accounts you choose. Check the folder's access and your team's policies before using sensitive inputs. A missing connector can limit what the assistant can read or save. See [the setup guide](team-prompts/references/setup.md) for the folder layout and alternatives.
