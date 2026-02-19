import json

# Load the Gita verses dataset
with open("data/gita_verses.json", "r") as file:
    gita_verses = json.load(file)

def retrieve_verses(emotion_tag):
    """
    Retrieves relevant Gita verses based on the given emotion tag.

    Args:
        emotion_tag (str): The emotion tag to filter verses.

    Returns:
        list: A list of verses relevant to the emotion.
    """
    return [verse for verse in gita_verses if emotion_tag in verse['tags']]