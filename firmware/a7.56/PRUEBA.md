# Alpha 7.56 — prueba

Alpha 7.56 = Alpha 7.55 + `tools/qz32.py` + `undo.use_q2()` (el usuario, 2026-11-29: «Change the shift+play behavior: one tap: quantize to 32nd (closest microstep 1 or 4). While shift is maintained, a second press quantizes to the 16th»). `qz32` va en dos tramos muertos del stock; la imagen no crece (`0x6FF6C`).

En una vista de pista (Synth 1 / 2, MIDI 1 / 2 o un drum), con notas grabadas en vivo fuera de tiempo:

**1. Primer toque: fusa**
1. Shift mantenido + Play: cada nota va al micropaso 1 o 4 de su paso, el más cercano (micropaso 2 → 1, 3 → 4, 5 → 4, 6 → micropaso 1 del paso siguiente). Play en verde.
2. Drums igual (un golpe solo por paso; un roll no se toca).

**2. Segundo toque con Shift sin soltar: semicorchea**
1. Sin soltar Shift, Play otra vez: todo al micropaso 1 como en la 7.55, **contado desde el patrón original** (una nota que estaba en el micropaso 3 vuelve a su paso, no al siguiente).
2. Un tercer toque no mueve nada.
3. Soltar Shift: el siguiente Shift + Play vuelve a ser fusa.

**3. Deshacer**
1. Tras los dos toques, Clear + Duplicate = el patrón de antes del primero.

**4. Lo de siempre:** la 7.55 (VA-drum), latch tras la escucha del patch, USB → MIDI Out (pad 24); el tono cromático de los drums se mueve con su golpe.

Emulación: `python tools/emu_qz32.py firmware/a7.56 firmware/a7.55` (8), `emu_chromfix.py` (dos toques), `emu_undo.py`.
