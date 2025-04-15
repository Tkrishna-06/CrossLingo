import streamlit as st
from transformers import MarianTokenizer, MarianMTModel
import torch

@st.cache_resource
def _load_default_model():
    model_name = "Helsinki-NLP/opus-mt-en-fr"
    tokenizer = MarianTokenizer.from_pretrained(model_name)
    model = MarianMTModel.from_pretrained(model_name)
    return tokenizer, model

@st.cache_resource
def load_model(src_lang, tgt_lang):
    try:
        model_name = f"Helsinki-NLP/opus-mt-{src_lang}-{tgt_lang}"
        tokenizer = MarianTokenizer.from_pretrained(model_name)
        model = MarianMTModel.from_pretrained(model_name)
        return tokenizer, model
    except Exception as e:
        st.warning(f"No direct model for {src_lang} to {tgt_lang}. Using cached en-fr. Error: {str(e)}")
        return _load_default_model()

@st.cache_data
def translate_cached(text, source_lang, target_lang):
    src_code = {"English": "en", "French": "fr", "Spanish": "es", "German": "de",
                "Hindi": "hi", "Chinese": "zh", "Arabic": "ar", "Russian": "ru", "Japanese": "ja"}.get(source_lang, "en")
    tgt_code = {"English": "en", "French": "fr", "Spanish": "es", "German": "de",
                "Hindi": "hi", "Chinese": "zh", "Arabic": "ar", "Russian": "ru", "Japanese": "ja"}.get(target_lang, "fr")
    tokenizer, model = load_model(src_code, tgt_code)
    inputs = tokenizer(text, return_tensors="pt", padding=True, truncation=True, max_length=500)
    with torch.no_grad():
        translated = model.generate(**inputs, max_length=500)
    return tokenizer.decode(translated[0], skip_special_tokens=True)

def translate(text, source_lang, target_lang):
    if not text:
        return "No text provided."
    return translate_cached(text, source_lang, target_lang)

LANGUAGES = {"English": "en", "French": "fr", "Spanish": "es", "German": "de",
             "Hindi": "hi", "Chinese": "zh", "Arabic": "ar", "Russian": "ru", "Japanese": "ja"}