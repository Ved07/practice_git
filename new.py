import asyncio
from googletrans import Translator

import speech_recognition as sr

async def translate_text():
    async with Translator() as translator:

        result = await translator.translate('hello', dest='fr')        
        print(result)  
    




asyncio.run(translate_text())