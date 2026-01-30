# Hello World GUI with Techno Music Generator

A PySide6-based GUI application that generates and plays 2-minute techno music compositions.

## Features

- **Rainbow Text Animation** - "Hello World!" text cycles through rainbow colors
- **Music Generation** - Click "Generate 2-Min Song" to create a unique 2-minute techno track
- **Fast Tempo** - 180 BPM high-energy electronic music
- **Drum Sounds** - Kick drums, snare drums, and hi-hats
- **Electric Guitar** - Power chord synth sounds with distortion
- **Music Control** - Play and stop buttons for audio playback

## Requirements

- Python 3.11+
- PySide6
- NumPy
- SciPy

## Installation

1. Create a virtual environment:
```bash
python -m venv venv
```

2. Activate the virtual environment:
```bash
# On Windows
.\venv\Scripts\Activate.ps1

# On macOS/Linux
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running the Application

```bash
python main.py
```

## Usage

1. Launch the app - "Hello World!" text will display with rainbow color animation
2. Click **"Generate 2-Min Song"** to create and play a techno composition
3. Click **"Stop Music"** to stop playback
4. Generate as many songs as you like!

## Project Structure

- `main.py` - Main application file with GUI and music generation logic
- `requirements.txt` - Python dependencies
- `.gitignore` - Git ignore rules

## Technical Details

The music generation uses:
- **Sample Rate**: 44.1 kHz (CD quality)
- **Tempo**: 180 BPM
- **Synth Components**:
  - Kick drums with pitch envelope
  - Snare drums with white noise
  - Closed hi-hats with metallic tone
  - Electric guitar using sawtooth waves with harmonics and soft clipping
  - Bass line with sine waves

## License

MIT
