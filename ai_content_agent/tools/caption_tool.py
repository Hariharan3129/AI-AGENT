from config import client

def generate_caption(topic, platform):

    prompt = f"""
Create a viral social media caption.

Topic: {topic}
Platform: {platform}
"""

    response = client.chat.completions.create(
        messages=[
            {"role": "user", "content": prompt}
        ],
        model="llama-3.3-70b-versatile"
    )

    return response.choices[0].message.content