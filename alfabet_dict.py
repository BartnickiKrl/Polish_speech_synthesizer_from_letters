from scipy.io import wavfile
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

import sys
import io

# Wymuszenie UTF-8 dla standardowego wejścia i wyjścia
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
sys.stdin = io.TextIOWrapper(sys.stdin.buffer, encoding='utf-8')


def fade(signal1: np.array, signal2: np.array, fade_time: int = 500):

    if len(signal1) < fade_time or len(signal2) < fade_time:
        return np.concatenate([signal1, signal2])

    #pomnożenie sygnału 1.0-bez zmian, 0.5-o połowe ciszej, 0.0-cisza
    fade_out = np.linspace(1.0, 0.0, fade_time).reshape(fade_time, 1)
    fade_in = np.linspace(0.0, 1.0, fade_time).reshape(fade_time, 1)

    start = signal1[:-fade_time]
    end = signal2[fade_time:]

    overlap1 = signal1[-fade_time:] * fade_out 
    overlap2 = signal2[:fade_time] * fade_in
    combined = overlap1 + overlap2

    return np.concatenate([start, combined, end])



#WAV FILES
Alfabet = {}

letter = "A"
rate = 0
while letter <= "Z":
    rate, data = wavfile.read(f"sound/16bit/{letter}16.wav")
    Alfabet[letter] = data
    letter = chr(ord(letter)+1)

polish = [file for file in Path(__file__).parent.glob("sound/polish_specials/*.wav")]
for file in polish:
    rate, data = wavfile.read(file)
    Alfabet[file.stem] = data
Alfabet[" "] = np.full_like(Alfabet["A"], 0)



#INPUT
in_text = input("Wpisz tekst które mam powiedzieć: ").upper()
in_text = list(in_text)



#OUTPUT CREATION
output = []
i = 0
while i < len(in_text):
    prev = in_text[i]
    key = None

    if i+1 < len(in_text):
        next = in_text[i+1]

        if( ( prev == "C" or prev == "S" ) and ( next == "I" or next == "Z" ) ) or (prev == "D" and ( next == "Z" or next == "Ź" or next == "Ż")):
           key = f"{prev}{next}"
           i+=2
        elif prev == "C" and next == "H": 
            key = "H"
            i+=2
        elif prev == "N" and next == "I":
            key = "Ń"
            i+=2
        elif prev == "R" and next == "Z":
            key = "Ż"
            i+=2
        elif i+2 < len(in_text) and prev ==  "D" and next == "Z" and in_text[i+2] == "I": 
            key = "DZI"
            i+=3
    if key == None:
        if prev == "Ó": 
            key = "U"
            i+=1
        else:
            key = prev
            i+=1

    if key not in Alfabet.keys(): #skip \n , . ()
        i+=1
        continue
    output.append(Alfabet[key])

#final_signal = np.concatenate(output, axis=0)
# twarde przejścia

final_signal = output[0]
for next_signal in output[1:]:
    final_signal = fade(final_signal, next_signal, fade_time=200)

# Ważne: rzutujemy z powrotem na int16, żeby wavfile nie zgłupiał
final_signal = final_signal.astype(np.int16)

wavfile.write("answer.wav", rate, final_signal)

