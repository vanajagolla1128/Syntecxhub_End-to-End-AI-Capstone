# 🤖 End-to-End AI Assistant with Face Authentication

## 📌 About the Project

This project is a simple AI assistant built using Python that combines face detection, voice/text interaction, and command execution into one system.

The idea was to create a small end-to-end pipeline where:
1. The system first checks the user using the webcam (face detection)
2. Then allows the user to give commands using voice or text
3. Finally executes those commands like opening websites or searching online

---

## 🚀 Features

- Face authentication using webcam
- Voice command support (speech recognition)
- Text input option (fallback)
- Opens websites like YouTube and Google
- Performs basic Google search
- Shows output in a GUI window
- Saves command history

---

## 🧠 Technologies Used

- Python
- OpenCV (for face detection)
- SpeechRecognition (for voice input)
- Tkinter (for GUI)

---

## 📁 Project Structure

ai_assistant/
│── main.py 
│── gui.py 
│── face_auth.py 
│── voice.py 
│── commands.py 
│── history.txt 
│── README.md

---

## ⚙️ How to Run

1. Install required libraries:
pip install opencv-python
SpeechRecognition pyttsx3 pyaudio

2. Run the project:
python main.py
---

## 🎯 How It Works

- When the program starts, it opens the camera and checks for a face
- Once a face is detected, the GUI opens
- The user can then give commands using voice or text
- The system processes the command and performs the action

---

## 🧪 Example Commands

- open youtube
- open google
- search machine learning
- what time is it
- exit

---

## 📌 What I Learned

While building this project, I learned:
- How to integrate different modules into a single system
- Basics of computer vision using OpenCV
- How speech recognition works
- Designing a simple GUI in Python
- Writing modular and reusable code

---

## 🔮 Future Improvements

- Add face recognition for specific users
- Improve UI design
- Add more smart commands
- Integrate AI chatbot for better responses

---

## 👨‍💻 Author

VANAJA GOLLA