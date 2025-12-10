import os
import sys

# Set environment variables before importing PySpark
os.environ['PYSPARK_PYTHON'] = sys.executable
os.environ['PYSPARK_DRIVER_PYTHON'] = sys.executable

print("=== Clean PySpark Test ===")

try:
    # Import PySpark
    import pyspark
    from pyspark.sql import SparkSession
    print(f"✓ PySpark imported successfully (version: {pyspark.__version__})")
    
    # Create SparkSession with minimal configuration
    print("\n--- Creating SparkSession ---")
    spark = SparkSession.builder \
        .appName("CleanTest") \
        .master("local[1]") \
        .getOrCreate()
    
    print(f"✓ SparkSession created successfully")
    print(f"  Spark Version: {spark.version}")
    
    # Test with a simple operation
    print("\n--- Testing basic operation ---")
    data = [1, 2, 3, 4, 5]
    rdd = spark.sparkContext.parallelize(data)
    result = rdd.sum()
    print(f"✓ RDD sum: {result}")
    
    # Clean up
    spark.stop()
    print("\n✓ All tests passed!")
    
except Exception as e:
    print(f"✗ Failed: {e}")
    import traceback
    traceback.print_exc()
    try:
        spark.stop()
    except:
        pass
    sys.exit(1)