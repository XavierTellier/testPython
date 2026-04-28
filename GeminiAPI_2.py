from google import genai
import os

# Get the directory where the script is located
script_dir = os.path.dirname(os.path.abspath(__file__))

# Build the full path to aaa.txt
file_path = os.path.join(script_dir, "list_students.txt")

# Open and read the file
with open(file_path, "r") as f:
    content = f.read()


# The client gets the API key from the environment variable `GEMINI_API_KEY`.
client = genai.Client()

response = client.models.generate_content(
    model="gemini-3-flash-preview", 
    contents=(
        f"In the following list of students, give me a list of the first names"
        f"(just the first names, one per line, no comment, no extra symbol): {content}")
)
print(response.text)

client.close()

