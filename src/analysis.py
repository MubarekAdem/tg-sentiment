import pandas as pd
import plotly.express as px
from nltk.sentiment.vader import SentimentIntensityAnalyzer
from collections import Counter

# Initialize VADER
sia = SentimentIntensityAnalyzer()

def compute_sentiment(df):
    """Calculates sentiment scores and labels."""
    df['sentiment_score'] = df['clean_text'].apply(lambda x: sia.polarity_scores(str(x))['compound'])
    df['sentiment_label'] = df['sentiment_score'].apply(
        lambda s: 'Positive' if s >= 0.05 else ('Negative' if s <= -0.05 else 'Neutral')
    )
    return df

def get_activity_fig(df):
    """Returns a Plotly figure for messages per day."""
    daily = df.groupby(df['datetime'].dt.date).size().reset_index(name='count')
    fig = px.line(daily, x='datetime', y='count', title="Daily Message Activity", template="plotly_dark")
    return fig

def get_top_words_fig(df, n=20):
    """Returns a bar chart of the most common words."""
    words = " ".join(df['clean_text']).split()
    counts = Counter(words).most_common(n)
    word_df = pd.DataFrame(counts, columns=['word', 'count'])
    fig = px.bar(word_df, x='count', y='word', orientation='h', title="Top Keywords", template="plotly_dark")
    return fig