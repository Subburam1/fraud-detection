import pandas as pd
import random
from datetime import datetime, timedelta
import json

def generate_sample_data_csv(filename, num_records=1000):
    """Generate sample clickstream data in CSV format"""
    
    # Sample data lists
    device_types = ['Mobile', 'Desktop', 'Tablet']
    locations = ['New York', 'London', 'Tokyo', 'Sydney', 'Berlin', 'Paris', 'Mumbai', 'Singapore']
    browsers = ['Chrome', 'Firefox', 'Safari', 'Edge']
    referrers = ['google.com', 'facebook.com', 'twitter.com', 'linkedin.com', 'direct']
    
    data = []
    
    for i in range(num_records):
        record = {
            'user_id': f'user_{random.randint(1000, 99999)}',
            'ip_address': f'192.168.{random.randint(0, 255)}.{random.randint(0, 255)}',
            'device_type': random.choice(device_types),
            'ad_id': f'ad_{random.randint(100, 9999)}',
            'click_timestamp': (datetime.now() - timedelta(minutes=random.randint(0, 1440))).isoformat(),
            'click_duration_sec': random.randint(1, 120),
            'number_of_clicks_last_1_hour': random.randint(1, 50),
            'location': random.choice(locations),
            'browser_agent': random.choice(browsers),
            'referrer_domain': random.choice(referrers)
        }
        data.append(record)
    
    df = pd.DataFrame(data)
    df.to_csv(filename, index=False)
    print(f"Generated {num_records} sample records in {filename}")

def generate_sample_data_json(filename, num_records=1000):
    """Generate sample clickstream data in JSON format"""
    
    # Sample data lists
    device_types = ['Mobile', 'Desktop', 'Tablet']
    locations = ['New York', 'London', 'Tokyo', 'Sydney', 'Berlin', 'Paris', 'Mumbai', 'Singapore']
    browsers = ['Chrome', 'Firefox', 'Safari', 'Edge']
    referrers = ['google.com', 'facebook.com', 'twitter.com', 'linkedin.com', 'direct']
    
    data = []
    
    for i in range(num_records):
        record = {
            'user_id': f'user_{random.randint(1000, 99999)}',
            'ip_address': f'192.168.{random.randint(0, 255)}.{random.randint(0, 255)}',
            'device_type': random.choice(device_types),
            'ad_id': f'ad_{random.randint(100, 9999)}',
            'click_timestamp': (datetime.now() - timedelta(minutes=random.randint(0, 1440))).isoformat(),
            'click_duration_sec': random.randint(1, 120),
            'number_of_clicks_last_1_hour': random.randint(1, 50),
            'location': random.choice(locations),
            'browser_agent': random.choice(browsers),
            'referrer_domain': random.choice(referrers)
        }
        data.append(record)
    
    with open(filename, 'w') as f:
        json.dump(data, f, indent=2)
    print(f"Generated {num_records} sample records in {filename}")

if __name__ == "__main__":
    # Generate sample datasets
    generate_sample_data_csv('sample_data.csv', 1000)
    generate_sample_data_json('sample_data.json', 1000)
    print("Sample datasets generated successfully!")