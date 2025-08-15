import gradio as gr
from openai import OpenAI

# Differential diagnosis function
def get_differential_diagnoses(symptoms, age, duration, history, api_key):
    if not api_key:
        return "Please enter your OpenAI API key."

    prompt = f"""
Given this patient info, return up to 5 differential diagnoses with confidence (High, Medium, Low) and red flags.

Symptoms: {symptoms}
Age: {age}
Duration: {duration}
History: {history}
"""

    try:
        client = OpenAI(api_key=api_key)
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": "You are an AI medical assistant providing differentials."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.4
        )
        result = response.choices[0].message.content
        return result

    except Exception as e:
        return f"Error: {e}"

# UI elements
iface = gr.Interface(
    fn=get_differential_diagnoses,
    inputs=[
        gr.Textbox(label="Symptoms", lines=2),
        gr.Number(label="Age"),
        gr.Textbox(label="Duration"),
        gr.Textbox(label="Medical History", lines=2),
        gr.Textbox(label="OpenAI API Key", type="password")
    ],
    outputs=gr.Textbox(label="Differential Diagnoses", lines=10),
    title="AI Differential Diagnosis Helper",
    description="Enter patient details + OpenAI API key to generate AI-supported differentials."
)

# 🚀 Launch (no indent!)
iface.launch()
