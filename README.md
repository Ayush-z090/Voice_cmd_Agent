# 🎤 Real-Time Voice Assistant with Deepgram + Groq

A real-time voice assistant that combines Deepgram's speech-to-text with Groq's LLM for intelligent voice interactions.

## 🚀 Features

- **Real-time Speech Recognition**: Using Deepgram's `flux-general-en` model
- **AI-Powered Responses**: Powered by Groq's Llama 3.3 70B model
- **Low-Latency Audio Processing**: PyAudio for real-time audio capture
- **Debounced Transcript Processing**: Configurable debouncing to optimize API calls
- **Asynchronous Architecture**: Efficient handling of concurrent tasks
- **Dual LLM Processing**: Supports both instruction-based and command-based responses

## 📁 Project Structure
├── voice_assistant.py # Main application file
├── .env # Environment variables (not in repo)
├── requirements.txt # Dependencies
└── README.md # This file