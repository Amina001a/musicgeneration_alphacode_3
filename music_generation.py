import os
import random
from music21 import converter, instrument, note, chord, stream

# ==========================
# AI Music Generation Project
# ==========================

DATASET_PATH = "dataset"
OUTPUT_PATH = "output/generated_music.mid"

notes = []

print("=" * 50)
print("      MUSIC GENERATION AI")
print("=" * 50)

# -------------------------
# Read all MIDI files
# -------------------------

for file in os.listdir(DATASET_PATH):

    if file.endswith(".mid") or file.endswith(".midi"):

        print(f"Reading: {file}")

        try:
            midi = converter.parse(os.path.join(DATASET_PATH, file))

            parts = instrument.partitionByInstrument(midi)

            if parts:
                elements = parts.parts[0].recurse()
            else:
                elements = midi.flatten().notes

            for element in elements:

                # Store single notes
                if isinstance(element, note.Note):

                    pitch = str(element.pitch)

                    # Ignore invalid values
                    if any(c.isalpha() for c in pitch):
                        notes.append(pitch)

                # Store chords
                elif isinstance(element, chord.Chord):

                    notes.append(".".join(str(n) for n in element.normalOrder))

        except Exception as e:
            print("Skipped:", file)
            print(e)

print("\nTotal Notes Extracted:", len(notes))

if len(notes) == 0:
    print("No notes found!")
    exit()

# -------------------------
# Generate New Music
# -------------------------

generated_notes = []

for i in range(100):
    generated_notes.append(random.choice(notes))

# -------------------------
# Convert Generated Notes
# -------------------------

output_notes = []

offset = 0

for pattern in generated_notes:

    # ---------- Chords ----------
    if "." in pattern:

        try:

            chord_numbers = pattern.split(".")

            chord_list = []

            for num in chord_numbers:

                new_note = note.Note(int(num))
                new_note.storedInstrument = instrument.Piano()

                chord_list.append(new_note)

            new_chord = chord.Chord(chord_list)
            new_chord.offset = offset

            output_notes.append(new_chord)

        except:
            pass

    # ---------- Single Notes ----------
    else:

        try:

            if pattern.isdigit():
                continue

            new_note = note.Note(pattern)
            new_note.offset = offset
            new_note.storedInstrument = instrument.Piano()

            output_notes.append(new_note)

        except:
            pass

    offset += 0.5

# -------------------------
# Save MIDI
# -------------------------

music_stream = stream.Stream(output_notes)

os.makedirs("output", exist_ok=True)

music_stream.write("midi", fp=OUTPUT_PATH)

print("\n")
print("Music Generated Successfully!")
print("Saved File :", OUTPUT_PATH)
