from google import genai
import dotenv
import os

dotenv.load_dotenv()
api=os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api)



def llamar_agent():
    interaction = client.interactions.create(
        model="gemini-3.6-flash",
        input="."
    )
    print(interaction.output_text)