# Accessibility Assistant

An early software prototype that helps blind and low-vision people check whether a classroom sign shows the room they are looking for. I am building it as a Computer Engineering student at the International University of Sarajevo (IUS).

## How it works

1. **Listen:** the user says a room, and Whisper turns the speech into text
2. **Confirm:** the assistant repeats the room and waits for a "yes"
3. **See:** the camera takes a photo, and Apple's OCR reads the sign
4. **Decide:** hand-written rules compare the text with 46 real campus rooms
5. **Speak:** it answers aloud, or asks for another photo when it is not sure

It asks again instead of guessing, because a confident wrong answer could send a blind person to the wrong room.

## Results on real door signs

| Photos | Correct | Asked again | Wrong |
|---|---|---|---|
| Straight | 8 | 0 | 0 |
| From the side | 8 | 0 | 0 |
| Far away | 8 | 0 | 0 |
| No listed room | 6 | 0 | 0 |

These 30 photos were kept separate and tested once, after the sign-reading rules were finished.

What to keep in mind:

- It is a small test: 8 classrooms, one campus, one day and one iPhone camera
- The sign styles were known before the final rules were written
- Most signs do not show the building. In 19 of the 24 classroom photos, only the room number could be checked, and the assistant says so
- The live program uses the Mac's camera, which has only been tested informally

## Voice test

I asked for a room in 5 different ways, once with music playing. It understood 4 on the first try and 1 on the second, and never chose a wrong room. It also refused a room without a building, and asked again when I answered "no". This was tested with one speaker only.

## First user test

Two sighted people used the prototype sitting down with their eyes closed. They found the voice easy to follow, and understood that they still had to check the building. They also found a problem: a quiet "yes" restarted the whole process. Now only the yes/no question is repeated, and the user can choose to keep trying after three unclear photos.

This does not replace testing with blind and low-vision people.

## How to run it

You need a Mac with Apple Silicon, a camera and a microphone. The first run downloads a 1.6 GB speech model.

```bash
git clone https://github.com/emirakcvy/accessibility-assistant.git
cd accessibility-assistant
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
```

Run the tests with `python -m pytest`.

## Known limitations

- It checks what the sign says, not where the user is standing
- The user must know which building they are in
- If OCR misses a digit, the result can be another real room
- It only knows 46 rooms and works in English only
- It has not been tested by blind or low-vision users

## Safety

This is a student prototype. It does not replace a white cane or guide dog, and it must not be used to decide whether a path or road is safe.
