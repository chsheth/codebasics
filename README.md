# codebasics

Course material and assignment work from the Codebasics AI Engineering Cohort.

## Layout

| Folder | Topic |
|---|---|
| `Session-1-Resources` | AI landscape and Python |
| `Session-2-Resources` | LLMs and embeddings |
| `Session-3-Resources` | Vector databases and RAG |
| `Session-4-Resources` | LangChain, Docling and chunking |
| `Session-5-Resources` | Advanced RAG |
| `Session-6-Resources` | AI agents and routing |
| `Session-7-Resources` | AI orchestration with LangGraph |
| `Session-8-Resources` | Multi-agent systems |
| `Office-Hours-Resources` | Office hours and revision session |
| `assn/assn1` | Assignment 1: Streamlit workout plan generator |

## Setup

Requires [uv](https://docs.astral.sh/uv/) and Python 3.14.

```bash
uv sync
cp -n .env.example .env   # then add your Groq API key
```

Some notebooks install additional packages with `pip install` in their own cells.

## Run the assignment app

```bash
uv run streamlit run assn/assn1/app.py
```
