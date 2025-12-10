import os
import sys

# Set environment variables
os.environ['PYSPARK_PYTHON'] = sys.executable
os.environ['PYSPARK_DRIVER_PYTHON'] = sys.executable

print("=== Simple PySpark Test ===")

try:
    import pyspark
    from pyspark.sql import SparkSession
    print(f"✓ PySpark imported successfully (version: {pyspark.__version__})")
    
    # Try the absolute minimal approach
    print("\n--- Trying minimal SparkSession ---")
    spark = SparkSession.builder \
        .appName("SimpleTest") \
        .master("local[1]") \
        .getOrCreate()
    
    print(f"✓ SparkSession created successfully")
    print(f"  Spark Version: {spark.version}")
    
    # Test with a simple operation
    data = [1, 2, 3, 4, 5]
    rdd = spark.sparkContext.parallelize(data)
    result = rdd.sum()
    print(f"✓ RDD sum: {result}")
    
    spark.stop()
    print("\n✓ All tests passed!")
    
except Exception as e:
    print(f"✗ Failed: {e}")
    import traceback
    traceback.print_exc()