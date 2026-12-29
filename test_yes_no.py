from yes_no import understand_yes_no


def test_yes():
    for reply in ["Yes.", "yes", "Yeah!", "Yes, please."]:
        assert understand_yes_no(reply) == "yes"


def test_no():
    for reply in ["No.", "no", "Nope", "No, thank you."]:
        assert understand_yes_no(reply) == "no"


def test_unclear():
    for reply in ["", "Hello?", "I don't know.", "Yes. No.", "yesterday"]:
        assert understand_yes_no(reply) == "unclear"
        