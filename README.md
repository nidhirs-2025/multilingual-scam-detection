# AI-Based Multilingual Detection of Digital Payment Scams Using NLP

## Project Description
This project is designed to detect fraudulent digital payment messages using Natural Language Processing (NLP) and Machine Learning.

The system allows users to enter a suspicious message and predicts whether it is a Scam or Genuine message.

## Objectives
- Detect fraudulent digital payment messages.
- Identify scam patterns using NLP techniques.
- Support messages in multiple languages.
- Provide a simple and user-friendly interface.

## Technologies Used
- Python
- Natural Language Processing (NLP)
- Machine Learning
- TF-IDF Vectorization
- Logistic Regression
- Gradio
- Google Colab

## Features
- Scam and genuine message classification.
- Simple text input interface.
- Detect Scam button.
- Clear option.
- Flag suspicious messages.

## How It Works
1. User enters a digital payment message.
2. The message is converted into numerical features using TF-IDF.
3. The trained Logistic Regression model analyses the message.
4. The system displays the result as Scam or Genuine.

## Project Files
- `app.py` – Application source code.
- `scam_detection_model.pkl` – Trained machine learning model.
- `scam_vectorizer.pkl` – Saved TF-IDF vectorizer.

## Expected Output
The system displays one of the following:
- SCAM MESSAGE DETECTED
- GENUINE MESSAGE

## Future Enhancements
- Improve detection accuracy using larger multilingual datasets.
- Support additional regional languages.
- Develop a more advanced user interface.
