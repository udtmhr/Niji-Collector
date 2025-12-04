import os
import logging
import json

logger = logging.getLogger(__name__)

class Summarizer:
    def __init__(self):
        self.openai_api_key = os.getenv("OPENAI_API_KEY")
        self.gemini_api_key = os.getenv("GEMINI_API_KEY")
        self.model = "gpt-4o" # Default
        
        if self.openai_api_key:
            import openai
            self.openai_client = openai.OpenAI(api_key=self.openai_api_key)
        else:
            self.openai_client = None

        if self.gemini_api_key:
            import google.generativeai as genai
            genai.configure(api_key=self.gemini_api_key)
            self.gemini_model = genai.GenerativeModel('gemini-pro')
        else:
            self.gemini_model = None

    def summarize(self, text):
        """
        Summarize the given text using an LLM.
        """
        prompt = f"Summarize the following text in Japanese, focusing on key events, dates, and announcements:\n\n{text}"
        
        try:
            if self.openai_client:
                response = self.openai_client.chat.completions.create(
                    model=self.model,
                    messages=[{"role": "user", "content": prompt}]
                )
                return response.choices[0].message.content
            elif self.gemini_model:
                response = self.gemini_model.generate_content(prompt)
                return response.text
            else:
                logger.warning("No AI API key found. Returning mock summary.")
                return f"[MOCK SUMMARY] {text[:100]}..."
        except Exception as e:
            logger.error(f"Error in summarization: {e}")
            return text[:200] + "..."

    def extract_schedule(self, text):
        """
        Extract date, time, and event title from text.
        Returns a JSON object.
        """
        prompt = """
        Extract the schedule from the following text. 
        Return a JSON object with keys: "date" (YYYY-MM-DD), "time" (HH:MM, optional), "title", "url" (if any).
        If no schedule is found, return null.
        Text:
        """ + text

        try:
            if self.openai_client:
                response = self.openai_client.chat.completions.create(
                    model=self.model,
                    messages=[{"role": "user", "content": prompt}],
                    response_format={"type": "json_object"}
                )
                return json.loads(response.choices[0].message.content)
            elif self.gemini_model:
                # Gemini doesn't strictly enforce JSON mode in the same way yet, but we can ask for it.
                response = self.gemini_model.generate_content(prompt + "\nReturn strictly valid JSON.")
                # Basic cleanup for JSON
                content = response.text.strip()
                if content.startswith("```json"):
                    content = content[7:-3]
                return json.loads(content)
            else:
                return {"date": None, "title": "Extracted Title", "url": None}
        except Exception as e:
            logger.error(f"Error in schedule extraction: {e}")
            return None
