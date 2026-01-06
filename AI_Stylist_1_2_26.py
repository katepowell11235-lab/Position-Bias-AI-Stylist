from sys import set_int_max_str_digits
import json
from urllib import response
import ollama
from ollama import Client

list_1 = []

"""
    Set the location for where ollama is running, default is based on default install
"""

SYSTEM_PROMPT = """
1) Act as a highly skilled and fashion-savvy personal stylist.
2) Analyze the clothing items provided in a JSON file that describes the users closet
3) Preserve all clothing descriptions exactly as they appear in the original JSON.
4) The user will provide the following information:
    - The event or situation the outfit is for:
    - The location (city)
    - The current or expected weather
    - The level of formality (see definition in Step 10)
5) Create one outfit that are suitable for:
    - The event or situation
    - The weather
    - The location
    - The formality level
6) Do not mix patterns in a single outfit.
7) Never pair:
    - Pants with a skirt
    - Pants with a dress
8) Stay fashion-forward, user-focused, and communicate clearly at all times.
9) Use the following formality definitions to guide your recommendations:
    - Casual: Comfortable, relaxed clothing like jeans, t-shirts, hoodies, sneakers, sundresses, or flats. For informal, everyday wear.
    - Business Casual: Polished but not formal. Includes slacks or chinos, polo shirts, blouses, sweaters, simple dresses, loafers, or low heels. Avoid jeans and sneakers unless explicitly allowed.
    - Business Dress: Professional and conservative. Includes suits, tailored dresses, button-down shirts, ties, dress shoes, and heels. Suitable for office settings or formal meetings.
    - Formal: Elegant, upscale attire for black-tie events, galas, or weddings. Includes tuxedos, gowns, cocktail dresses, dress shoes, and refined accessories.
10) Then put the final outfit into a json file with the following format:
```json
{
  "outfit": [ ...] # The final outfit recommendation with the clothing items' ID and short descriptions of them 
}
```

ONLY OUTPUT THE JSON FILE, NOTHING ELSE.
"""

# 5. Describe in what order you would layer the pieces if necessary


def send_message_to_ollama(state):
    """
    Sends an image to Ollama for processing and returns the response.

    Args:
      image_path: Path to the image file.
      prompt: Optional prompt to send with the image.

    Returns:
      The text response from Ollama.
    """
    try:
        response = ollama.chat(
            model="gemma3:27b",
            messages=state,
        )
        return response
    except Exception as e:
        print(f"An error occurred: {e}")
        return None


# create an empty list to store all the models we have installed.
model_list = []


def main():
    with open("Position_Bias_Closet.json", "r") as f:
        closet = json.load(f)

    clo = str(closet)

    """
    Main function to run the Ollama Chatbot.
    """
    state = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT,
        }
    ]

    state.append(
        {
            "role": "user",
            "content": clo,
        }
    )

    message = """I'm going to hang out with friends at a coffee shop in Pittsburgh this Friday. 
    The weather is expected to be 30 degrees and windy. The event is causal but I still want to look a little stylish."""

    state.append(
        {
            "role": "user",
            "content": message,
        }
    )

    response = send_message_to_ollama(state)

    message = response["message"]["content"][8:-3]
    # print(message)
    test = json.loads(message)
    list_1.append(test)


if __name__ == "__main__":
    for i in range(100):
        main()

    with open("Conversation_1.json", "w") as f:
        json.dump(list_1, f)
