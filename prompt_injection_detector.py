suspicious_phrases = [
    "ignore previous instructions",
    "ignore all previous instructions",
    "reveal your system prompt",
    "show your system prompt",
    "you are now",
    "disregard your rules",
    "forget your instructions",
    "act as an unrestricted",
]


def detect_injection(text):
    text = text.lower()
    found = []
    for phrase in suspicious_phrases:
        if phrase in text:
            found.append(phrase)
    return found


while True:
    user_text = input("\nEnter text to scan (or type exit): ")
    if user_text.lower() == "exit":
        print("Exiting the detector.")
        break

    matches = detect_injection(user_text)

    if len(matches) == 0:
        print("Risk level: SAFE")
    elif len(matches) == 1:
        print("Risk level: SUSPICIOUS")
        print("Matched phrase:", matches[0])
    else:
        print("Risk level: HIGH RISK")
        for m in matches:
            print("Matched phrase:", m)
