import os
from dotenv import load_dotenv
from google import genai
from tools.file_tools import list_files, read_file , search_code , write_file , edit_file

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)


def ask_gemini(prompt):

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
        config={
            "tools": [list_files, read_file, search_code, write_file , edit_file],
        }
    )

  

    return response.text