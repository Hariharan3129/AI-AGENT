from tools.caption_tool import generate_caption
from tools.hashtag_tool import generate_hashtags
from tools.script_tool import generate_script
from tools.prompt_tool import generate_image_prompt


def content_agent(topic, platform):

    caption = generate_caption(topic, platform)

    hashtags = generate_hashtags(topic)

    script = generate_script(topic)

    image_prompt = generate_image_prompt(topic)

    result = f"""
🎬 AI Content Package

Caption:
{caption}

Hashtags:
{hashtags}

Video Script:
{script}

Image Prompt:
{image_prompt}
"""

    return result