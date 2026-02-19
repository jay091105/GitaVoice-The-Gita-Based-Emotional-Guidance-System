from backend.emotion_model import detect_emotion
from backend.rag_retriever import retrieve_verses
from backend.utils.prompt_builder import build_prompt
from backend.ollama_client import send_to_ollama
from backend.database import initialize_database, store_interaction

# Initialize the database
initialize_database()

def main(user_input):
    """
    Main function to process user input and generate a response.

    Args:
        user_input (str): The input text from the user.

    Returns:
        str: The generated response.
    """
    # Detect emotion
    emotion = detect_emotion(user_input)

    # Retrieve relevant verses
    verses = retrieve_verses(emotion)

    # Build structured prompt
    prompt = build_prompt(emotion, verses)

    # Send to LLM and get response
    response = send_to_ollama(prompt)

    # Enforce safety constraints
    if not verses:
        response = "I'm sorry, I couldn't find relevant verses. Please try again."
    elif "medical" in response.lower():
        response = "I'm not qualified to provide medical advice. Please consult a professional."

    # Store interaction
    store_interaction(emotion, [v['text'] for v in verses], response)

    return response