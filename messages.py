from room_check import DIFFERENT, MATCH, NUMBER_ONLY, UNKNOWN, UNSURE

SPOKEN = {
    MATCH: "Yes, this sign shows the room you want.",
    NUMBER_ONLY: "The room number matches, but this sign does not show the building. Please make sure you are in the right building.",
    DIFFERENT: "No, this sign shows a different room.",
    UNSURE: "I can't read this sign clearly.",
    UNKNOWN: "I didn't understand the room. Please give a code like B 2 17.",
}
