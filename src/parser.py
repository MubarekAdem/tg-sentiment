import os
import pandas as pd
from bs4 import BeautifulSoup

def parse_telegram_html(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        # Using 'html.parser' as a fallback if lxml is acting up
        soup = BeautifulSoup(f, 'html.parser')
    
    data = []
    # Broaden the search: look for all message divs
    messages = soup.find_all('div', class_='message')
    
    for msg in messages:
        # Find the text div specifically
        text_div = msg.find('div', class_='text')
        
        # Telegram often nests text in <span> or <a> tags inside the div
        if text_div:
            text = text_div.get_text(" ", strip=True) 
            
            # Find Date: It's usually in a div with class "pull_right date"
            # We look for the 'title' attribute which contains the full timestamp
            date_div = msg.find('div', class_='date')
            date_str = date_div.get('title') if date_div else None
            
            if text:
                data.append({
                    'datetime': date_str,
                    'text': text
                })
    
    return data

def aggregate_files(folder_path):
    all_data = []
    # Ensure we are looking for .html and .htm
    files = [f for f in os.listdir(folder_path) if f.lower().endswith(('.html', '.htm'))]
    
    if not files:
        print(f"❌ Error: No HTML files found in {folder_path}")
        return pd.DataFrame()

    for file in files:
        file_path = os.path.join(folder_path, file)
        file_data = parse_telegram_html(file_path)
        print(f"📖 {file}: Found {len(file_data)} messages.") # Diagnostic print
        all_data.extend(file_data)
        
    return pd.DataFrame(all_data)