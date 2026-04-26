"""
ASTRA - Multilingual AI Voice-Controlled Robot
Laptop-side controller: STT --> GPT classification --> ESP32 HTTP command
"""

import os
import requests
import sounddevice as sd
import scipy.io.wavfile as wav
import tempfile

ESP32_IP = "http://192.168.1.100"  # Update with your ESP32's IP
SARVAM_API_KEY = os.getenv("SARVAM_API_KEY", "your_key_here")

MOTION_COMMANDS = {
    "forward": ["आगे", "forward", "ముందుకు", "age"],
    "backward": ["पीछे", "backward", "వెనక్కు"],
    "left": ["बाएं", "left", "ఎడమ"],
    "right": ["दाएं", "right", "కుడి"],
    "stop": ["रुको", "stop", "ఆగు", "ruko"],
}

def record_audio(duration=3, sample_rate=16000):
    print("[ASTRA] Listening...")
    audio = sd.rec(int(duration * sample_rate), samplerate=sample_rate, channels=1, dtype='int16')
    sd.wait()
    tmp = tempfile.NamedTemporaryFile(suffix=".wav", delete=False)
    wav.write(tmp.name, sample_rate, audio)
    return tmp.name

def transcribe_audio(filepath):
    with open(filepath, "rb") as f:
        response = requests.post(
            "https://api.sarvam.ai/speech-to-text",
            headers={"api-subscription-key": SARVAM_API_KEY},
            files={"file": f},
            data={"language_code": "hi-IN", "model": "saarika:v2"}
        )
    return response.json().get("transcript", "")

def classify_command(text):
    text_lower = text.lower()
    for action, keywords in MOTION_COMMANDS.items():
        if any(kw in text_lower for kw in keywords):
            return action
    return "conversational"

def send_to_robot(command):
    try:
        r = requests.post(f"{ESP32_IP}/command", json={"action": command}, timeout=3)
        print(f"[ASTRA] Sent '{command}' -> {r.status_code}")
    except Exception as e:
        print(f"[ASTRA] Error sending command: {e}")

def main():
    print("[ASTRA] System Ready. Say a command!")
    while True:
        audio_file = record_audio()
        transcript = transcribe_audio(audio_file)
        print(f"[ASTRA] Heard: {transcript}")
        command = classify_command(transcript)
        print(f"[ASTRA] Classified: {command}")
        if command != "conversational":
            send_to_robot(command)
        else:
            print(f"[ASTRA] Conversational response to: '{transcript}'")

if __name__ == "__main__":
    main()
