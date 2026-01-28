from textblob import TextBlob

def get_sentiment_emoji(text):
    """
    Analyzes the sentiment of the input text and returns an appropriate emoji.
    
    Args:
        text (str): The input text to analyze
        
    Returns:
        str: An emoji representing the sentiment
    """
    # Create a TextBlob object
    blob = TextBlob(text)
    
    # Get polarity score (-1 to 1)
    polarity = blob.sentiment.polarity
    
    # Map polarity to emoji
    if polarity > 0.5:
        return "😄"  # Very positive
    elif polarity > 0.2:
        return "🙂"  # Positive
    elif polarity > -0.2:
        return "😐"  # Neutral
    elif polarity > -0.5:
        return "😟"  # Negative
    else:
        return "😢"  # Very negative


def main():
    """Main function to run the sentiment analysis."""
    print("=" * 50)
    print("    SENTIMENT ANALYSIS - EMOJI CONVERTER")
    print("=" * 50)
    print("\nEnter text to analyze sentiment (type 'quit' to exit):\n")
    
    while True:
        user_input = input("You: ").strip()
        
        if user_input.lower() == 'quit':
            print("\nThank you for using Sentiment Analysis!")
            break
        
        if not user_input:
            print("Please enter some text.\n")
            continue
        
        emoji = get_sentiment_emoji(user_input)
        print(f"Sentiment: {emoji}\n")


if __name__ == "__main__":
    main()
