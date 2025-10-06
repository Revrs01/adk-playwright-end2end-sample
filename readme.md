# adk-playwright-end2end-sample

## Overview
This project demonstrates the use of the Agent Development Kit (ADK) to build an end-to-end web agent. The agent interacts with web pages, performs actions, and provides responses based on user queries. The project is built using Python and leverages libraries such as `google.adk`, and `playwright`.

## Features
- Web agent capable of interacting with web pages.
- Asynchronous task handling using `asyncio`.
- Configurable logging and session management.
- Integration with external APIs (e.g., Google API, Ollama API).

## Prerequisites
- Python 3.12 or higher
- Virtual environment (recommended)
- Required dependencies (see `pyproject.toml`)

## Setup

### 1. Clone the Repository
```bash
git clone git@github.com:Revrs01/adk-playwright-end2end-sample.git
cd adk-playwright-end2end-sample
```
### 2. Install Dependencies
```
uv sync
```

## Project Structure
```
tryout-adk/
├── src/
│   ├── agentFactory.py       # Factory for creating agents
│   ├── callbacks.py          # Callback handlers for agent events
│   ├── main.py               # Entry point of the application
│   ├── conf/
│   │   ├── app_config.py     # Application configuration
│   │   ├── logger_config.py  # Logger configuration
│   ├── tasks/
│       ├── end2end.py        # End-to-end task definitions
├── .env                      # Environment variables (ignored by Git)
├── pyproject.toml            # Project dependencies
├── README.md                 # Project documentation
```

## Logging
Logs are stored in the `logs/` directory. Each run generates a log file with a timestamp, e.g., `run_20251006_153415.log`.
