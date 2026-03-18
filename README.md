# Polish_speech_synthesizer_from_letters

## Polski

Program wczytuje nagrania pojedynczych liter i łączy je w jedno nagranie na podstawie wpisanego tekstu. Skrypt automatycznie rozpoznaje polskie znaki oraz dwuznaki, takie jak „cz”, „sz” czy „dz”, aby mowa brzmiała poprawnie. Podczas łączenia dźwięków stosowana jest funkcja płynnego przejścia, która nakłada na siebie końce nagrań, co zapobiega powstawaniu trzasków i przerw. Dla oszczędności czasu baza dźwięków jest zapisywana w jednym szybkim pliku, dzięki czemu program nie musi za każdym razem odczytywać wszystkich plików WAV z osobna. Wynikiem działania jest gotowy plik audio o nazwie „answer.wav”.
Dodatkowo projekt obejmuje analizę różnic między przetwornikami 16-bitowymi a 8-bitowymi, badając ich wpływ na jakość dźwięku oraz precyzję sygnału.

## English

This program processes individual letter recordings and concatenates them into a single audio file based on the input text. The script automatically recognizes Polish special characters and digraphs (e.g., „cz”, „sz”, „dz”) to ensure correct pronunciation. To prevent clicks and gaps, a crossfade function is applied by overlapping the ends of recordings for smooth transitions. For better performance, the sound database is stored in a single optimized file, eliminating the need to read individual WAV files repeatedly. The final output is an audio file named „answer.wav”. 
Additionally, the project includes an analysis of the differences between 16-bit and 8-bit converters, evaluating their impact on sound quality and signal precision.

## Copyright

Copyright (c) 2025 Karol Bartnicki
All rights reserved.
