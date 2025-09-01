import numpy as np
import librosa
import soundfile as sf
from scipy import signal
import random

class SoundGenerator:
    def __init__(self, sample_rate=44100):
        self.sample_rate = sample_rate
    
    def generate_sound(self, sound_type='explosion', duration=2.0, intensity=0.5):
        """Generate different types of sound effects using AI techniques"""
        
        sound_type = sound_type.strip().lower()  # Normalize input
        print(f"Generating sound of type: {sound_type}")  # Debug print
        
        intensity = np.clip(intensity, 0.1, 1.0)
        duration = np.clip(duration, 0.5, 10.0)
        
        if sound_type == 'explosion':
            return self._generate_explosion(duration, intensity)
        elif sound_type == 'impact':
            return self._generate_impact(duration, intensity)
        elif sound_type == 'scifi':
            return self._generate_scifi(duration, intensity)
        elif sound_type == 'ambient':
            return self._generate_ambient(duration, intensity)
        elif sound_type == 'laser':
            return self._generate_laser(duration, intensity)
        elif sound_type == 'thunder':
            return self._generate_thunder(duration, intensity)
        elif sound_type == 'boom':
            return self._generate_boom(duration, intensity)
        elif sound_type == 'door':
            return self._generate_door(duration, intensity)
        elif sound_type == 'gunshot':
            return self._generate_gunshot(duration, intensity)
        elif sound_type == 'magical':
            return self._generate_magical(duration, intensity)
        elif sound_type == 'drums':
            return self._generate_drums(duration, intensity)
        else:
            return self._generate_explosion(duration, intensity)
    
    def _generate_explosion(self, duration, intensity):
        """Generate explosion sound using noise and frequency modulation"""
        t = np.linspace(0, duration, int(self.sample_rate * duration))
        
        # Base explosion sound - low frequency rumble
        base_freq = 50 + 100 * intensity
        base_sound = 0.5 * np.sin(2 * np.pi * base_freq * t)
        
        # High frequency crackle
        crackle = np.random.normal(0, 0.3 * intensity, len(t))
        crackle = signal.lfilter([1], [1, -0.95], crackle)  # Add some resonance
        
        # Explosion envelope - quick attack, slow decay
        envelope = np.exp(-5 * t) * (1 - np.exp(-50 * t))
        
        # Combine sounds
        explosion = (base_sound + crackle) * envelope * intensity
        
        # Add reverb
        explosion = self._add_reverb(explosion, decay=0.7 * intensity)
        
        return explosion, self.sample_rate
    
    def _generate_impact(self, duration, intensity):
        """Generate impact/hit sound"""
        t = np.linspace(0, duration, int(self.sample_rate * duration))
        
        # Sharp attack with quick decay
        attack_time = 0.05 * (1 - intensity * 0.8)
        decay_time = duration - attack_time
        
        # Create envelope
        attack = np.linspace(0, 1, int(self.sample_rate * attack_time))
        decay = np.exp(-8 * np.linspace(0, decay_time, int(self.sample_rate * decay_time)))
        envelope = np.concatenate([attack, decay])
        
        # Generate impact sound with multiple frequencies
        freq1 = 200 + 800 * intensity
        freq2 = 800 + 1200 * intensity
        freq3 = 1500 + 2000 * intensity
        
        sound1 = 0.4 * np.sin(2 * np.pi * freq1 * t[:len(envelope)])
        sound2 = 0.3 * np.sin(2 * np.pi * freq2 * t[:len(envelope)])
        sound3 = 0.3 * np.sin(2 * np.pi * freq3 * t[:len(envelope)])
        
        impact = (sound1 + sound2 + sound3) * envelope * intensity
        
        return impact, self.sample_rate
    
    def _generate_scifi(self, duration, intensity):
        """Generate sci-fi sound using frequency modulation"""
        t = np.linspace(0, duration, int(self.sample_rate * duration))
        
        # FM synthesis for sci-fi sounds
        carrier_freq = 300 + 700 * intensity
        modulator_freq = 5 + 20 * intensity
        modulation_index = 2 + 8 * intensity
        
        modulator = modulation_index * np.sin(2 * np.pi * modulator_freq * t)
        carrier = np.sin(2 * np.pi * carrier_freq * t + modulator)
        
        # Add some noise for texture
        noise = 0.1 * intensity * np.random.normal(0, 1, len(t))
        
        # Envelope
        envelope = np.ones_like(t)
        envelope[int(0.8*len(t)):] = np.linspace(1, 0, len(t) - int(0.8*len(t)))
        
        scifi_sound = (carrier + noise) * envelope * intensity
        
        return scifi_sound, self.sample_rate
    
    def _generate_ambient(self, duration, intensity):
        """Generate ambient background sound"""
        t = np.linspace(0, duration, int(self.sample_rate * duration))
        
        # Multiple low-frequency oscillators
        lfo1 = 0.3 * np.sin(2 * np.pi * 0.2 * t)
        lfo2 = 0.2 * np.sin(2 * np.pi * 0.5 * t + np.pi/4)
        lfo3 = 0.1 * np.sin(2 * np.pi * 1.0 * t + np.pi/2)
        
        # Base drone
        base_freq = 100 + 50 * intensity
        drone = 0.4 * np.sin(2 * np.pi * base_freq * t)
        
        # Gentle noise
        noise = 0.05 * intensity * np.random.normal(0, 1, len(t))
        
        ambient = (drone + lfo1 + lfo2 + lfo3 + noise) * intensity
        
        # Add reverb for spaciousness
        ambient = self._add_reverb(ambient, decay=1.5)
        
        return ambient, self.sample_rate
    
    def _generate_laser(self, duration, intensity):
        """Generate laser beam sound"""
        t = np.linspace(0, duration, int(self.sample_rate * duration))
        
        # Sweeping frequency
        start_freq = 1000 + 2000 * intensity
        end_freq = 300 + 700 * intensity
        freq_sweep = np.linspace(start_freq, end_freq, len(t))
        
        # Generate swept sine wave
        phase = 2 * np.pi * np.cumsum(freq_sweep) / self.sample_rate
        laser = np.sin(phase)
        
        # Sharp attack, sustained, quick release
        attack = np.linspace(0, 1, int(0.1 * self.sample_rate))
        sustain = np.ones(int(0.7 * len(t) - len(attack)))
        release = np.linspace(1, 0, len(t) - len(attack) - len(sustain))
        envelope = np.concatenate([attack, sustain, release])
        
        laser = laser[:len(envelope)] * envelope * intensity
        
        return laser, self.sample_rate
    
    def _generate_thunder(self, duration, intensity):
        """Generate thunder sound"""
        t = np.linspace(0, duration, int(self.sample_rate * duration))
        
        # Low frequency rumble with random bursts
        base_freq = 30 + 70 * intensity
        base_sound = 0.6 * np.sin(2 * np.pi * base_freq * t)
        
        # Random crackles
        crackles = np.zeros_like(t)
        num_crackles = int(3 + 7 * intensity)
        for _ in range(num_crackles):
            pos = random.randint(0, len(t) - 1000)
            crackle = np.random.normal(0, 0.4 * intensity, 1000)
            crackle *= np.exp(-np.linspace(0, 10, 1000))
            crackles[pos:pos+1000] += crackle
        
        thunder = base_sound + crackles
        
        # Long reverb for thunder
        thunder = self._add_reverb(thunder, decay=2.0 * intensity)
        
        return thunder, self.sample_rate
    
    def _generate_boom(self, duration, intensity):
        """Generate deep boom sound"""
        t = np.linspace(0, duration, int(self.sample_rate * duration))
        
        # Very low frequency rumble
        base_freq = 20 + 50 * intensity
        boom = 0.8 * np.sin(2 * np.pi * base_freq * t)
        
        # Add some sub-bass harmonics
        harmonic1 = 0.3 * np.sin(2 * np.pi * base_freq * 2 * t)
        harmonic2 = 0.2 * np.sin(2 * np.pi * base_freq * 3 * t)
        
        # Envelope with slow attack and decay
        envelope = np.exp(-2 * t) * (1 - np.exp(-10 * t))
        
        combined = (boom + harmonic1 + harmonic2) * envelope * intensity
        
        # Heavy reverb for massive sound
        combined = self._add_reverb(combined, decay=1.5 * intensity)
        
        return combined, self.sample_rate
    
    def _generate_door(self, duration, intensity):
        """Generate door opening/closing sound"""
        t = np.linspace(0, duration, int(self.sample_rate * duration))
        
        # Creaking sound - modulated noise
        creak_freq = 2 + 5 * intensity
        creak = 0.4 * np.random.normal(0, 1, len(t))
        creak *= np.sin(2 * np.pi * creak_freq * t)
        
        # Wooden impact sound
        impact_time = 0.3 * duration
        impact_samples = int(self.sample_rate * impact_time)
        impact = np.zeros(len(t))
        impact[-impact_samples:] = 0.6 * np.random.normal(0, intensity, impact_samples)
        impact[-impact_samples:] *= np.exp(-10 * np.linspace(0, impact_time, impact_samples))
        
        # Combine sounds
        door_sound = creak + impact
        
        return door_sound, self.sample_rate
    
    def _generate_gunshot(self, duration, intensity):
        """Generate gunshot sound"""
        t = np.linspace(0, duration, int(self.sample_rate * duration))
        
        # Sharp attack - high frequency burst
        attack_time = 0.02
        attack_samples = int(self.sample_rate * attack_time)
        attack = np.random.normal(0, 0.8 * intensity, attack_samples)
        attack *= np.exp(-50 * np.linspace(0, attack_time, attack_samples))
        
        # Low frequency recoil
        recoil_freq = 80 + 120 * intensity
        recoil = 0.5 * np.sin(2 * np.pi * recoil_freq * t)
        recoil *= np.exp(-8 * t)
        
        # Combine and pad attack
        gunshot = np.zeros(len(t))
        gunshot[:attack_samples] = attack
        gunshot += recoil
        
        # Add reverb for echo
        gunshot = self._add_reverb(gunshot, decay=0.8 * intensity)
        
        return gunshot, self.sample_rate
    
    def _generate_magical(self, duration, intensity):
        """Generate magical/spell casting sound"""
        t = np.linspace(0, duration, int(self.sample_rate * duration))
        
        # Bell-like tones with harmonics
        base_freq = 300 + 400 * intensity
        magical = 0.3 * np.sin(2 * np.pi * base_freq * t)
        magical += 0.2 * np.sin(2 * np.pi * base_freq * 2.5 * t)
        magical += 0.1 * np.sin(2 * np.pi * base_freq * 4 * t)
        
        # Glitter effect - high frequency noise
        glitter = 0.15 * intensity * np.random.normal(0, 1, len(t))
        glitter *= np.sin(2 * np.pi * 8 * t)  # Modulate the noise
        
        # Build-up and release envelope
        attack = np.linspace(0, 1, int(0.3 * len(t)))
        release = np.linspace(1, 0, len(t) - len(attack))
        envelope = np.concatenate([attack, release])
        
        combined = (magical + glitter) * envelope * intensity
        
        # Ethereal reverb
        combined = self._add_reverb(combined, decay=2.0)
        
        return combined, self.sample_rate
    
    def _generate_drums(self, duration, intensity):
        """Generate drum sounds"""
        t = np.linspace(0, duration, int(self.sample_rate * duration))
        
        # Kick drum - low frequency pulse
        kick_freq = 60 + 40 * intensity
        kick = 0.8 * np.sin(2 * np.pi * kick_freq * t)
        kick *= np.exp(-15 * t)  # Quick decay
        
        # Snare drum - noise burst
        snare_time = 0.1 * duration
        snare_samples = int(self.sample_rate * snare_time)
        snare = np.random.normal(0, 0.6 * intensity, snare_samples)
        snare *= np.exp(-20 * np.linspace(0, snare_time, snare_samples))
        
        # Hi-hat - high frequency noise
        hihat = 0.3 * intensity * np.random.normal(0, 1, len(t))
        hihat *= np.sin(2 * np.pi * 8 * t)  # Modulate the noise
        
        # Combine drum sounds with timing
        drums = np.zeros(len(t))
        drums[:len(kick)] += kick
        
        # Add snare at 1/3 and 2/3 of duration
        snare_pos1 = int(len(t) * 0.33)
        snare_pos2 = int(len(t) * 0.66)
        drums[snare_pos1:snare_pos1+snare_samples] += snare[:min(snare_samples, len(drums)-snare_pos1)]
        drums[snare_pos2:snare_pos2+snare_samples] += snare[:min(snare_samples, len(drums)-snare_pos2)]
        
        # Add continuous hi-hat
        drums += hihat * 0.3
        
        return drums, self.sample_rate
    
    def _add_reverb(self, audio, decay=0.5):
        """Add simple reverb effect using convolution"""
        # Create impulse response for reverb
        reverb_length = int(self.sample_rate * decay)
        impulse = np.exp(-5 * np.linspace(0, decay, reverb_length))
        impulse *= np.random.normal(1, 0.1, reverb_length)  # Add some randomness
        
        # Convolve with original audio
        reverbed = np.convolve(audio, impulse, mode='same')
        
        # Mix dry and wet signals
        return 0.7 * audio + 0.3 * reverbed
    
    def _highpass_filter(self, audio, cutoff=100, order=5):
        """Apply a high-pass Butterworth filter to remove low frequencies"""
        nyq = 0.5 * self.sample_rate
        normal_cutoff = cutoff / nyq
        b, a = signal.butter(order, normal_cutoff, btype='high', analog=False)
        filtered_audio = signal.lfilter(b, a, audio)
        return filtered_audio

    def save_audio(self, audio_data, sample_rate, filename):
        """Save audio data to file"""
        # Normalize audio to prevent clipping with more headroom
        max_val = np.max(np.abs(audio_data))
        if max_val > 0:
            audio_data = audio_data / max_val * 0.6  # More headroom to reduce distortion

        # Apply soft clipping to reduce harsh peaks
        audio_data = np.tanh(audio_data)

        # Apply high-pass filter to clean low-frequency rumble
        audio_data = self._highpass_filter(audio_data, cutoff=80, order=4)
        
        sf.write(filename, audio_data, sample_rate)
    
    def generate_random_sound(self):
        """Generate a random sound with random parameters"""
        sound_types = ['explosion', 'impact', 'scifi', 'ambient', 'laser', 'thunder', 
                      'boom', 'door', 'gunshot', 'magical', 'drums']
        sound_type = random.choice(sound_types)
        duration = random.uniform(0.5, 3.0)
        intensity = random.uniform(0.3, 1.0)
        
        return self.generate_sound(sound_type, duration, intensity)
