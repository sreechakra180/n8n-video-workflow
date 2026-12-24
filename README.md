# Video Publishing Workflow

Plans, creates and publishes one short video every day.

<!-- demo:start -->
[![Watch the demo of Video Publishing Workflow](https://sreechakra180.github.io/project-videos/n8n-video-workflow/thumb.jpg)](https://sreechakra180.github.io/project-videos/n8n-video-workflow/)

**[Watch the video](https://sreechakra180.github.io/project-videos/n8n-video-workflow/)** (3:10, AI voice) · [Google Drive](https://drive.google.com/file/d/1uM8vNbn8yo4rs6kidWSyCi1FJTUKSM6a/view) · **[MP4 file](https://sreechakra180.github.io/project-videos/n8n-video-workflow/video.mp4)** · [Architecture](./ARCHITECTURE.md) · [Narration script](./DEMO_SCRIPT.md)

**Status:** Walkthrough - file checked, workflow not run
<!-- demo:end -->

## The problem

A daily video means the same work again and again: find an idea, make clips, add sound, and upload to many sites.

## What it does

- 35 connected steps
- Idea, clips, sound and final cut
- Upload steps for nine sites
- Check without n8n

## How it works

```mermaid
flowchart LR
    n00["Schedule<br/>Once a day"]
    n10["Idea and prompts<br/>Two AI agents"]
    n20["Clips and sound<br/>Wavespeed and Fal AI"]
    n30["Google Sheets<br/>Keeps track"]
    n40["Upload<br/>Nine sites"]
    n00 --> n10
    n10 --> n20
    n20 --> n30
    n30 --> n40
```

| Part | Where | What it does |
|---|---|---|
| Workflow | `YOUTUBE.JSON` | Import this file into n8n |
| Check | `check_workflow.py` | Tests the links between steps |

## Design decisions

- A sheet keeps the state between steps
- One upload service instead of nine

## Run it

```
python check_workflow.py
Import YOUTUBE.JSON in n8n and add your own accounts
```

## Built with

n8n, GPT-4.1, Wavespeed AI, Fal AI, Blotato, Google Sheets

## Known limits

- Not run: needs accounts for OpenAI, Google Sheets, Wavespeed, Fal AI and Blotato
- It publishes without a person checking first
- It looks like an adapted public template
