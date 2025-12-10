import pyspark
from pyspark.sql import SparkSession

print("=== Alternative Spark Initialization Test ===")
print(f"PySpark version: {pyspark.__version__}")

# Try different initialization approaches
initialization_methods = [
    {
        "name": "Minimal Config",
        "config": {
            "appName": "Test1",
            "master": "local[1]"
        }
    },
    {
        "name": "With Driver Settings",
        "config": {
            "appName": "Test2",
            "master": "local[1]",
            "spark.driver.host": "localhost",
            "spark.driver.bindAddress": "127.0.0.1"
        }
    },
    {
        "name": "Disabled Adaptive Query Execution",
        "config": {
            "appName": "Test3",
            "master": "local[1]",
            "spark.sql.adaptive.enabled": "false",
            "spark.sql.adaptive.coalescePartitions.enabled": "false"
        }
    }
]

for method in initialization_methods:
    print(f"\n--- Testing: {method['name']} ---")
    try:
        builder = SparkSession.builder.appName(method['config']['appName'])
        
        if 'master' in method['config']:
            builder = builder.master(method['config']['master'])
            
        # Apply other configurations
        for key, value in method['config'].items():
            if key not in ['appName', 'master']:
                builder = builder.config(key, value)
        
        spark = builder.getOrCreate()
        print(f"✓ Success! Spark Version: {spark.version}")
        
        # Test basic functionality
        data = [("Test", 1)]
        df = spark.createDataFrame(data, ["Name", "ID"])
        count = df.count()
        print(f"✓ Basic operation successful: {count} rows")
        
        spark.stop()
        print("✓ Session stopped successfully")
        
    except Exception as e:
        print(f"✗ Failed: {e}")

print("\n=== Test Complete ===")