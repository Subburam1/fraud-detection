import sys
import os

print("=== Minimal Spark Test ===")

try:
    import pyspark
    from pyspark.sql import SparkSession
    print(f"✓ PySpark imported successfully (version: {pyspark.__version__})")
    
    # Try the simplest possible SparkSession creation
    print("\n--- Trying minimal SparkSession creation ---")
    spark = SparkSession.builder \
        .appName("SimpleTest") \
        .master("local[1]") \
        .getOrCreate()
    
    print(f"✓ SparkSession created successfully")
    print(f"  Spark Version: {spark.version}")
    
    # Test with a simple DataFrame
    data = [("Test", 1)]
    df = spark.createDataFrame(data, ["name", "value"])
    df.show()
    print("✓ DataFrame operations successful")
    
    spark.stop()
    print("\n✓ Minimal test passed!")
    
except Exception as e:
    print(f"✗ Minimal test failed: {e}")
    try:
        spark.stop()
    except:
        pass
    sys.exit(1)