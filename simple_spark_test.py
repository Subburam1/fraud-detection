import os
import sys

# Add current directory to Python path
sys.path.insert(0, os.path.dirname(__file__))

print("=== Simple PySpark Test ===")

try:
    # Test basic PySpark functionality
    from pyspark.sql import SparkSession
    print("✓ PySpark SQL module imported successfully")
    
    # Create Spark session
    spark = SparkSession.builder \
        .appName("SimpleTest") \
        .master("local[2]") \
        .config("spark.ui.port", "4040") \
        .getOrCreate()
    
    print(f"✓ Spark Session created (Version: {spark.version})")
    print("✓ Spark UI should be accessible at http://localhost:4040")
    
    # Create a simple DataFrame
    data = [("Alice", 1), ("Bob", 2), ("Charlie", 3)]
    columns = ["Name", "ID"]
    df = spark.createDataFrame(data, columns)
    
    print("✓ DataFrame created successfully")
    print("✓ Sample data:")
    df.show()
    
    # Stop Spark session
    spark.stop()
    print("✓ Spark session stopped")
    
except Exception as e:
    print(f"✗ Error: {e}")
    import traceback
    traceback.print_exc()

print()
print("=== Instructions ===")
print("While this simple test runs, you can:")
print("1. Open your web browser and go to http://localhost:4040")
print("2. View the Spark Web UI which shows:")
print("   - Active jobs and stages")
print("   - Task execution details")
print("   - Memory and resource usage")
print("   - DAG visualization of processing steps")