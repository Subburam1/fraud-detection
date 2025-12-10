import sys
import os

print("=== Testing Spark Connection with PySpark 3.3.0 ===")

try:
    import pyspark
    from pyspark.sql import SparkSession
    print(f"✓ PySpark imported successfully (version: {pyspark.__version__})")
    
    # Try to create SparkSession
    print("\n--- Creating SparkSession ---")
    spark = SparkSession.builder \
        .appName("ConnectionTest") \
        .master("local[1]") \
        .config("spark.sql.session.timeZone", "UTC") \
        .config("spark.driver.host", "localhost") \
        .config("spark.driver.bindAddress", "127.0.0.1") \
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
    print("\n✓ All tests passed! Spark is working correctly with PySpark 3.3.0.")
    
except Exception as e:
    print(f"✗ Failed: {e}")
    try:
        spark.stop()
    except:
        pass
    sys.exit(1)