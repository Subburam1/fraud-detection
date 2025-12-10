# Spark Connection Fix Demo

This script demonstrates how to properly initialize Spark when compatibility issues are resolved.

```python
"""
Spark Connection Fix Demo
=========================

This script demonstrates the proper way to initialize Spark when compatibility issues are resolved.
"""

def demonstrate_proper_spark_initialization():
    """
    Demonstrates the proper way to initialize Spark with robust error handling.
    """
    try:
        # Import required modules
        from pyspark.sql import SparkSession
        from pyspark import SparkContext, SparkConf
        
        print("=== Proper Spark Initialization Demo ===")
        
        # Method 1: Standard approach with comprehensive configuration
        print("\n1. Trying standard SparkSession initialization...")
        spark = SparkSession.builder \
            .appName("AdClickFraudDetectionDemo") \
            .master("local[*]") \
            .config("spark.sql.session.timeZone", "UTC") \
            .config("spark.ui.port", "4040") \
            .config("spark.driver.host", "localhost") \
            .config("spark.driver.bindAddress", "127.0.0.1") \
            .config("spark.sql.adaptive.enabled", "false") \
            .config("spark.sql.adaptive.coalescePartitions.enabled", "false") \
            .config("spark.sql.execution.arrow.pyspark.enabled", "false") \
            .getOrCreate()
        
        print("✓ SparkSession created successfully!")
        print(f"  Spark Version: {spark.version}")
        print(f"  Spark App Name: {spark.conf.get('spark.app.name')}")
        
        # Test with a simple DataFrame
        print("\n2. Testing DataFrame operations...")
        data = [("Alice", 1), ("Bob", 2), ("Charlie", 3)]
        df = spark.createDataFrame(data, ["name", "value"])
        df.show()
        
        count = df.count()
        print(f"✓ DataFrame count: {count} rows")
        
        # Clean up
        spark.stop()
        print("\n✓ Spark session stopped successfully!")
        
    except Exception as e:
        print(f"✗ Failed to initialize Spark: {e}")
        
        # Method 2: Fallback approach with minimal configuration
        try:
            print("\n3. Trying minimal configuration approach...")
            spark = SparkSession.builder \
                .appName("AdClickFraudDetectionMinimal") \
                .master("local[1]") \
                .getOrCreate()
            
            print("✓ Minimal SparkSession created successfully!")
            
            # Test with a simple DataFrame
            data = [("Fallback", 1)]
            df = spark.createDataFrame(data, ["name", "value"])
            df.show()
            
            # Clean up
            spark.stop()
            print("✓ Minimal Spark session stopped successfully!")
            
        except Exception as e2:
            print(f"✗ Minimal configuration also failed: {e2}")
            print("\nRecommendation:")
            print("- Check PySpark and Java version compatibility")
            print("- Ensure JAVA_HOME is set correctly")
            print("- Consider using PySpark 3.3.x with Java 17")

if __name__ == "__main__":
    demonstrate_proper_spark_initialization()
```

## Environment Setup Recommendations

To fix the Spark connectivity issue, try these steps:

1. **Check Java Version Compatibility**:
   ```bash
   java -version
   ```

2. **Install Compatible PySpark Version**:
   ```bash
   pip uninstall pyspark
   pip install pyspark==3.3.0  # Known to work well with Java 17
   ```

3. **Set Environment Variables**:
   ```bash
   set PYSPARK_PYTHON=python
   set PYSPARK_DRIVER_PYTHON=python
   set JAVA_HOME="C:\Program Files\Java\jdk-17.0.15"  # Adjust path as needed
   ```

4. **Verify Installation**:
   ```bash
   python -c "import pyspark; print(pyspark.__version__)"
   ```

## When Spark Works Properly

When Spark connectivity is fixed, you'll see:
- No fallback warnings in the application logs
- Actual Spark processing instead of simulated results
- Full utilization of Spark's distributed computing capabilities
- Real-time monitoring in the Spark Web UI at http://localhost:4040

The fallback mechanism ensures the application remains functional regardless of Spark connectivity status.