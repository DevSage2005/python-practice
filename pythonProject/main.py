from midiutil import MIDIFile
import random

# Настройки
track = 0
channel = 0
time = 0  # такт (начало)
duration = 2  # длительность ноты (половинная)
tempo = 70   # медленный темп
volume = 100

# Создаем MIDI файл с 1 треком
midi = MIDIFile(1)
midi.addTempo(track, time, tempo)

# Основная тональность: Ля минор (A minor) - грустная и красивая
# Ноты: A3, B3, C4, D4, E4, F4, G4, A4
notes = [57, 59, 60, 62, 64, 65, 67, 69]  # MIDI номера

# Красивая арпеджио-последовательность для левой руки (бас + аккорды)
# Имитация "лупа" в стиле минимализма
left_hand_pattern = [
    (57, 2, 0.8),   # A2 (низкий бас) - длительность 2, громкость 80%
    (64, 1, 0.6),   # E3
    (60, 1, 0.6),   # C3
    (64, 1, 0.6),   # E3
    (57, 2, 0.7),   # A2
    (65, 1, 0.6),   # F3
    (60, 1, 0.6),   # C3
    (65, 1, 0.6),   # F3
    (57, 2, 0.8),   # A2
    (64, 1, 0.6),   # E3
    (67, 1, 0.6),   # G3
    (64, 1, 0.6),   # E3
    (57, 2, 0.8),   # A2
    (62, 1, 0.6),   # D3
    (60, 1, 0.6),   # C3
    (62, 1, 0.6),   # D3
]

# Правая рука (мелодия) - простая, но красивая тема
melody = [
    (69, 3), (67, 1), (65, 2), (64, 2),  # A4, G4, F4, E4
    (62, 3), (64, 1), (65, 2), (67, 4),  # D4, E4, F4, G4 (задержка)
    (69, 3), (67, 1), (65, 2), (64, 2),
    (62, 3), (60, 1), (62, 2), (64, 4)
]

# Добавляем ноты левой руки (аккомпанемент)
start_time = 0
for note, dur, vol_percent in left_hand_pattern:
    midi.addNote(track, channel, note, start_time, dur, int(volume * vol_percent))
    start_time += dur

# Сбрасываем время для правой руки (начинаем чуть позже, как бы "вступая")
# Но в MIDI все треки идут параллельно. Чтобы мелодия накладывалась на аккомпанемент,
# мы используем ту же шкалу времени.
time_counter = 0
for note, dur in melody:
    midi.addNote(track, channel, note, time_counter + 1.5, dur, volume)  # Сдвиг на 1.5 такта, чтобы мелодия вошла плавно
    time_counter += dur

# Добавляем "украшения" (высокие ноты для атмосферы) - случайные арпеджио в конце
for i in range(4):
    high_note = random.choice([72, 74, 76, 77, 79])  # C5, D5, E5, F5, G5
    midi.addNote(track, channel, high_note, 28 + i, 1, 60)

# Сохраняем файл
with open("beautiful_piano.mid", "wb") as f:
    midi.writeFile(f)

print("MIDI файл 'beautiful_piano.mid' успешно создан!")