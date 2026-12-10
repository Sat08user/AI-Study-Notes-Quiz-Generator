
# AI Study Notes & Quiz Generator

## Project Overview
The AI Study Notes & Quiz Generator is a Generative AI application developed using Python, Streamlit and the Groq API.

It helps students generate short study notes and multiple-choice questions by entering a topic.

## Objectives
- Generate study notes automatically.
- Create five multiple-choice questions.
- Display four options for each question.
- Provide an answer key.
- Make learning easier for students.

## Technologies Used
- Python
- Streamlit
- Groq API
- Visual Studio Code

## Features
1. Enter any study topic.
2. Generate AI-powered study notes.
3. Generate five MCQs.
4. Display the correct answers.
5. Handle empty inputs and errors.

## Project Structure

AI_Study_Notes_Generator/
- app.py
- requirements.txt
- .env
- .env.example
- .gitignore
- README.md

## Installation

### 1. Install required packages

```bash
pip install -r requirements.txt
```

### 2. Configure API Key

Create a `.env` file and add your Groq API key:

GROQ_API_KEY=your_groq_api_key_here

### 3. Run the Application

```bash
streamlit run app.py
```

## Expected Output
The application generates:
- Short study notes.
- Five multiple-choice questions.
- Four options per question.
- An answer key.

## Conclusion
This project demonstrates how Generative AI can be used to create educational content and support students in their learning process.
