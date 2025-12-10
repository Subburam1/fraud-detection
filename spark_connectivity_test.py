import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

print("=== Spark Connectivity Test ===")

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
        .appName("ConnectivityTest") \
        .master("local[1]") \
        .config("spark.sql.session.timeZone", "UTC") \
        .getOrCreate()
    
    print(f"✓ SparkSession created successfully")
    print(f"  Spark Version: {spark.version}")
    
    # Test 3: Create a simple DataFrame
    print("\n--- Test 3: Creating DataFrame ---")
    try:
        data = [("Alice", 1), ("Bob", 2), ("Charlie", 3)]
        columns = ["Name", "ID"]
        df = spark.createDataFrame(data, columns)
        df.show()
        print("✓ DataFrame created and displayed successfully")
        
        # Test 4: Simple operation
        print("\n--- Test 4: Simple operation ---")
        count = df.count()
        print(f"✓ DataFrame count operation successful: {count} rows")
        
    except Exception as e:
        print(f"✗ Failed during DataFrame operations: {e}")
        import traceback
        traceback.print_exc()
    
    # Clean up
    spark.stop()
    print("\n✓ SparkSession stopped successfully")
    
except Exception as e:
    print(f"✗ Failed to create SparkSession: {e}")
    import traceback
    traceback.print_exc()

print("\n=== Test Complete ===")