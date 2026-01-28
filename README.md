# Sentiment Analysis - Emoji Converter

A simple Python project that analyzes text sentiment and returns an appropriate emoji.

## Setup & Installation

1. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Download TextBlob corpora (run once):**
   ```bash
   python -m textblob.download_corpora
   ```

## Usage

Run the sentiment analyzer:

```bash
python sentiment.py
```

Then enter any text to get an emoji representing its sentiment:

**Example:**
```
You: I love this amazing day!
Sentiment: 😄

You: I'm feeling sad
Sentiment: 😢

You: It's okay
Sentiment: 😐
```

## Sentiment Emoji Mapping

- **😄** = Very Positive (polarity > 0.5)
- **🙂** = Positive (polarity > 0.2)
- **😐** = Neutral (polarity between -0.2 and 0.2)
- **😟** = Negative (polarity > -0.5)
- **😢** = Very Negative (polarity ≤ -0.5)

## Features

- Interactive text input
- Real-time sentiment analysis
- Emoji output based on sentiment polarity
- Easy to use interface
- Type 'quit' to exit

## How It Works

The analyzer uses TextBlob's built-in sentiment analysis which returns a polarity score between -1 (most negative) and 1 (most positive). Based on this score, an appropriate emoji is returned.
