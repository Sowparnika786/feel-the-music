import random

print("🎵 Welcome to Feel-The-Music 🎵")
print("--------------------------------")

# Ask for user's mood
mood = input("Enter your mood (happy/sad/calm/energetic/romantic/chill/party): ").lower()

# K-pop song database
music = {
    "happy": [
        "Very Nice - SEVENTEEN",
        "Dynamite - BTS",
        "Feel Special - TWICE",
        "I AM - Stray Kids",
        "Nonstop - OH MY GIRL"
    ],
    "sad": [
        "Spring Day - BTS",
        "Blue & Grey - BTS",
        "Circle - Seventeen",
        "Love Poem - IU",
        "When We Were Us - DAY6"
    ],
    "calm": [
        "Through the Night - IU",
        "Still With You - Jungkook",
        "Blue Hour - TXT",
        "Palette - IU ft. G-Dragon",
        "Our Summer - WINNER"
    ],
    "energetic": [
        "God’s Menu - Stray Kids",
        "HOT - SEVENTEEN",
        "How You Like That - BLACKPINK",
        "Miroh - Stray Kids",
        "Power - EXO"
    ],
    "romantic": [
        "Euphoria - Jungkook",
        "Love Scenario - iKON",
        "Love Song - Big Bang",
        "Sweet Night - V",
        "What is Love? - TWICE"
    ],
    "chill": [
        "Spring Breeze - Seventeen",
        "We Young - NCT Dream",
        "Daydream - J-Hope",
        "Breathe - Lee Hi",
        "Serendipity - Jungkook"
    ],
    "party": [
        "Kill This Love - BLACKPINK",
        "Boogie Up - WJSN",
        "Bboom Bboom - MOMOLAND",
        "Cherry Bomb - NCT 127",
        "Fancy - TWICE"
    ]
}

# Emoji mapping
emoji = {
    "happy": "😄",
    "sad": "😢",
    "calm": "🧘‍♀️",
    "energetic": "⚡",
    "romantic": "💖",
    "chill": "☁️",
    "party": "🎉"
}

# Recommend songs
if mood in music:
    print(f"\n{emoji[mood]} Recommended K-pop songs for your mood ({mood}):\n")
    for song in random.sample(music[mood], len(music[mood])):
        print("•", song)
else:
    print("\nMood not recognized 😅. Try happy/sad/calm/energetic/romantic/chill/party")
