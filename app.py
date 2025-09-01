from flask import Flask, render_template, request, send_file, jsonify
import os
import numpy as np
from sound_generator import SoundGenerator
import tempfile

app = Flask(__name__)
sound_gen = SoundGenerator()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate_sound', methods=['POST'])
def generate_sound():
    try:
        # Get parameters from the request
        sound_type = request.form.get('sound_type', 'explosion')
        duration = float(request.form.get('duration', 2.0))
        intensity = float(request.form.get('intensity', 0.5))
        
        # Generate the sound
        audio_data, sample_rate = sound_gen.generate_sound(
            sound_type=sound_type,
            duration=duration,
            intensity=intensity
        )
        
        # Save to temporary file
        with tempfile.NamedTemporaryFile(suffix='.wav', delete=False) as tmp_file:
            sound_gen.save_audio(audio_data, sample_rate, tmp_file.name)
            tmp_filename = tmp_file.name
        
        # Return the audio file
        return send_file(
            tmp_filename,
            as_attachment=True,
            download_name=f"{sound_type}_sound.wav",
            mimetype='audio/wav'
        )
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

import uuid

@app.route('/preview_sound', methods=['POST'])
def preview_sound():
    try:
        # Get parameters from the request
        sound_type = request.form.get('sound_type', 'explosion')
        duration = float(request.form.get('duration', 2.0))
        intensity = float(request.form.get('intensity', 0.5))
        
        # Generate the sound
        audio_data, sample_rate = sound_gen.generate_sound(
            sound_type=sound_type,
            duration=duration,
            intensity=intensity
        )
        
        # Save to persistent preview file
        preview_dir = os.path.join('static', 'previews')
        os.makedirs(preview_dir, exist_ok=True)
        filename = f"{uuid.uuid4()}.wav"
        filepath = os.path.join(preview_dir, filename)
        sound_gen.save_audio(audio_data, sample_rate, filepath)
        
        # Return the preview file URL
        return jsonify({'preview_url': f'/static/previews/{filename}'})
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/preview_file/<filename>')
def preview_file(filename):
    return send_file(os.path.join(tempfile.gettempdir(), filename), mimetype='audio/wav')

if __name__ == '__main__':
    # Create necessary directories
    os.makedirs('templates', exist_ok=True)
    os.makedirs('static', exist_ok=True)
    
    app.run(debug=True, host='0.0.0.0', port=5000)
