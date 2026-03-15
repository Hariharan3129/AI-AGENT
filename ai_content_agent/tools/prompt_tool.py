from config import client

def generate_image_prompt(topic):

    prompt = f"""
Create a cinematic AI image generation prompt.

Topic: {topic}
"""

    response = client.chat.completions.create(
        messages=[
            {"role": "user", "content": prompt}
        ],
        model="llama-3.3-70b-versatile"
    )

    return response.choices[0].message.content