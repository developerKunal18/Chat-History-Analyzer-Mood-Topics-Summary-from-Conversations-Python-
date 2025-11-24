import re
from collections import Counter

STOPWORDS = {"the", "is", "am", "are", "and", "to", "a", "of", "in", "that", "for", "on", "you", "me", "it"}

EMOTION_WORDS = {
    "happy": ["happy", "great", "love", "fun", "awesome", "good", "enjoy"],
    "sad": ["sad", "bad", "upset", "hurt", "cry", "depressed"],
    "angry": ["angry", "mad", "irritated", "annoyed", "furious"],
    "excited": ["excited", "wow", "omg", "amazing", "fantastic"],
    "bored": ["bored", "tired", "meh", "nothing", "lazy"],
}

def load_chat(filename):
    with open(filename, "r", encoding="utf-8") as f:
        return f.read().lower()

def get_common_words(text):
    words = re.findall(r"[a-z']+", text)
    cleaned = [w for w in words if w not in STOPWORDS]
    return Counter(cleaned).most_common(10)

def get_emotions(text):
    scores = {e: 0 for e in EMOTION_WORDS}
    for emotion, keywords in EMOTION_WORDS.items():
        for word in keywords:
            scores[emotion] += text.count(word)
    return scores

def participation_stats(text):
    users = re.findall(r"(\b[A-Z][a-zA-Z0-9_ ]+):", text)  # e.g., WhatsApp format: "John: message"
    return Counter(users).most_common()

def generate_summary(text):
    words = get_common_words(text)
    summary = "This conversation mostly revolves around: " + ", ".join([w[0] for w in words[:5]])
    return summary

def main():
    file = input("Enter chat text file: ")
    chat = load_chat(file)

    print("\n📝 Chat Analyzer Report\n------------------------")
    print("\n🔤 Most common words:")
    print(get_common_words(chat))

    print("\n😀 Emotion distribution:")
    print(get_emotions(chat))

    print("\n👥 Participation:")
    stats = participation_stats(chat)
    for user, count in stats:
        print(f"{user}: {count} messages")

    print("\n🧠 Summary:")
    print(generate_summary(chat))

if __name__ == "__main__":
    main()
