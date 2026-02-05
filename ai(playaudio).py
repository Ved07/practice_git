import speech_recognition as sr
from googletrans import Translator
from gtts import gTTS
import asyncio
import os
import playsound  # For playing the audio file

# Initialize recognizer and translator
recognizer = sr.Recognizer()
translator = Translator()

async def main():
    with sr.Microphone() as source:
        print("🎙️ Speak something...")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        audio = recognizer.listen(source)

        print("🔍 Recognizing...")
        try:
            # Convert speech to text (English)
            text = recognizer.recognize_google(audio)
            print(f"🗣️ You said: {text}")

            # Translate to Hindi (change 'hi' for other languages)
            translated = await translator.translate(text, dest='hi')
            print(f"🌐 Translation (Hindi): {translated.text}")

            # Convert translated text to speech
            tts = gTTS(text=translated.text, lang='hi')
            output_file = "translated_audio.mp3"
            tts.save(output_file)

            print("🔊 Playing translated speech...")
            playsound.playsound(output_file)

            # Optionally remove file after playback
            os.remove(output_file)

        except sr.UnknownValueError:
            print("❌ Could not understand audio.")
        except sr.RequestError as e:
            print(f"⚠️ Could not request results; {e}")

# Run async main
asyncio.run(main())