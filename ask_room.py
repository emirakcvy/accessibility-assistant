from listen import record, transcribe
from room_check import understand_room
from speak import speak


def spoken_room(room):
    room = room.replace("F", "").replace(".", " ")
    return ", ".join(room.split())


def ask_for_room():
    for attempt in range(3):
        speak("Which room are you looking for?")
        speech = transcribe(record())
        print("Heard:", speech)
        room = understand_room(speech)

        if room is None:
            speak("Sorry, I did not understand. Please say the building and the room, like B two seventeen.")
            continue

        speak(f"Did you say {spoken_room(room)}? Say yes or no.", rate=140)
        reply = transcribe(record(3))
        print("Heard:", reply)
        if "yes" in reply.lower():
            return room

    return None

