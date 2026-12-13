import gradio as gr
import joblib
import os
import csv
import json
import hashlib
import secrets
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

model = joblib.load(os.path.join(BASE_DIR, "scam_detection_model.pkl"))
vectorizer = joblib.load(os.path.join(BASE_DIR, "scam_vectorizer.pkl"))

USER_FILE = os.path.join(BASE_DIR, "users.json")


def load_users():
    if os.path.exists(USER_FILE):
        with open(USER_FILE, "r") as f:
            return json.load(f)
    return {}


def save_users(users):
    with open(USER_FILE, "w") as f:
        json.dump(users, f)


def hash_password(password, salt):
    return hashlib.pbkdf2_hmac(
        "sha256", password.encode(), salt.encode(), 100000
    ).hex()


def register(username, password):
    username = username.strip()

    if not username or not password:
        return "Enter both username and password."

    users = load_users()

    if username in users:
        return "Username already exists. Please login."

    salt = secrets.token_hex(16)
    users[username] = {
        "salt": salt,
        "password": hash_password(password, salt)
    }

    save_users(users)
    return "Account created successfully! Please login."


def login(username, password):
    users = load_users()

    if username not in users:
        return False, "Account not found. Please register."

    salt = users[username]["salt"]

    if users[username]["password"] == hash_password(password, salt):
        return True, "Login successful!"

    return False, "Incorrect password."


def detect_scam(message):
    if not message or not message.strip():
        return "⚠️ Please enter a message."

    message_vector = vectorizer.transform([message])
    prediction = model.predict(message_vector)[0]

    if prediction == 1:
        return "🚨 SCAM MESSAGE DETECTED"

    return "✅ GENUINE MESSAGE"


def flag_message(message):
    if not message or not message.strip():
        return "Please enter a message first."

    file_path = os.path.join(BASE_DIR, "flagged_messages.csv")
    exists = os.path.exists(file_path)

    with open(file_path, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)

        if not exists:
            writer.writerow(["Message", "Date and Time"])

        writer.writerow([
            message,
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ])

    return "🚩 Message flagged successfully!"


def login_action(username, password):
    success, message = login(username, password)

    if success:
        return (
            gr.update(visible=False),
            gr.update(visible=True),
            message
        )

    return (
        gr.update(visible=True),
        gr.update(visible=False),
        message
    )


def logout():
    return gr.update(visible=True), gr.update(visible=False)


with gr.Blocks(title="AI Scam Detection System") as demo:

    gr.Markdown("""
    # 🔐 AI-Based Multilingual Scam Detection System
    """)

    with gr.Column(visible=True) as login_page:

        gr.Markdown("## Welcome Back!")
        gr.Markdown("Login to access the Scam Detection System")

        username = gr.Textbox(label="Username")
        password = gr.Textbox(label="Password", type="password")

        login_button = gr.Button("Login", variant="primary")

        gr.Markdown("### New User? Create an Account")

        new_username = gr.Textbox(label="Create Username")
        new_password = gr.Textbox(
            label="Create Password", type="password"
        )

        register_button = gr.Button("Create Account")

        login_status = gr.Markdown()

        register_button.click(
            register,
            inputs=[new_username, new_password],
            outputs=login_status
        )

    with gr.Column(visible=False) as dashboard:

        gr.Markdown("""
        # 🛡️ Scam Detection Dashboard
        Enter a digital payment message to check whether it is
        Scam or Genuine.
        """)

        message_input = gr.Textbox(
            label="Enter Your Message",
            placeholder="Paste your suspicious message here...",
            lines=5
        )

        detect_button = gr.Button(
            "Detect Scam", variant="primary"
        )

        result_output = gr.Markdown()

        flag_button = gr.Button("🚩 Flag Message")
        flag_output = gr.Markdown()

        logout_button = gr.Button("Logout")

        detect_button.click(
            detect_scam,
            inputs=message_input,
            outputs=result_output
        )

        flag_button.click(
            flag_message,
            inputs=message_input,
            outputs=flag_output
        )

        logout_button.click(
            logout,
            outputs=[login_page, dashboard]
        )

    login_button.click(
        login_action,
        inputs=[username, password],
        outputs=[login_page, dashboard, login_status]
    )


demo.launch(
    server_name="0.0.0.0",
    server_port=int(os.environ.get("PORT", 7860))
)
