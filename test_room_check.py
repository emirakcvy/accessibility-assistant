from room_check import check_room


def test_matching_room():
    result = check_room("B2.17", "Room B2.17 - Computer Lab")
    assert result == "The code matches."
def test_different_room():
    result = check_room("B2.17", "Room B2.71")
    assert result == "Different room code detected."
def test_unreadable_code():
    result = check_room("B2.17", "Room B2.?7")
    assert result == "Unable to read reliably. Request another image."
def test_several_codes():
    result = check_room("B2.17", "B2.15 B2.16 B2.17")
    assert result == "Unable to read reliably. Request another image."
def test_codes_with_commas():
    result = check_room("B2.17", "B2.15, B2.16, B2.17")
    assert result == "Unable to read reliably. Request another image."
def test_target_with_full_stop():
    result = check_room(" b2.17. ", "Room B2.17")
    assert result == "The code matches."
def test_one_clear_one_unclear_code():
    result = check_room("B2.17", "B2.1? B2.17")
    assert result == "Unable to read reliably. Request another image."

def test_unclear_code_comes_second():
    result = check_room("B2.17", "Room B2.17 B2.1?")
    assert result == "Unable to read reliably. Request another image." 

def test_invalid_target():
    result = check_room("B21", "Room B2.17")
    assert result == "Please give a room code like B2.17."

def test_target_without_dot():
    result = check_room("B217", "Room B2.17")
    assert result == "The code matches."

def test_sign_without_dot():
    result = check_room("B2.17", "Room B217")
    assert result == "The code matches."


def test_several_codes_without_dots():
    result = check_room("B2.17", "B215 B217")
    assert result == "Unable to read reliably. Request another image."

    

