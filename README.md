# Accessibility Assistant

An early software prototype of an assistant for blind and low-vision people. Its first goal is to check whether a classroom sign shows the room the user is looking for.

The long-term idea is a small camera that clips onto glasses or clothes. I am building this as a Computer Engineering student at the International University of Sarajevo (IUS).

## What works now

- Finds room codes like `B2.17` in the text of a sign
- Gives one of three answers: "Unable to read reliably. Request another image.", "Different room code detected." and "The code matches."
- It asks for another image instead of guessing when it is unsure, because blind people's safety must be very first concern.

It currently works with typed text only. Reading real images is the next step.

## How to run the tests

```bash
git clone https://github.com/emirakcvy/accessibility-assistant.git
cd accessibility-assistant
python3 -m venv .venv
source .venv/bin/activate
python -m pip install pytest
python -m pytest
```

## Roadmap

- [ ] Read signs from images
- [ ] Speak the answer aloud
- [ ] Voice commands

## Safety

This is a student prototype. It does not replace a white cane or guide dog, and it must not be used to decide whether a path or road is safe.