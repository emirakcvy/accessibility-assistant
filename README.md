# Accessibility Assistant

An early software prototype of an assistant for blind and low-vision people. Its first goal is to check whether a classroom sign shows the room the user is looking for.

The long-term idea is a small camera that clips onto glasses or clothes. I am building this as a Computer Engineering student at the International University of Sarajevo (IUS).

## What works now

- Finds room codes like `B2.17` in the text of a sign
- Gives one of three answers: "Unable to read reliably. Request another image.", "Different room code detected." and "The code matches."
- It asks for another image instead of guessing when it is unsure, because blind people's safety must be very first concern.

It runs on a Mac: it takes a photo with the camera, reads the sign with Apple's built-in OCR, checks it against 46 real campus rooms and speaks the answer.

## How it works

1. **Listen:** the user says a room, and Whisper turns the speech into text
2. **Confirm:** the assistant repeats the room and waits for a "yes"
3. **See:** the camera takes a photo, and Apple's OCR reads the sign
4. **Decide:** the text is checked against 46 real campus rooms
5. **Speak:** it says yes, no, or asks for another photo when it isn't sure

Speech, images and decisions are all processed on the Mac. The speech model is downloaded once, on first use.

## Results so far

| Test | Correct | Asked for another image | Wrong |
|---|---|---|---|
| One sign at 10 blur levels | 6 | 4 | 0 |
| First 6 live camera tests | 3 | 3 | 0 |

These are small early tests with test signs, not real door signs.

## How to run the tests

```bash
git clone https://github.com/emirakcvy/accessibility-assistant.git
cd accessibility-assistant
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest
```

## Roadmap

- [X] Read signs from images
- [X] Speak the answer aloud
- [x] Voice commands
- [ ] Tests with real door signs
- [ ] Demo video

## Safety

This is a student prototype. It does not replace a white cane or guide dog, and it must not be used to decide whether a path or road is safe.
