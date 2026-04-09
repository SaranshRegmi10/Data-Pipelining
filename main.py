from data_fetch import fetch_news
from data_transformation import transform_articles
from load_news import load_to_mysql

def run_pipeline():
    print("Starting Pipeline")

    raw_data = fetch_news(query='world')

    if not raw_data:
        print("No data extracted! Please try again")
        return
    
    clean_data = transform_articles(raw_data)

    if clean_data is not None:
       load_to_mysql(clean_data)
       print("Pipeline Completed")

    else:
        print('Transformation failed')

if __name__ == '__main__':
    run_pipeline()
