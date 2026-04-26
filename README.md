# ASTRA – Multilingual AI Voice-Controlled Robotic System

A multilingual (English, Hindi, Telugu) AI-powered robotic system with laptop-based GPT processing and ESP32 hardware control.

## Features
- Multilingual voice commands (English, Hindi, Telugu)
- Cloud speech-to-text via Sarvam AI
- Soft wake-word detection
- Real-time HTTP-based Wi-Fi communication (Laptop ↔ ESP32)
- Intelligent command classification: conversational vs. motion control
- Robotic motion: forward, backward, left, right, stop

## Architecture
```
[Microphone] --> [Laptop: Sarvam AI STT] --> [GPT Classification]
                                                      |
                                          [HTTP POST to ESP32]
                                                      |
                                          [Motor Driver / Robot]
```

## Hardware
- ESP32 (Wi-Fi enabled microcontroller)
- L298N Motor Driver
- DC Motors x4
- Laptop/PC for AI processing

## Software Setup
```bash
pip install -r requirements.txt
# Set your Sarvam AI and OpenAI API keys in .env
python astra_controller.py
```

## ESP32 Setup
Flash `esp32_server/esp32_server.ino` — it hosts an HTTP server that receives motion commands.

## Commands Supported
| Voice Command | Action |
|---------------|--------|
| "आगे चलो" / "Move forward" / "ముందుకు వెళ్ళు" | Forward |
| "रुको" / "Stop" / "ఆగు" | Stop |
| "बाएं मुड़ो" / "Turn left" / "ఎడమవైపు తిరుగు" | Left |
| "दाएं मुड़ो" / "Turn right" / "కుడివైపు తిరుగు" | Right |
