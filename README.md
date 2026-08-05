# Asana Task Agent

A lightweight Python agent that creates tasks on Asana using raw HTTP requests to the Asana API — no SDK, no framework overhead.

## What it does
- [1-2 lines: e.g. "Takes a task description and creates it in a specified Asana project/workspace via direct API calls"]

## Why raw Python (no SDK)
Built from scratch to understand REST API auth, request handling, and error handling at a lower level rather than relying on the official asana-python SDK.

## Tech
- Python
- `requests` library
- Asana REST API (Personal Access Token auth)

## Setup
1. Clone the repo
2. `pip install -r requirements.txt`
3. Add your Asana Personal Access Token to a `.env` file (never commit this)
4. Run: `python main.py`

## Example
[Show a quick before/after — input you give it → task that appears in Asana. A screenshot or GIF here helps a lot.]

## What I'd add next
- [ ] Error handling for rate limits
- [ ] Support for due dates / assignees
- [ ] CLI interface
