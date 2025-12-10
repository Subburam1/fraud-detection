import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

print("=== Ad Click Fraud Detection with Spark Processing ===")
print("This script will demonstrate:")
print("1. PySpark initialization")
print("2. Data processing with Spark")
print("3. Spark Web UI monitoring")
print()

try:
    print("1. Importing FraudDetector...")
    from backend.fraud_detector import FraudDetector
    print("   ✓ FraudDetector imported successfully")
    
    print("2. Creating Spark Session...")
    detector = FraudDetector()
    print(f"   ✓ Spark Session created (Version: {detector.spark.version})")
    print(f"   ✓ Spark UI should be accessible at http://localhost:4040")
    
    print("3. Processing sample data...")
    # Use the test CSV file we created earlier
    test_file = "test_data.csv"
    if os.path.exists(test_file):
        result = detector.process_data(test_file, "csv")
        print(f"   ✓ Data processed successfully")
        print(f"   ✓ Total records: {result['total_records']}")
        print(f"   ✓ Fraud count: {result['fraud_count']}")
        print(f"   ✓ Suspicious count: {result['suspicious_count']}")
        print(f"   ✓ Real count: {result['real_count']}")
        
        # Stop the Spark session
        detector.spark.stop()
        print("   ✓ Spark session stopped")
    else:
        print(f"   ✗ Test file {test_file} not found")
        detector.spark.stop()
        
except Exception as e:
    print(f"   ✗ Error: {e}")
    import traceback
    traceback.print_exc()

print()
print("=== Instructions ===")
print("1. Open your web browser and go to http://localhost:4040 to view the Spark Web UI")
print("2. You should see running jobs and task progress in the UI")
print("3. The Spark UI shows real-time processing information including:")
print("   - Job progress and stages")
print("   - Task execution details")
print("   - Memory and resource usage")
print("   - DAG visualization of processing steps")