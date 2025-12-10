import requests

# Test the upload endpoint
url = 'http://127.0.0.1:5000/upload'

# Upload the test CSV file
with open('test_data.csv', 'rb') as f:
    files = {'file': f}
    response = requests.post(url, files=files)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.json()}")