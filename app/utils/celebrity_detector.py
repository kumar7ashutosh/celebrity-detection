import os
import base64
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

class CelebrityDetector:
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.model = "gpt-4o-mini"

    def identify(self, image_bytes):
        encoded_image = base64.b64encode(image_bytes).decode()

        print("CALLING OPENAI...")

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {
                                "type": "text",
                                "text": """Describe the visible characteristics of the person in this image.

Focus only on:
- Physical appearance (age range, gender, facial features, hair, expression)
- Clothing and style
- General vibe or setting

If relevant, you may guess the type of profession (e.g., actor, athlete), 
but do NOT identify or name the person.

Do NOT mention recognition limitations. Just describe what you see.
"""
                            },
                            {
                                "type": "image_url",
                                "image_url": {
                                    "url": f"data:image/jpeg;base64,{encoded_image}"
                                }
                            }
                        ]
                    }
                ],
                max_tokens=300,
                timeout=15
            )

            return response.choices[0].message.content

        except Exception as e:
            return f"Error: {str(e)}"