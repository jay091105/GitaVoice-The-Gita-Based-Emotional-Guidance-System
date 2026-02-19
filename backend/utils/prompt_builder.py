# Prompt builder utility

def build_prompt(emotion, verses):
    """
    Builds a structured prompt for the LLM based on the detected emotion and retrieved verses.

    Args:
        emotion (str): The detected emotion.
        verses (list): The list of relevant verses.

    Returns:
        str: The structured prompt.
    """
    verses_text = "\n".join([f"- {verse['text']}" for verse in verses])
    prompt = (
        f"The user is feeling {emotion}. Based on this emotion, here are some relevant verses from the Bhagavad Gita:\n"
        f"{verses_text}\n"
        "Please provide guidance based on these verses."
    )
    return prompt