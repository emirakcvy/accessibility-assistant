import subprocess

def speak(text, rate=180):
    command = ["say", "-v", "Samantha", "-r", str(rate), text]
    subprocess.run(command)

