# import speech_recognition as sr
# from googletrans import Translator
# from gtts import gTTS
# import asyncio
# import os
# import platform

# # Initialize recognizer and translator
# recognizer = sr.Recognizer()
# translator = Translator()

# def play_audio(file_path):
#     system_name = platform.system()

#     # Play using native commands based on OS
#     if system_name == "Windows":
#         os.system(f'start {file_path}')
#     elif system_name == "Darwin":  # macOS
#         os.system(f'afplay {file_path}')
#     else:  # Linux
#         os.system(f'xdg-open {file_path}')

# async def main():
#     with sr.Microphone() as source:
#         print("🎙️ Speak something...")
#         recognizer.adjust_for_ambient_noise(source, duration=0.5)
#         audio = recognizer.listen(source)

#         print("🔍 Recognizing...")
#         try:
#             # Speech to text (English)
#             text = recognizer.recognize_google(audio)
#             print(f"🗣️ You said: {text}")

#             # Translate text (to Hindi here)
#             translated = await translator.translate(text, dest='hi')
#             print(f"🌐 Translation (Hindi): {translated.text}")

#             # Convert to speech
#             tts = gTTS(text=translated.text, lang='hi')
#             output_file = "translated_audio.mp3"
#             tts.save(output_file)

#             print("🔊 Playing translated speech...")
#             play_audio(output_file)

#         except sr.UnknownValueError:
#             print("❌ Could not understand audio.")
#         except sr.RequestError as e:
#             print(f"⚠️ Could not request results; {e}")

# # Run async function
# asyncio.run(main())