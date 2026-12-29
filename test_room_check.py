from room_check import (
    DIFFERENT, MATCH, NUMBER_ONLY, UNKNOWN, UNSURE, check_room, understand_room
)
from rooms import ROOMS


def test_every_room_matches_only_itself():
    for wanted in ROOMS:
        for sign in ROOMS:
            if wanted == sign:
                assert check_room(wanted, sign) == MATCH
            else:
                assert check_room(wanted, sign) == DIFFERENT


def test_real_signs_without_a_building():
    assert check_room("B F1.22", "F1-22 CLASSROOM") == NUMBER_ONLY
    assert check_room("A F2.13", "F2.13 CLASSROOM") == NUMBER_ONLY
    assert check_room("A G.27", "G-27 Studio 4") == NUMBER_ONLY
    assert check_room("A F1.3", "F1.3 COMPUTER LAB.1") == NUMBER_ONLY
    assert check_room("B F2.17", "F2-16 CLASSROOM") == DIFFERENT


def test_paper_and_sign_together():
    assert check_room("B F1.9", "B F1.9 F1-9 CLASSROOM") == MATCH
    assert check_room("A F1.18", "COMPUTER LAB. A F1-18 A F1.18") == MATCH
    assert check_room("B F1.10", "A F1.10 F1.10 CLASSROOM") == DIFFERENT


def test_unclear_signs():
    for sign in ["", "R2.17", "82.17", "F2-1? CLASSROOM", "F2-16 F2-17",
                 "B F2.17 B2.1?", "F2-9 OFFICE", "B.9", "A F2.17"]:
        assert check_room("B F2.17", sign) == UNSURE


def test_other_text_is_ignored():
    for sign in ["19:41 B2.17", "Lab 3 B2.17", "B F2.17 Table 12"]:
        assert check_room("B2.17", sign) == MATCH


def test_unknown_target():
    assert check_room("B299", "B2.17") == UNKNOWN


def test_understands_speech():
    for speech in ["B217", "B2.17", "B 2 17", "Room B 2.17", "Room B217?"]:
        assert understand_room(speech) == "B F2.17"
    assert understand_room("A110") == "A F1.10"


def test_does_not_guess_from_speech():
    for speech in ["Hello?", "Room B27? No. I don't know.", "B216 or B217", "F2.17", ""]:
        assert understand_room(speech) is None
        