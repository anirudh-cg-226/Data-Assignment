import pandas as pd
import requests
from bs4 import BeautifulSoup

def scrape_and_save_data():
    
    url = 'https://en.wikipedia.org/wiki/List_of_largest_companies_by_revenue'
    
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        response = requests.get(url, headers=headers)
        response.raise_for_status() 
        
        soup = BeautifulSoup(response.text, 'html.parser')
        
        tables = pd.read_html(response.text, attrs={'class': 'wikitable'})
        if not tables:
            raise Exception("No tables found on the webpage")
            
        df = tables[0]
        
        if isinstance(df.columns, pd.MultiIndex):
            df.columns = [' '.join(col).strip() for col in df.columns.values]

        output_file = 'companies_data.csv'
        df.to_csv(output_file, index=False)
        print(f"Data has been successfully scraped and saved to {output_file}")
        
    except requests.RequestException as e:
        print(f"Error fetching the webpage: {e}")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    scrape_and_save_data()
