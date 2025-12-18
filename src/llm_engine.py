
from openai import OpenAI

class LLMEngine:
    def __init__(self, api_key):
        if not api_key:
            raise ValueError("OpenAI API Key is required for LLMEngine")
        self.client = OpenAI(api_key=api_key)

    def generate_insights(self, transcript, prompt_template, model="gpt-4o"):
        """
        Generates insights from the transcript using the provided prompt template.
        
        Args:
            transcript (str): The text transcript to analyze.
            prompt_template (str): The template string with a {transcript} placeholder.
            model (str): The OpenAI model to use. Defaults to "gpt-4o".
            
        Returns:
            str: The generated insights.
        """
        if not transcript or not transcript.strip():
            raise ValueError("Transcript is empty.")
        
        if not prompt_template:
            raise ValueError("Prompt template is required.")

        # Construct the full prompt
        full_prompt = prompt_template.format(transcript=transcript)

        try:
            response = self.client.chat.completions.create(
                model=model,
                messages=[
                    {"role": "system", "content": "You are a helpful and professional AI assistant designed to analyze audio transcripts."},
                    {"role": "user", "content": full_prompt}
                ],
                temperature=0.7
            )
            return response.choices[0].message.content
        except Exception as e:
            raise RuntimeError(f"Insight generation failed: {str(e)}")
