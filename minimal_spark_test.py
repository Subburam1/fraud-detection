import sys
import os

print("=== Minimal Spark Test ===")

# Test the minimal configuration approach
try:
    import pyspark
    from pyspark.sql import SparkSession
    print(f"✓ PySpark imported successfully (version: {pyspark.__version__})")
    
    # Try minimal configuration approach
    print("\n--- Trying minimal configuration ---")
    spark = SparkSession.builder \
        .appName("MinimalTest") \
        .master("local[1]") \
        .getOrCreate()
    
    print(f"✓ SparkSession created successfully with minimal config")
    print(f"  Spark Version: {spark.version}")
    
    # Test with a simple DataFrame
    data = [("Alice", 1), ("Bob", 2)]
    df = spark.createDataFrame(data, ["name", "value"])
    df.show()
    print("✓ DataFrame operations successful")
    
    spark.stop()
    print("\n✓ Minimal configuration test passed!")
    
except Exception as e:
    print(f"✗ Minimal configuration test failed: {e}")
    try:
        spark.stop()
    except:
        pass
    sys.exit(1)