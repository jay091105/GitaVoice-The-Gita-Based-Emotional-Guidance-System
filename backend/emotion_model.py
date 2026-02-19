from transformers import pipeline

# Load the emotion detection model
emotion_classifier = pipeline("text-classification", model="bhadresh-savani/distilbert-base-uncased-emotion")

def detect_emotion(text):
    """
    Detects the emotion of the given text using a pretrained model.

    Args:
        text (str): The input text.

    Returns:
        str: The detected emotion label.
    """
    results = emotion_classifier(text)
    # Extract the label with the highest score
    return max(results, key=lambda x: x['score'])['label']