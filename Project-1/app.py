import streamlit as st
from transformers import pipeline


@st.cache_resource   # caches so it doesn't reload!
def load_model():
    return pipeline("sentiment-analysis")

classifier = load_model()

st.title("🎭 Sentiment Analyser")
st.write("Paste any text and I'll tell you the sentiment!")

text = st.text_area("Enter text here:", height=150)

if st.button("Analyse Sentiment"):
    if text:
        result = classifier(text)[0]
        label = result['label']
        score = result['score']

        if label == "POSITIVE":
            st.success(f"😊 POSITIVE ({score:.1%} confident)")
        else:
            st.error(f"😢 NEGATIVE ({score:.1%} confident)")
    else:
        st.warning("Please enter some text first!")