from room_check import check_room, understand_room
from rooms import ROOMS

MATCH = "The code matches."
DIFFERENT = "Different room code detected."
UNSURE = "Unable to read reliably. Request another image."
UNKNOWN = "Please give a room code like B2.17."


def test_every_room_matches_only_itself():
    for wanted in ROOMS:
        for sign in ROOMS:
            if wanted == sign:
                assert check_room(wanted, sign) == MATCH
            else:
                assert check_room(wanted, sign) == DIFFERENT


def test_different_ways_to_write_a_room():
    for sign in ["B F2.17", "B2.17", "B217", "b.f2.17", "Room B2.17, Lab"]:
        assert check_room("B2.17", sign) == MATCH


def test_misread_signs():
    for sign in ["R217", "82.17", "B2.71", "B2.?7", ""]:
        assert check_room("B2.17", sign) == UNSURE


def test_several_or_unclear_rooms():
    for sign in ["B2.15, B2.16, B2.17", "B215 B217", "B2.1? B2.17", "B2.17 B2.1?"]:
        assert check_room("B2.17", sign) == UNSURE


def test_unknown_target():
    assert check_room("B299", "B2.17") == UNKNOWN

def test_other_text_is_ignored():
    for sign in ["19:41 B2.17", "Lab 3 B2.17", "B F2.17 Table 12", "B2.17 08:00-16:00"]:
        assert check_room("B2.17", sign) == MATCH

def test_understands_speech():
    for speech in ["B217", "B2.17", "B 2 17", "Room B 2.17", "Room B217?"]:
        assert understand_room(speech) == "B F2.17"
    assert understand_room("Room B216") == "B F2.16"
    assert understand_room("A110") == "A F1.10"


def test_does_not_guess_from_speech():
    for speech in ["Hello?", "Room B27? No. I don't know.", "B216 or B217", ""]:
        assert understand_room(speech) is None

