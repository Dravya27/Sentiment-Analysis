import requests
from config import hf_api_key
api_url = "https://huggingface.co/models?pipeline_tag=text-classification" 

headers = {"Authorization": f"Bearer {hf_api_key}"}

text = "I love this movie! Its was fantastic"

response = requests.post(api_url, headers=headers, json={"inputs":text})

if response.status_code == 200:
    result = response.json()
    print(f"Sentiment: {result[0]['label']} with confidence score:{result[0]['score']}")
else:
    print(f"Error: {response.status_code}")