from sentiment import get_sentiment_emoji

# Test cases
test_texts = [
    "I love this amazing day!",
    "This is wonderful and fantastic!",
    "It's okay",
    "I'm feeling sad and depressed",
    "I hate this so much!",
    "The weather is nice",
    "This is terrible",
]

print("=" * 50)
print("    SENTIMENT ANALYSIS - TEST RESULTS")
print("=" * 50)
print()

for text in test_texts:
    emoji = get_sentiment_emoji(text)
    print(f"Text: {text}")
    print(f"Emoji: {emoji}")
    print()
