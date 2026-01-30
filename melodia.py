#Proyecto: Generador de audio desde cero en Python

import wave, struct, math

# Parámetros generales
muestras = 44100  # 44.1 kHz
amplitud = 32767

# Notas
F = 349.3
G = 392
A = 440
Bb = 466.16
C = 523.25
D = 587.33

# Figuras musicales
# Tempo: 114
semi = 60 / 114 / 4
corch = 60 / 114 / 2
corchP = 60 / 114 / 1.5
neg = 60 / 114

# Cada tupla es (frecuencia en Hz, duración en segundos)
melodia = [
    (F, semi), (G, semi), (Bb, semi), (G, semi), (D, corchP), (D, corch),
    (0, semi), (C, corchP), (0, corchP), (F, semi), (G, semi), (Bb, semi), (G, semi),
    (C, corchP), (C, corch), (0, semi), (Bb, corch), (0, semi), (A, semi), (G, corch),
    (F, semi), (G, semi), (Bb, semi), (G, semi), (Bb, neg), (C, corch), (A, corchP),
    (G, semi), (F, neg), (F, corch), (C, neg), (Bb, neg)
]

# Crear el archivo WAV
with wave.open("rickroll.wav", "w") as wav:
    wav.setparams((1, 2, muestras, 0, "NONE", "not compressed"))

    for frecuencia, duracion in melodia:
        for i in range(int(duracion * muestras)):
            valor = int(amplitud * math.sin(2 * math.pi * frecuencia * i / muestras))
            wav.writeframes(struct.pack("<h", valor))

print("✅ Archivo 'rickroll.wav' generado con éxito. ¡Reprodúcelo y disfruta!")
