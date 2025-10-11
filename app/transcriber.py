import whisper

model = whisper.load_model("base")

def transcribe_audio(audio_path):
    """Transcribes audio to text using Whisper."""
    result = model.transcribe(audio_path)
    return result["text"]
