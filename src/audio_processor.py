
import os
from openai import OpenAI

class AudioProcessor:
    def __init__(self, api_key):
        if not api_key:
            raise ValueError("OpenAI API Key is required for AudioProcessor")
        self.client = OpenAI(api_key=api_key)

    def transcribe(self, audio_file_path, model="whisper-1"):
        """
        Transcribes the given audio file using OpenAI Whisper API.
        
        Args:
            audio_file_path (str): Path to the audio file.
            model (str): The Whisper model to use. Defaults to "whisper-1".
            
        Returns:
            str: The transcribed text.
        """
        if not os.path.exists(audio_file_path):
            raise FileNotFoundError(f"Audio file not found: {audio_file_path}")

        try:
            with open(audio_file_path, "rb") as audio_file:
                transcript = self.client.audio.transcriptions.create(
                    model=model,
                    file=audio_file
                )
            return transcript.text
        except Exception as e:
            raise RuntimeError(f"Transcription failed: {str(e)}")
