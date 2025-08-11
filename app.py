import streamlit as st
from transformers import pipeline

# Load grammar correction pipeline
@st.cache_resource
def load_model():
    return pipeline("text2text-generation", model="pszemraj/grammar-synthesis-small")

corrector = load_model()

# Streamlit App
st.set_page_config(page_title="English Sentence Corrector", page_icon="✏️")
st.title("✏️ English Sentence Corrector")
st.write("Enter an English sentence and get a corrected version.")

# User input
sentence = st.text_area("Your sentence:", placeholder="Type here...")

if st.button("Correct Sentence"):
    if sentence.strip():
        with st.spinner("Correcting..."):
            result = corrector(f"grammar: {sentence}", max_length=64)
            corrected_sentence = result[0]['generated_text']
        st.success("✅ Corrected Sentence:")
        st.write(corrected_sentence)
    else:
        st.warning("Please enter a sentence first.")

st.markdown("---")
st.markdown("Built with [Streamlit](https://streamlit.io) and 🤗 Hugging Face Transformers.")
