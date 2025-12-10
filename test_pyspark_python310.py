import os
import sys

# Set environment variables
os.environ['PYSPARK_PYTHON'] = sys.executable
os.environ['PYSPARK_DRIVER_PYTHON'] = sys.executable

print("=== PySpark Test with Python 3.10 ===")
print(f"Python version: {sys.version}")
print(f"Python executable: {sys.executable}")

try:
    import pyspark
    print(f"PySpark version: {pyspark.__version__}")
    
    # Try to create a SparkContext first
    from pyspark import SparkContext, SparkConf
    print("Attempting to create SparkContext...")
    
    conf = SparkConf().setAppName("TestApp").setMaster("local[1]")
    conf.set("spark.sql.execution.arrow.pyspark.enabled", "false")
    
    sc = SparkContext(conf=conf)
    print("✓ SparkContext created successfully")
    
    # Now try to create SparkSession
    from pyspark.sql import SparkSession
    print("Attempting to create SparkSession...")
    
    spark = SparkSession(sc)
    print(f"✓ SparkSession created successfully")
    print(f"Spark version: {spark.version}")
    
    # Test with a simple operation
    data = [1, 2, 3, 4, 5]
    rdd = sc.parallelize(data)
    result = rdd.sum()
    print(f"✓ RDD sum: {result}")
    
    # Clean up
    spark.stop()
    print("✓ Test completed successfully")
    
except Exception as e:
    print(f"✗ Failed: {e}")
    import traceback
    traceback.print_exc()