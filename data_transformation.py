import pandas as pd
from data_fetch import fetch_news


news_data = fetch_news()

def transform_articles(news_data):
    if not news_data:
        return None
    
    df = pd.DataFrame(news_data)

    columns_to_keep = ['title','author','publishedAt','description','url']
    df = df[columns_to_keep]

    df['publishedAt'] = pd.to_datetime(df['publishedAt'])

    df['author'] = df['author'].fillna('Unknown')
    df['description'] = df['description'].fillna('No description available')

    print(f"Transforamtion completed! Cleaned {len(df)} rows.")

    return df

