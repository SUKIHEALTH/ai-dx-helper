# AI Differential Diagnosis Helper

A simple, secure Gradio app that helps doctors generate AI-powered differential diagnoses using their own OpenAI API key.

## Features

- Enter patient symptoms, age, duration, and history
- Get a structured list of differential diagnoses with confidence scores and red flags
- Runs locally in-browser — API key is never stored
- Built with GPT-4o via OpenAI

## How to Use

1. Clone or download this repo
2. Run `app.py` locally or deploy to [Hugging Face Spaces](https://huggingface.co/spaces)
3. Paste your OpenAI API key in the interface
4. Enter patient details and click "Submit"

## Requirements

- Python 3.9+
- `gradio`
- `openai`

Install via:
```bash
pip install -r requirements.txt
