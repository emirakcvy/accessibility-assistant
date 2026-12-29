YES_WORDS = ["yes", "yeah", "yep"]
NO_WORDS = ["no", "nope"]


def understand_yes_no(reply):
    said_yes = False
    said_no = False
    for word in reply.lower().split():
        word = word.strip(".,!?")
        if word in YES_WORDS:
            said_yes = True
        if word in NO_WORDS:
            said_no = True

    if said_yes and not said_no:
        return "yes"
    if said_no and not said_yes:
        return "no"
    return "unclear"
