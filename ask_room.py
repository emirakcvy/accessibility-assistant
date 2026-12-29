from listen import record, transcribe
from room_check import understand_room
from speak import speak
from yes_no import understand_yes_no


def spoken_room(room):
    room = room.replace("F", "").replace(".", " ")
    return ", ".join(room.split())


def ask_yes_no(question, rate=210):
    speak(question + " Say yes or no.", rate)
    for attempt in range(3):
        reply = transcribe(record(3))
        print("Heard:", reply)
        answer = understand_yes_no(reply)
        if answer != "unclear":
            return answer
        if attempt < 2:
            speak("Sorry, I did not hear you. " + question + " Say yes or no.", rate)
    return "unclear"


def ask_for_room():
    for attempt in range(3):
        speak("Which room are you looking for?")
        speech = transcribe(record())
        print("Heard:", speech)
        room = understand_room(speech)

        if room is None:
            speak("Sorry, I did not understand. Please say the building and the room, like B two seventeen.")
            continue

        answer = ask_yes_no(f"Did you say {spoken_room(room)}?", rate=160)
        if answer == "yes":
            return room

    return None

