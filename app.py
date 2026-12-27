import streamlit as st
from deep_translator import MyMemoryTranslator
from gtts import gTTS
import io

# పేజీ టైటిల్ మరియు సెట్టింగ్స్
st.set_page_config(page_title="Language Translator", page_icon="🌐")
st.title("🌐 Language Translation Tool")
st.write("ఒక భాష నుండి మరో భాషలోకి సులభంగా అనువదించండి.")

# భాషల లిస్ట్ (MyMemory కి తగినట్లుగా కోడ్స్)
languages = {
    "English": "en-GB",
    "Telugu": "te-IN",
    "Hindi": "hi-IN",
    "Tamil": "ta-IN",
    "Kannada": "kn-IN",
    "Malayalam": "ml-IN",
    "Spanish": "es-ES",
    "French": "fr-FR",
    "German": "de-DE"
}

# ఇన్‌పుట్ టెక్స్ట్ బాక్స్
text_input = st.text_area("అనువదించాల్సిన టెక్స్ట్ ఇక్కడ టైప్ చేయండి:", height=150)

# సోర్స్ మరియు టార్గెట్ భాషల ఎంపిక
col1, col2 = st.columns(2)
with col1:
    src_lang = st.selectbox("Source Language (నుండి)", list(languages.keys()), index=0)
with col2:
    tgt_lang = st.selectbox("Target Language (లోకి)", list(languages.keys()), index=1)

# అనువాదం బటన్
if st.button("Translate"):
    if text_input.strip() == "":
        st.warning("దయచేసి ఏదైనా టెక్స్ట్ ఎంటర్ చేయండి!")
    else:
        try:
            # MyMemory ట్రాన్స్‌లేటర్ ద్వారా అనువాదం (నో ఎర్రర్!)
            translator = MyMemoryTranslator(source=languages[src_lang], target=languages[tgt_lang])
            translated_text = translator.translate(text_input)
            
            st.success("అనువాదం (Translated Text):")
            st.code(translated_text, language=None)
            
            # టెక్స్ట్-టు-స్పీచ్ (ఆడియో కోసం కేవలం మొదటి 2 అక్షరాలు తీసుకోవాలి: ఉదా te, en)
            audio_lang = languages[tgt_lang].split("-")[0]
            tts = gTTS(text=translated_text, lang=audio_lang)
            audio_bytes = io.BytesIO()
            tts.write_to_fp(audio_bytes)
            audio_bytes.seek(0)
            st.audio(audio_bytes, format="audio/mp3")
            
        except Exception as e:
            st.error(f"ఏదో సమస్య వచ్చింది: {e}")
