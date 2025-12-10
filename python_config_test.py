import sys
import os

print("=== Testing Spark with proper Python configuration ===")

try:
    import findspark
    findspark.init()
    print("✓ findspark initialized successfully")
    
    import pyspark
    from pyspark.sql import SparkSession
    print(f"✓ PySpark imported successfully (version: {pyspark.__version__})")
    
    # Get the Python executable path
    python_executable = sys.executable
    print(f"✓ Python executable: {python_executable}")
    
    # Try to create SparkSession with proper Python configuration
    print("\n--- Creating SparkSession with proper Python config ---")
    spark = SparkSession.builder \
        .appName("PythonConfigTest") \
        .master("local[1]") \
        .config("spark.pyspark.python", python_executable) \
        .config("spark.pyspark.driver.python", python_executable) \
        .getOrCreate()
    
    print(f"✓ SparkSession created successfully")
    print(f"  Spark Version: {spark.version}")
    
    # Test with a simple DataFrame
    print("\n--- Testing DataFrame Operations ---")
    data = [("Alice", 1), ("Bob", 2)]
    df = spark.createDataFrame(data, ["name", "value"])
    df.show()
    print("✓ DataFrame operations successful")
    
    # Clean up
    spark.stop()
    print("\n✓ All tests passed with proper Python configuration!")
    
except Exception as e:
    print(f"✗ Failed: {e}")
    try:
        spark.stop()
    except:
        pass
    sys.exit(1)