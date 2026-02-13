# SMAI Sentinel - Harassment Detection Logic
# Developed by Harel (shoko3148)

def analyze_message(text):
    # רשימת מילים חשודות (דוגמה)
    flagged_words = ["free robux", "give password", "meet me", "whatsapp", "discord tag"]
    
    score = 0
    detected_flags = []

    for word in flagged_words:
        if word in text.lower():
            score += 1
            detected_flags.append(word)

    if score >= 1:
        return f"ALERT: Potential threat detected! Flags: {detected_flags}"
    return "Message secure."

# בדיקה
test_msg = "Hey, give me your password for free robux"
print(analyze_message(test_msg))
