import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

class QAEngine:
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.model = "gpt-4o-mini"

    def ask_about_celebrity(self, context, question):
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": f"Context:\n{context}"},
                    {"role": "user", "content": question}
                ],
                max_tokens=300,
                timeout=15
            )

            return response.choices[0].message.content

        except Exception as e:
            return f"Error: {str(e)}"