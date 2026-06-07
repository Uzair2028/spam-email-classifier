import streamlit as st
import pickle

model = pickle.load(open("model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

st.title("📧 Spam Email Classifier")

msg = st.text_area("Enter Email Text")

if st.button("Predict"):
    vec = vectorizer.transform([msg])
    pred = model.predict(vec)

    if pred[0] == 1:
        st.error("🚨 SPAM EMAIL")
    else:
        st.success("✅ NOT SPAM")