import os
import json
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq()


def generate_content(topic, platform, tone):
    try:

        system_prompt = f"""
        You are an expert content creator.

        Write content in a {tone} tone.
        Make the content engaging and high quality.
        """

        prompt = f"""
        Create a {platform} post about {topic}.

        Write in a {tone} tone.

        Return only valid JSON.

        JSON format:
        {{
            "title": "",
            "content": "",
            "hashtags": []
        }}
        """

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.7,
            top_p=0.9,
            max_tokens=800,
            response_format={"type": "json_object"}
        )

        output = response.choices[0].message.content

        data = json.loads(output)

        return data

    except Exception as e:

        return {
            "title": "Error",
            "content": str(e),
            "hashtags": []
        }