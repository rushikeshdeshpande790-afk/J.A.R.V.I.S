import speech_recognition as sr
import subprocess

def speak(text):
    print("Jarvis:", text)

    # Escape quotes for PowerShell
    safe_text = text.replace('"', "'")

    ps_command = (
        'Add-Type -AssemblyName System.Speech; '
        '$speak = New-Object System.Speech.Synthesis.SpeechSynthesizer; '
        f'$speak.Speak("{safe_text}");'
    )

    try:
        subprocess.run(
            ["powershell", "-ExecutionPolicy", "Bypass", "-Command", ps_command],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )
    except Exception as e:
        print("TTS error:", e)

def listen():
    r = sr.Recognizer()
    r.pause_threshold = 0.8

    try:
        with sr.Microphone() as source:
            print("Listening...")
            r.adjust_for_ambient_noise(source, duration=0.5)
            audio = r.listen(source, timeout=5)

        command = r.recognize_google(audio)
        print("You:", command)
        return command.lower()

    except:
        return ""
