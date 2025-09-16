import random

NOTE_FREQUENCIES = {
    'C': 261.63,
    'c': 277.18,  # C#
    'D': 293.66,
    'd': 311.13,  # D#
    'E': 329.63,
    'F': 349.23,
    'f': 369.99,  # F#
    'G': 392.00,
    'g': 415.30,  # G#
    'A': 440.00,
    'a': 466.16,  # A#
    'B': 493.88,
}

NOTES = ['C', 'c', 'D', 'd', 'E', 'F', 'f', 'G', 'g', 'A', 'a', 'B']

def split_octaves(melody):
    split_melodies = []
    for octave_shift in [-1, 0, 1]:  
        modified_melody = []
        for token in melody.split():
            if token in NOTES:
                octave = 4 + octave_shift
                modified_melody.append(f"{token}{octave}")
            else:
                modified_melody.append(token)  
        split_melodies.append(' '.join(modified_melody))
    return split_melodies

with open('inputMelodies.txt', 'r') as file:
    input_melodies = file.readlines()

augmented_melodies = []
for melody in input_melodies:
    melody = melody.strip()
    augmented_melodies.extend(split_octaves(melody))

with open('inputMelodiesAugmented.txt', 'w') as file:
    for melody in augmented_melodies:
        file.write(melody + '\n')

print("The augmented melodies with octave splitting have been saved successfully.")