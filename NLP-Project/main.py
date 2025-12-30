import streamlit as st
from gtts import gTTS
import tempfile
from googletrans import Translator
import streamlit.components.v1 as components
st.set_page_config(page_title="Multilingual Speech App", page_icon="🎤", layout="centered")
st.markdown(
    "<h1 style='text-align:center; color:#4CAF50;'>Multilingual Speech App</h1>"
    "<p style='text-align:center; color:gray;'>Translate text to speech or record audio to get translated text!</p>",
    unsafe_allow_html=True
)
languages = {
    "English": "en-US", "French": "fr-FR", "Spanish": "es-ES", "German": "de-DE",
    "Hindi": "hi-IN", "Tamil": "ta-IN", "Italian": "it-IT", "Chinese": "zh-CN",
    "Japanese": "ja-JP", "Arabic": "ar-SA", "Russian": "ru-RU", "Portuguese": "pt-PT"
}
translator = Translator()
mode = st.sidebar.radio("Select Mode", ["Text-to-Speech", "Speech-to-Text"])
if mode == "Text-to-Speech":
    selected_lang = st.sidebar.selectbox("Choose Language", list(languages.keys()))
    voice_speed = st.sidebar.radio("Voice Speed", ["Slow", "Normal", "Fast"])
    user_text = st.text_area("Enter text here:")
    if st.button("Convert to Speech"):
        if user_text.strip() == "":
            st.warning("Please enter some text!")
        else:
            translated_text = translator.translate(user_text, dest=languages[selected_lang].split("-")[0]).text
            tts = gTTS(
                text=translated_text,
                lang=languages[selected_lang].split("-")[0],
                slow=True if voice_speed == "Slow" else False
            )
            with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as tmp_file:
                tts.save(tmp_file.name)
                audio_file = tmp_file.name
            st.audio(audio_file, format="audio/mp3")
            st.success(f"Speech generated successfully! ({translated_text})")
elif mode == "Speech-to-Text":
    target_lang = st.sidebar.selectbox("Select language for translation", list(languages.keys()))
    st.subheader("Speech-to-Text with Translation")
    st.info("Speak in English, and it will be translated to your selected language.")
    translated_placeholder = st.empty()
    components.html(f"""
    <div style="
        max-width:720px; 
        margin:auto; 
        padding:20px; 
        border:1px solid #444;
        border-radius:10px; 
        background:#1E1E2F;
        color:#F0F0F0;
    ">
        <!-- Buttons on same line -->
        <div style="display:flex; justify-content:center; gap:15px; margin-bottom:15px;">
            <button id="startBtn" style="
                flex:1;
                padding:12px 0;
                font-size:16px;
                background:#2C7BE5;
                color:#F0F0F0;
                border:none;
                border-radius:5px;
                cursor:pointer;
            ">Start Recording</button>

            <button id="stopBtn" disabled style="
                flex:1;
                padding:12px 0;
                font-size:16px;
                background:#E63757;
                color:#F0F0F0;
                border:none;
                border-radius:5px;
                cursor:pointer;
            ">Stop Recording</button>
        </div>

        <!-- Recording status -->
        <p id="recordStatus" style="text-align:center; font-weight:bold; margin-bottom:10px;">Not recording</p>

        <!-- Transcribed text -->
        <textarea id="result" rows="4" style="
            width:100%;
            font-size:16px;
            padding:10px;
            border-radius:5px;
            border:1px solid #444;
            background:#2E2E3E;
            color:#F0F0F0;
        " placeholder="Transcribed text will appear here..."></textarea>
    </div>

    <script>
    let recognition;
    const startBtn = document.getElementById("startBtn");
    const stopBtn = document.getElementById("stopBtn");
    const status = document.getElementById("recordStatus");
    const resultDiv = document.getElementById("result");

    startBtn.onclick = () => {{
        recognition = new (window.SpeechRecognition || window.webkitSpeechRecognition)();
        recognition.lang = 'en-US';  // Always recognize English
        recognition.interimResults = false;
        recognition.continuous = false;

        recognition.onstart = () => {{
            status.innerText = "Recording...";
            startBtn.disabled = true;
            stopBtn.disabled = false;
        }};

        recognition.onresult = (event) => {{
            const transcript = event.results[0][0].transcript;
            resultDiv.value = transcript;
            const evt = new Event("input", {{ bubbles: true }});
            resultDiv.dispatchEvent(evt);
        }};

        recognition.onerror = (event) => {{
            status.innerText = "Error: " + event.error;
        }};

        recognition.onend = () => {{
            status.innerText = "Recording stopped";
            startBtn.disabled = false;
            stopBtn.disabled = true;
        }};

        recognition.start();
    }};

    stopBtn.onclick = () => {{
        if (recognition) recognition.stop();
    }};
    </script>
    """, height=380)
