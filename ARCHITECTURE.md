# Architecture: Video Publishing Workflow

## Overview

A daily video means the same work again and again: find an idea, make clips, add sound, and upload to many sites. Plans, creates and publishes one short video every day.

## Diagram

```mermaid
flowchart LR
  n0["Schedule<br/><small>Once a day</small>"]
  n1["Idea and prompts<br/><small>Two AI agents</small>"]
  n2["Clips and sound<br/><small>Wavespeed and Fal AI</small>"]
  n3["Google Sheets<br/><small>Keeps track</small>"]
  n4["Upload<br/><small>Nine sites</small>"]
  n0 --> n1
  n1 --> n2
  n2 --> n3
  n3 --> n4
```

## Components

| Component | Location | Responsibility |
|---|---|---|
| Workflow | `YOUTUBE.JSON` | Import this file into n8n |
| Check | `check_workflow.py` | Tests the links between steps |

## Data flow

1. Start once a day
2. Create an idea and prompts
3. Make clips and sound
4. Merge the video
5. Upload it

## Key design decisions

- A sheet keeps the state between steps
- One upload service instead of nine

## Limitations and current status

**Status:** Walkthrough - file checked, workflow not run

- Not run: needs accounts for OpenAI, Google Sheets, Wavespeed, Fal AI and Blotato
- It publishes without a person checking first
- It looks like an adapted public template
- Fixed waiting times (240 and 60 seconds) instead of asking if the clip is ready, and no step tries again after an error
