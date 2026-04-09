import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEYS = os.getenv("API_key")

def fetch_news(query='general'):
    
    url = f'https://newsapi.org/v2/everything?q={query}&apiKey={API_KEYS}'
    print(f'Starting Extraction from category:{query}')

    try:
        response = requests.get(url)
        data = response.json()
        if response.status_code == 200:
            articles = data.get('articles',[])
            if not articles:
                print("Connection worked, but 0 articles where found from this query")
            else:
                print(f'Extration Sucessfull ! Found {len(articles)} articles.')
                
            return articles
            
        else:
            print(f"Failed to fetch, Status Code:{response.status_code}")
            return None
    except Exception as e:
        print(f'An error occurred during extraction:{e}')
        return None



