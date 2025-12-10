import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

# Test importing and creating FraudDetector
try:
    from backend.fraud_detector import FraudDetector
    print("Import successful")
    
    # Try to create detector
    detector = FraudDetector()
    print("FraudDetector created successfully")
    print(f"Spark Version: {detector.spark.version}")
    
    # Stop the session
    detector.spark.stop()
    print("Test completed successfully!")
    
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()