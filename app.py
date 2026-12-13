import gradio as gr
import joblib
import csv
import os
from datetime import datetime

model = joblib.load("scam_detection_model.pkl")
vectorizer = joblib.load("scam_vectorizer.pkl")

def detect_scam(message):
    if not message or not message.strip():
        return "⚠️ Please enter a message."

    message_vector = vectorizer.transform([message])
    prediction = model.predict(message_vector)[0]

    if prediction == 1:
        return "🚨 SCAM MESSAGE DETECTED"
    elif prediction == 0:
        return "✅ GENUINE MESSAGE"
    return "⚠️ Unable to classify this message."

def flag_message(message):
    if not message or not message.strip():
        return "Please enter a message before flagging."

    file_exists = os.path.exists("flagged_messages.csv")

    with open("flagged_messages.csv", "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(["Message", "Date and Time"])
        writer.writerow([message, datetime.now().strftime("%Y-%m-%d %H:%M:%S")])

    return "🚩 Message successfully flagged!"

def clear_all():
    return "", "", ""

with gr.Blocks(title="Multilingual Scam Detection System") as demo:
    gr.Markdown("""
    # 🔐 AI-Based Multilingual Scam Detection System
    Enter a digital payment message to check whether it is Scam or Genuine.
    """)

    message_input = gr.Textbox(
        label="Enter Your Message",
        placeholder="Paste your suspicious payment message here...",
        lines=5
    )

    with gr.Row():
        clear_button = gr.Button("Clear")
        detect_button = gr.Button("Detect Scam", variant="primary")

    result_output = gr.Markdown()
    flag_button = gr.Button("Flag")
    flag_output = gr.Markdown()

    detect_button.click(detect_scam, message_input, result_output)
    clear_button.click(clear_all, outputs=[message_input, result_output, flag_output])
    flag_button.click(flag_message, message_input, flag_output)

demo.launch(
    server_name="0.0.0.0",
    server_port=7860,
    auth=("admin", "scam123")
)
