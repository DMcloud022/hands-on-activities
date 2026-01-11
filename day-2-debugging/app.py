import os
import json
import requests
from datetime import datetime
import sqlite3

class DataProcessor:
    def __init__(self, db_path="data.db"):
        self.db_path = db_path
        self.setup_database()
    
    def setup_database(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS records (
                id INTEGER PRIMARY KEY,
                data TEXT,
                timestamp TEXT
            )
        ''')
        conn.commit()
        conn.close()
    
    def fetch_external_data(self):
        url = "https://jsonplaceholder.typicode.com/posts/1"
        response = requests.get(url)
        return response.json()
    
    def process_data(self, raw_data):
        processed = {
            "title": raw_data["title"].upper(),
            "word_count": len(raw_data["body"].split()),
            "processed_at": datetime.now().isoformat()
        }
        return processed
    
    def save_to_database(self, data):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO records (data, timestamp) VALUES (?, ?)",
            (json.dumps(data), datetime.now().isoformat())
        )
        conn.commit()
        conn.close()
    
    def get_latest_records(self, limit=5):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute(
            "SELECT * FROM records ORDER BY id DESC LIMIT ?",
            (limit,)
        )
        records = cursor.fetchall()
        conn.close()
        return records

def calculate_statistics(numbers):
    if not numbers:
        return {"error": "No numbers provided"}
    
    total = sum(numbers)
    average = total / len(numbers)
    maximum = max(numbers)
    minimum = min(numbers)
    
    return {
        "total": total,
        "average": average,
        "max": maximum,
        "min": minimum,
        "count": len(numbers)
    }

def read_config_file(filename="config.json"):
    with open(filename, 'r') as file:
        config = json.load(file)
    return config

def main():
    print("Starting application...")
    
    config = read_config_file()
    
    processor = DataProcessor(config["database_path"])
    
    external_data = processor.fetch_external_data()
    processed_data = processor.process_data(external_data)
    
    processor.save_to_database(processed_data)
    
    recent_records = processor.get_latest_records(3)
    print(f"Retrieved {len(recent_records)} recent records")
    
    test_numbers = [10, 20, 30, "40", 50]
    stats = calculate_statistics(test_numbers)
    print(f"Statistics: {stats}")
    
    print("Application completed successfully")

if __name__ == "__main__":
    main()