from config import client

def generate_hashtags(topic):

    prompt = f"""
Generate 15 trending hashtags for this topic:

{topic}
"""

    response = client.chat.completions.create(
        messages=[
            {"role": "user", "content": prompt}
        ],
        model="llama-3.3-70b-versatile"
    )

    return response.choices[0].message.content