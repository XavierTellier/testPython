from google import genai

# The client gets the API key from the environment variable `GEMINI_API_KEY`.
client = genai.Client()

response = client.models.generate_content(
    model="gemini-3-flash-preview", 
    contents="What is life ?",
    config={
        'temperature': 2,  #Set to 0 to have always the same 'plain' answer
        'top_p': 0.95,
        'top_k': 40,
    },
)
print(response.text)