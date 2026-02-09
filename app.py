import pandas as pd
from textblob import TextBlob
import streamlit as st
import matplotlib.pyplot as plt

# -----------------------------
# 1. Load data
# -----------------------------
@st.cache_data
def load_data():
    df = pd.read_csv("airline_reviews.csv")
    return df

df = load_data()

# -----------------------------
# 2. Sentiment analysis
# -----------------------------
def sentiment_analysis(text):
    analysis = TextBlob(str(text))
    if analysis.sentiment.polarity > 0:
        return "Positive"
    elif analysis.sentiment.polarity < 0:
        return "Negative"
    else:
        return "Neutral"

if "Sentiment" not in df.columns:
    df["Sentiment"] = df["Review"].apply(sentiment_analysis)

# -----------------------------
# 3. Streamlit interface
# -----------------------------
st.title("✈️ Customer Voice Dashboard")

# Filter by airline
airline = st.selectbox("Select Airline:", df["Airline"].unique())
filtered_df = df[df["Airline"] == airline]

st.subheader("Filtered Data")
st.dataframe(filtered_df)

# Sentiment distribution chart
st.subheader("Sentiment Distribution (Positive/Negative/Neutral)")
sentiment_counts = filtered_df["Sentiment"].value_counts()
fig, ax = plt.subplots()
ax.pie(sentiment_counts, labels=sentiment_counts.index, autopct='%1.1f%%')
st.pyplot(fig)

# Ranking by Service
if "Service" in df.columns:
    st.subheader("Airlines Ranked by Service")
    service_scores = df.groupby("Airline")["Service"].mean().sort_values(ascending=False)
    st.bar_chart(service_scores)

# Ranking by Comfort
if "Comfort" in df.columns:
    st.subheader("Airlines Ranked by Comfort")
    comfort_scores = df.groupby("Airline")["Comfort"].mean().sort_values(ascending=False)
    st.bar_chart(comfort_scores)
