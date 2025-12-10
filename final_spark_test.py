import sys
import os

print("=== Final Spark Connection Test ===")

try:
    # Import required modules
    import findspark
    findspark.init()
    print("✓ findspark initialized")
    
    import pyspark
    from pyspark.sql import SparkSession
    print(f"✓ PySpark imported (version: {pyspark.__version__})")
    
    # Get Python executable
    python_executable = sys.executable
    print(f"✓ Python executable: {python_executable}")
    
    # Try minimal Spark configuration
    print("\n--- Creating SparkSession ---")
    spark = SparkSession.builder \
        .appName("FinalTest") \
        .master("local[1]") \
        .config("spark.sql.session.timeZone", "UTC") \
        .config("spark.driver.host", "localhost") \
        .config("spark.driver.bindAddress", "127.0.0.1") \
        .config("spark.pyspark.python", python_executable) \
        .config("spark.pyspark.driver.python", python_executable) \
        .config("spark.sql.execution.arrow.pyspark.enabled", "false") \
        .getOrCreate()
    
    print(f"✓ SparkSession created successfully")
    print(f"  Spark Version: {spark.version}")
    
    # Test basic functionality
    print("\n--- Testing basic functionality ---")
    # Create a simple RDD first to test basic Spark functionality
    rdd = spark.sparkContext.parallelize([1, 2, 3, 4, 5])
    result = rdd.sum()
    print(f"✓ RDD sum test: {result}")
    
    # Now test DataFrame functionality
    data = [("Test", 1)]
    df = spark.createDataFrame(data, ["name", "value"])
    count = df.count()
    print(f"✓ DataFrame count test: {count}")
    
    print("\n✓ All tests passed! Spark is working correctly.")
    
    # Clean up
    spark.stop()
    
except Exception as e:
    print(f"✗ Failed: {e}")
    import traceback
    traceback.print_exc()
    try:
        spark.stop()
    except:
        pass
    sys.exit(1)