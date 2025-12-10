import requests
import time

def test_spark_ui():
    ports = [4040, 4041]
    for port in ports:
        try:
            response = requests.get(f'http://localhost:{port}', timeout=3)
            if response.status_code == 200:
                print(f"Spark UI is accessible on port {port}")
                return port
        except Exception as e:
            print(f"Spark UI not accessible on port {port}: {e}")
    
    print("Spark UI is not accessible on any expected port")
    return None

if __name__ == "__main__":
    test_spark_ui()