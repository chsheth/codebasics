# Workout Plan Generator

A single-page Streamlit app that turns your fitness goal, experience level, schedule, equipment and limitations into a weekly workout plan, using an LLM through the Groq API.

## Setup

Requires Python 3.10 or later and a [Groq API key](https://console.groq.com/keys). Run these commands from this folder (`assn/assn1`):

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
echo "GROQ_API_KEY=your_key_here" > .env
```

Keep `.env` out of git, since it holds your key.

## Run

```bash
streamlit run app_v2.py   # latest version
streamlit run app.py      # earlier version
```

## Features (`app_v2.py`)

- Structured inputs: name, age group, goal, experience level, days per week, equipment and limitations
- Day-by-day plan with exercises, sets, reps and rest
- Friendly messages for invalid inputs, API failures and empty responses
- The last plan stays on screen across reruns and can be downloaded as Markdown

Generated plans are not medical advice. Check with a doctor or physiotherapist if you have an injury or medical condition.
