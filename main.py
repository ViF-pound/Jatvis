import json
import pyaudio

from vosk import Model, KaldiRecognizer

from functions import *

# vosk-model-small-ru-0.22
model = Model("vosk-model-ru-0.42")
rec = KaldiRecognizer(model, 16000)

p = pyaudio.PyAudio()
stream = p.open(format=pyaudio.paInt16, channels=1, rate=16000, input=True, frames_per_buffer=8000)
stream.start_stream()

hear = False

while True:

    data = stream.read(4000, exception_on_overflow=False)
    if rec.AcceptWaveform(data):

        result = json.loads(rec.Result())
        text = result['text']
        print(text)
        
        if hear:

            if "браузер" in text:
                open_brawser()

            elif "ютуб" in text:
                open_youtube()

            elif "гитхаб" in text:
                open_github()

            elif "найди" in text or "ищи" in text or "поиск" in text: 
                index = text.find("найди")
                request = text[index:]
                google_it(request)

            elif "калькулятор" in text:
                calculate()

            elif "стоп" in text or "выход" in text or "пока" in text:
                print("Завершение работы.")
                break

            else:
                print("Незнакомая команда!")
        
        elif "джарвис" in text:
            hear = True
            print("Слушаю...")

        else:
            print("Скажите 'Джарвис' для начала работы")