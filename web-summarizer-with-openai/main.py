import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv
from openai import OpenAI


# ------------- Use requests to work with HTTP requests -------------# 
response = requests.get("https://canadiancybersecuritynetwork.com/")
# DEBUG:
# print(response.status_code) 
# print(response.text) 


# ------------- Use Beautiful soup to extract text from HTML -------------# 
soup = BeautifulSoup(response.text, "html.parser")
text = soup.get_text(separator=" ", strip=True)
# soup.get_text() extracts text from all HTML elements, not just the title.
# separator=" " puts spaces between text fragments.
# strip=True removes leading and trailing whitespace from each fragment.

# print(text) # Debug




OLLAMA_BASE_URL = "http://localhost:11434/v1"

ollama = OpenAI(base_url=OLLAMA_BASE_URL, api_key='ollama')

response = ollama.chat.completions.create(model="llama3.2", messages=[{"role": "user", "content": f"Summarize the following in 3 bullet points:{text}" }])

print(response.choices[0].message.content)

