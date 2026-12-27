import subprocess

def speak(text, rate=200):
    command = ["say", "-v", "Samantha", "-r", str(rate), text]
    subprocess.run(command)

