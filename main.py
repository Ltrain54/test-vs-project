import sys
import numpy as np
from scipy.io import wavfile
import os
from PySide6.QtWidgets import QApplication, QMainWindow, QLabel, QVBoxLayout, QWidget, QPushButton
from PySide6.QtCore import Qt, QTimer, QThread
from PySide6.QtMultimedia import QMediaPlayer, QAudioOutput
from PySide6.QtCore import QUrl


class HelloWorldWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.color_index = 0
        self.rainbow_colors = [
            "#FF0000",  # Red
            "#FF7F00",  # Orange
            "#FFFF00",  # Yellow
            "#00FF00",  # Green
            "#0000FF",  # Blue
            "#4B0082",  # Indigo
            "#9400D3",  # Violet
        ]
        self.media_player = QMediaPlayer()
        self.audio_output = QAudioOutput()
        self.media_player.setAudioOutput(self.audio_output)
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("Hello World - PySide6")
        self.setGeometry(100, 100, 400, 300)

        # Create central widget and layout
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout()

        # Create and add label
        self.label = QLabel("Hello World!")
        self.label.setAlignment(Qt.AlignCenter)
        self.update_label_color()
        layout.addWidget(self.label)

        # Create button for music generation
        self.music_button = QPushButton("Generate 2-Min Song")
        self.music_button.setStyleSheet("font-size: 14px; padding: 10px;")
        self.music_button.clicked.connect(self.generate_and_play_music)
        layout.addWidget(self.music_button)

        # Create button to stop music
        self.stop_button = QPushButton("Stop Music")
        self.stop_button.setStyleSheet("font-size: 14px; padding: 10px;")
        self.stop_button.clicked.connect(self.stop_music)
        self.stop_button.setEnabled(False)
        layout.addWidget(self.stop_button)

        central_widget.setLayout(layout)

        # Create timer for rainbow animation
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_label_color)
        self.timer.start(100)  # Update every 100ms

    def update_label_color(self):
        color = self.rainbow_colors[self.color_index]
        self.label.setStyleSheet(f"font-size: 24px; font-weight: bold; color: {color};")
        self.color_index = (self.color_index + 1) % len(self.rainbow_colors)

    def generate_and_play_music(self):
        """Generate a simple 2-minute musical composition"""
        self.music_button.setText("Generating...")
        self.music_button.setEnabled(False)
        self.stop_button.setEnabled(False)
        QApplication.processEvents()

        # Generate the music in a separate operation
        audio_file = self.create_song()
        
        # Play the generated audio
        self.media_player.setSource(QUrl.fromLocalFile(os.path.abspath(audio_file)))
        self.media_player.play()
        
        self.music_button.setText("Generate 2-Min Song")
        self.music_button.setEnabled(True)
        self.stop_button.setEnabled(True)

    def stop_music(self):
        """Stop the currently playing music"""
        self.media_player.stop()
        self.stop_button.setEnabled(False)
        self.music_button.setEnabled(True)

    def create_song(self):
        """Create a fast-paced techno song with 180 BPM, drums, and electric guitar"""
        sample_rate = 44100  # CD quality
        duration = 120  # 2 minutes in seconds
        bpm = 180  # Fast techno tempo
        beat_duration = 60 / bpm  # Duration of one beat
        
        audio_data = np.array([], dtype=np.float32)
        
        # Musical notes in Hz
        notes = {
            'C': 130.81, 'D': 146.83, 'E': 164.81, 'F': 174.61, 'G': 196.00,
            'A': 220.00, 'B': 246.94, 'C_high': 261.63, 'D_high': 293.66,
            'E_high': 329.63, 'F_high': 349.23, 'G_high': 391.99, 'A_high': 440.00
        }
        
        # Guitar chord progression (power chords for electric guitar feel)
        guitar_progression = ['G', 'G', 'A', 'A', 'G', 'G', 'A', 'A']
        
        # Bass pattern
        bass_pattern = ['G', 'G', 'G', 'G', 'A', 'A', 'A', 'A'] * 2
        
        # Drum pattern (kick on 1,3 and snare on 2,4)
        drum_pattern = [1, 0, 2, 0] * 8
        
        # Generate full 2-minute track
        bars_processed = 0
        while len(audio_data) < sample_rate * duration:
            section_audio = self.generate_fast_techno_section(
                sample_rate, beat_duration,
                bass_pattern, guitar_progression, drum_pattern, 180
            )
            
            audio_data = np.concatenate([audio_data, section_audio])
            bars_processed += 1
        
        # Trim to exactly 2 minutes
        target_samples = sample_rate * duration
        audio_data = audio_data[:target_samples]
        
        # Normalize and convert to 16-bit
        if np.max(np.abs(audio_data)) > 0:
            audio_data = audio_data / np.max(np.abs(audio_data)) * 0.9
        audio_data = np.int16(audio_data * 32767)
        
        # Save to file
        output_file = "generated_song.wav"
        wavfile.write(output_file, sample_rate, audio_data)
        
        return output_file

    def generate_fast_techno_section(self, sample_rate, beat_duration, bass_pattern, guitar_pattern, drum_pattern, bpm):
        """Generate a fast techno section with drums, bass, and electric guitar"""
        notes = {
            'C': 130.81, 'D': 146.83, 'E': 164.81, 'F': 174.61, 'G': 196.00,
            'A': 220.00, 'B': 246.94, 'C_high': 261.63, 'D_high': 293.66,
            'E_high': 329.63, 'F_high': 349.23, 'G_high': 391.99, 'A_high': 440.00
        }
        
        section_data = np.array([], dtype=np.float32)
        beats_per_bar = 4
        total_beats = beats_per_bar * 2  # 2 bars per section
        
        for beat in range(total_beats):
            beat_samples = int(sample_rate * beat_duration)
            t = np.linspace(0, beat_duration, beat_samples, False)
            beat_data = np.zeros(beat_samples, dtype=np.float32)
            
            # Kick drum on beat 1 and 3
            drum_type = drum_pattern[beat % len(drum_pattern)]
            if drum_type == 1:  # Kick
                kick = self.generate_kick_drum_fast(beat_duration, sample_rate)
                beat_data[:len(kick)] += kick
            elif drum_type == 2:  # Snare
                snare = self.generate_snare_drum(beat_duration, sample_rate)
                beat_data[:len(snare)] += snare
            
            # Hi-hat every beat (fast techno feel)
            hihat = self.generate_hihat_closed(beat_duration * 0.25, sample_rate) * 0.3
            hihat_len = min(int(sample_rate * beat_duration * 0.25), beat_samples)
            beat_data[:hihat_len] += hihat[:hihat_len]
            
            # Bass line
            bass_note = bass_pattern[beat % len(bass_pattern)]
            bass_freq = notes[bass_note]
            bass = np.sin(2 * np.pi * bass_freq * t) * 0.35
            beat_data += bass
            
            # Electric guitar (power chords) - plays on every 2 beats
            if beat % 2 == 0:
                guitar_note = guitar_pattern[beat % len(guitar_pattern)]
                guitar = self.generate_electric_guitar(guitar_note, beat_duration, sample_rate, notes)
                beat_data += guitar * 0.4
            
            section_data = np.concatenate([section_data, beat_data])
        
        return section_data

    def generate_kick_drum_fast(self, duration, sample_rate):
        """Generate a punchy fast kick drum for 180 BPM"""
        samples = int(sample_rate * duration)
        t = np.linspace(0, duration, samples, False)
        
        # Steeper pitch drop for fast tempo
        pitch = 200 * np.exp(-50 * t)
        
        # Quicker decay
        envelope = np.exp(-10 * t)
        
        # Generate the kick
        kick = np.sin(2 * np.pi * pitch * t) * envelope * 0.9
        
        return kick.astype(np.float32)

    def generate_snare_drum(self, duration, sample_rate):
        """Generate a snappy snare drum sound"""
        samples = int(sample_rate * duration)
        t = np.linspace(0, duration, samples, False)
        
        # White noise with quick envelope
        noise = np.random.normal(0, 0.15, samples)
        envelope = np.exp(-20 * t)
        
        snare = noise * envelope * 0.8
        
        return snare.astype(np.float32)

    def generate_hihat_closed(self, duration, sample_rate):
        """Generate a closed hi-hat with more metallic sound"""
        samples = int(sample_rate * duration)
        t = np.linspace(0, duration, samples, False)
        
        # Combine multiple frequencies for metallic sound
        noise = np.random.normal(0, 0.12, samples)
        
        # Add some pitched components
        hats = noise + 0.3 * np.sin(2 * np.pi * 8000 * t)
        
        # Quick envelope
        envelope = np.exp(-30 * t)
        hihat = hats * envelope
        
        return hihat.astype(np.float32)

    def generate_electric_guitar(self, note_name, duration, sample_rate, notes):
        """Generate an electric guitar sound using sawtooth wave with distortion"""
        samples = int(sample_rate * duration)
        t = np.linspace(0, duration, samples, False)
        
        freq = notes[note_name]
        
        # Sawtooth wave (more like electric guitar)
        sawtooth = 2 * (t * freq - np.floor(t * freq + 0.5))
        
        # Add some harmonics for richness
        harmonics = 0.3 * np.sin(2 * np.pi * freq * 2 * t)
        harmonics += 0.15 * np.sin(2 * np.pi * freq * 3 * t)
        
        guitar = sawtooth + harmonics
        
        # Soft clipping for distortion effect
        guitar = np.tanh(guitar * 2)
        
        # Amplitude envelope
        attack = 0.01
        decay = duration - 0.05
        envelope = np.ones_like(t)
        
        # Attack phase
        attack_samples = int(sample_rate * attack)
        envelope[:attack_samples] = np.linspace(0, 1, attack_samples)
        
        # Decay phase
        decay_samples = int(sample_rate * 0.05)
        envelope[-decay_samples:] = np.linspace(1, 0.5, decay_samples)
        
        guitar *= envelope * 0.4
        
        return guitar.astype(np.float32)


def main():
    app = QApplication(sys.argv)
    window = HelloWorldWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
