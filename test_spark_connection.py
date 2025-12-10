import sys
import os

print("=== Spark Connection Test ===")

# Test 1: Basic PySpark import
try:
    import pyspark
    from pyspark.sql import SparkSession
    print(f"✓ PySpark imported successfully (version: {pyspark.__version__})")
except Exception as e:
    print(f"✗ Failed to import PySpark: {e}")
    sys.exit(1)

# Test 2: Create SparkSession with minimal configuration
print("\n--- Test 2: Creating SparkSession ---")
try:
    spark = SparkSession.builder \
        .appName("ConnectionTest") \
        .master("local[1]") \
        .config("spark.sql.session.timeZone", "UTC") \
        .config("spark.driver.host", "localhost") \
        .config("spark.driver.bindAddress", "127.0.0.1") \
        .getOrCreate()
    
    print(f"✓ SparkSession created successfully")
    print(f"  Spark Version: {spark.version}")
    
    # Test 3: Create a simple DataFrame
    print("\n--- Test 3: Creating DataFrame ---")
    try:
        data = [("Alice", 1), ("Bob", 2)]
        df = spark.createDataFrame(data, ["name", "value"])
        df.show()
        print("✓ DataFrame created and displayed successfully")
        
        # Test 4: Simple operation
        count = df.count()
        print(f"✓ DataFrame count operation successful: {count} rows")
        
        spark.stop()
        print("\n✓ All tests passed! Spark is working correctly.")
        
    except Exception as e:
        print(f"✗ Failed during DataFrame operations: {e}")
        spark.stop()
        sys.exit(1)
        
except Exception as e:
    print(f"✗ Failed to create SparkSession: {e}")
    print("This is likely due to compatibility issues between PySpark and Java versions.")
    sys.exit(1)