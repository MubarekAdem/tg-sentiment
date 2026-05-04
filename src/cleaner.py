import pandas as pd
import re
import string
import nltk
from nltk.corpus import stopwords

# Ensure stopwords are available
try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')

stop_words = set(stopwords.words('english'))

def clean_text(text):
    if not text:
        return ""
    
    # 1. Remove URLs (More aggressive regex for HTML-extracted links)
    # Matches http, https, and common TLD patterns like .com/ .org/
    text = re.sub(r'http\S+|www\S+|https\S+', '', text, flags=re.MULTILINE)
    text = re.sub(r'\S+\.(com|org|net|gov|edu|it|io)\S*', '', text)

    # 2. Remove Emojis and non-text symbols 
    # This keeps only alphanumeric characters and basic punctuation
    text = text.encode('ascii', 'ignore').decode('ascii') 

    # 3. Remove Punctuation and Special Chars
    text = re.sub(r'[^\w\s]', '', text)

    # 4. Lowercase and remove stopwords
    tokens = text.lower().split()
    tokens = [w for w in tokens if w not in stop_words and len(w) > 2]
    
    return " ".join(tokens)

def process_dataframe(df):
    if df.empty:
        print("Warning: Parsed DataFrame is empty!")
        return df

    # Convert to datetime objects - handling potential None values from HTML
    df['datetime'] = pd.to_datetime(df['datetime'], errors='coerce', dayfirst=True)
    df = df.dropna(subset=['datetime'])
    
    # Remove rows with no text
    df = df[df['text'].fillna("") != ""].reset_index(drop=True)
    
    # Clean text for NLP
    df['clean_text'] = df['text'].apply(clean_text)
    
    # Re-filter after cleaning (in case a message was only emojis/links)
    df = df[df['clean_text'] != ""].reset_index(drop=True)
    
    # Feature Engineering
    df['hour'] = df['datetime'].dt.hour
    df['day_of_week'] = df['datetime'].dt.day_name()
    
    return df