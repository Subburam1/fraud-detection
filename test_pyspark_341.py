import os
import sys

# Set environment variables for PySpark
os.environ['PYSPARK_PYTHON'] = sys.executable
os.environ['PYSPARK_DRIVER_PYTHON'] = sys.executable

print("=== Testing PySpark 3.4.1 Compatibility ===")

try:
    import pyspark
    from pyspark.sql import SparkSession
    print(f"✓ PySpark imported successfully (version: {pyspark.__version__})")
    
    # Test different initialization approaches for PySpark 3.4.1
    print("\n--- Testing SparkSession initialization ---")
    
    # Approach 1: Standard initialization
    try:
        print("1. Trying standard initialization...")
        spark = SparkSession.builder \
            .appName("CompatibilityTest") \
            .master("local[1]") \
            .config("spark.sql.session.timeZone", "UTC") \
            .config("spark.driver.host", "localhost") \
            .config("spark.driver.bindAddress", "127.0.0.1") \
            .getOrCreate()
        
        print(f"✓ Standard initialization successful")
        print(f"  Spark Version: {spark.version}")
        
        # Test basic functionality
        data = [("Test", 1)]
        df = spark.createDataFrame(data, ["name", "value"])
        count = df.count()
        print(f"✓ Basic DataFrame operation successful: {count} rows")
        
        spark.stop()
        
    except Exception as e1:
        print(f"✗ Standard initialization failed: {e1}")
        
        # Approach 2: Minimal initialization
        try:
            print("\n2. Trying minimal initialization...")
            spark = SparkSession.builder \
                .appName("MinimalTest") \
                .master("local[1]") \
                .getOrCreate()
            
            print(f"✓ Minimal initialization successful")
            print(f"  Spark Version: {spark.version}")
            
            # Test basic functionality
            data = [("Test", 1)]
            df = spark.createDataFrame(data, ["name", "value"])
            count = df.count()
            print(f"✓ Basic DataFrame operation successful: {count} rows")
            
            spark.stop()
            
        except Exception as e2:
            print(f"✗ Minimal initialization failed: {e2}")
            
            # Approach 3: With specific PySpark configurations
            try:
                print("\n3. Trying with PySpark-specific configurations...")
                spark = SparkSession.builder \
                    .appName("ConfigTest") \
                    .master("local[1]") \
                    .config("spark.sql.execution.arrow.pyspark.enabled", "false") \
                    .config("spark.serializer", "org.apache.spark.serializer.KryoSerializer") \
                    .getOrCreate()
                
                print(f"✓ Config-based initialization successful")
                print(f"  Spark Version: {spark.version}")
                
                # Test basic functionality
                data = [("Test", 1)]
                df = spark.createDataFrame(data, ["name", "value"])
                count = df.count()
                print(f"✓ Basic DataFrame operation successful: {count} rows")
                
                spark.stop()
                
            except Exception as e3:
                print(f"✗ Config-based initialization failed: {e3}")
                print("\nAll initialization approaches failed. This is likely due to Java compatibility issues.")
                sys.exit(1)
    
    print("\n✓ PySpark 3.4.1 is working correctly!")
    
except Exception as e:
    print(f"✗ Failed to import or initialize PySpark: {e}")
    sys.exit(1)