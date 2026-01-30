# Design Document

## Overview

This project is a small PySide6 GUI application that generates and plays short, synthesized techno music compositions.

## Files Added

- `main.py` — PySide6 application containing the GUI and music generation logic.
- `requirements.txt` — Lists `PySide6`, `numpy`, and `scipy`.
- `README.md` — Usage and installation instructions.
- `.gitignore` — Ignores `venv/`, audio files, and Python caches.
- `Design Document/Design Document.md` — This document.

## GUI

- Window title: "Hello World - PySide6"
- Animated label: `Hello World!` cycles through rainbow colors using a `QTimer`.
- Buttons:
  - `Generate 2-Min Song` — generates a 2-minute composition and plays it.
  - `Stop Music` — stops playback.

## Audio Generation

- Uses `numpy` and `scipy.io.wavfile` to synthesize audio and save `generated_song.wav`.
- Sample rate: 44100 Hz.
- Duration: 120 seconds (2 minutes).
- Tempo: configurable; final implementation uses 180 BPM per user request.

Synth components implemented:
- Kick drum (pitch envelope & decay)
- Snare drum (white noise with envelope)
- Hi-hats (noise + metallic components)
- Bass line (sine waves)
- Electric guitar-like synth (sawtooth + harmonics + soft clipping)

Sections:
- Intro section with drums and bass
- Main section with melody, bass, drums, and electric guitar

The generator composes sections and concatenates them to reach the full duration, then normalizes and writes a 16-bit WAV file.

## Playback

- Playback is handled by `QMediaPlayer` and `QAudioOutput` from `PySide6.QtMultimedia`.
- The app sets the media source to the generated WAV file and plays it; `Stop Music` calls `media_player.stop()`.

## Environment Setup

- A Python virtual environment `venv` was created and activated.
- Installed dependencies inside the venv:
  - PySide6
  - numpy
  - scipy

Commands used:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python main.py
```

## GitHub

- Local git repo was initialized and committed.
- Remote added: `https://github.com/Ltrain54/test-vs-project.git` and pushed to `main`.

## Next Steps / Ideas

- Improve the synth timbres (add filtering, LFO, reverb, or chorus effects).
- Add GUI controls for tempo, instrument mix, and pattern selection.
- Export options (MP3 encoding) — add dependency like `pydub` or `ffmpeg` if required.
- Save multiple generated tracks and a simple playlist UI.

## Notes & Limitations

- Generated music is algorithmic and approximates a techno style; it does not use any copyrighted material.
- Realistic instrument sounds require samples or advanced synthesis (beyond basic waveforms).

---

Generated on: 2026-01-30

## Execution Flow

```mermaid
flowchart TD
  Start([Start]) --> LaunchApp[Launch App - `main.py`]
  LaunchApp --> AnimatedLabel[Show animated `Hello World!` label]
  AnimatedLabel --> WaitUser[Wait for user input]
  WaitUser -->|Click Generate| Generate[Generate 2-min composition]
  Generate --> Save[Write `generated_song.wav` (44100 Hz, 16-bit)]
  Save --> Play[Play via `QMediaPlayer`/`QAudioOutput`]
  Play --> PlaybackLoop{Is music playing?}
  PlaybackLoop -->|Yes| WaitStop[User may click `Stop Music`]
  WaitStop -->|Stop clicked| Stop[Call `media_player.stop()`]
  PlaybackLoop -->|No (finished)| End([End])
  Stop --> End
```

This flowchart shows the high-level execution path: app launch, UI display and animation, user-triggered generation, audio file creation, playback, and stopping playback.
