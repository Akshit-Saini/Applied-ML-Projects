# Melody Generation using GPT

Developed a GPT-based sequence model to generate monophonic melodies from simplified MIDI data.

## 🎵 Project Summary

- Used simplified MIDI representation (single octave, single stream)
- Modeled melody as token sequences
- Applied GPT transformer to generate valid melodic patterns

## ⚙️ Model Components

- Custom tokenizer (pitch + time dimension)
- Sequence modeling with TransformerDecoder
- Minimal data augmentation

## 📈 Results

- Achieved low perplexity on validation set
- Generated playable melodic sequences

## 📁 Files

- `melody_gpt.py`: Training + generation
- `melody_tokenizer.py`: Tokenization logic
- `data/`: Training melodies

## 🎧 Future Work

- Extend to polyphonic sequences
- Use VAE-GPT hybrid

> 📘 The assignment prompt (`assignment.pdf`) is included for academic reference. It was part of coursework at Trinity College Dublin. All analysis and code are original work by Akshit Saini.