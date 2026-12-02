from midiutil import MIDIFile

midi = MIDIFile(4)
bpm = 124
for t in range(4):
    midi.addTempo(t, 0, bpm)

# Bass
time = 0
bass_notes = [38, 38, 41, 38]
for bar in range(93):
    for i, note in enumerate(bass_notes):
        midi.addNote(0, 0, note, time + i, 1, 90)
    time += 4

# Kick
for beat in range(372):
    midi.addNote(1, 1, 36, beat, 0.5, 100)

# Hats
for beat in range(0, 372, 2):
    midi.addNote(2, 2, 42, beat + 0.5, 0.25, 70)

# Pads
pad_notes = [50, 53, 57, 60]
for i in range(0, 93, 8):
    start = i * 4
    for note in pad_notes:
        midi.addNote(3, 3, note, start, 32, 60)

with open('ethereal_techno_3min.mid', 'wb') as f:
    midi.writeFile(f)
print('MIDI created: ethereal_techno_3min.mid')
