"""
Spark Processing Demonstration
=============================

This script demonstrates Spark processing with visible jobs that will appear in the Spark Web UI.
"""

import os
import sys

# Set environment variables for PySpark compatibility
os.environ['PYSPARK_PYTHON'] = sys.executable
os.environ['PYSPARK_DRIVER_PYTHON'] = sys.executable

def demonstrate_spark_processing():
    """Demonstrate Spark processing with visible jobs"""
    print("=== Spark Processing Demonstration ===")
    
    try:
        # Import PySpark
        from pyspark.sql import SparkSession
        from pyspark.sql.functions import col, when, count, desc
        import time
        
        print("✓ PySpark imported successfully")
        
        # Create SparkSession
        print("\n--- Creating SparkSession ---")
        spark = SparkSession.builder \
            .appName("SparkProcessingDemo") \
            .master("local[2]") \
            .config("spark.sql.session.timeZone", "UTC") \
            .config("spark.ui.port", "4040") \
            .config("spark.driver.host", "localhost") \
            .config("spark.driver.bindAddress", "127.0.0.1") \
            .config("spark.sql.execution.arrow.pyspark.enabled", "false") \
            .getOrCreate()
        
        print(f"✓ SparkSession created successfully")
        print(f"  Spark Version: {spark.version}")
        print(f"  Spark Web UI should be accessible at: http://localhost:4040")
        
        # Create sample data
        print("\n--- Creating Sample Data ---")
        sample_data = []
        for i in range(10000):
            sample_data.append({
                'user_id': f'user_{i}',
                'ip_address': f'192.168.1.{i % 255}',
                'device_type': 'Mobile' if i % 3 == 0 else 'Desktop' if i % 3 == 1 else 'Tablet',
                'ad_id': f'ad_{i % 100}',
                'click_timestamp': f'2025-12-02 10:{i % 60:02d}:{(i % 60) * 10:02d}',
                'click_duration_sec': i % 10,
                'number_of_clicks_last_1_hour': i % 50,
                'location': f'Location_{i % 50}',
                'browser_agent': 'Chrome' if i % 2 == 0 else 'Firefox',
                'referrer_domain': f'referrer{i % 10}.com'
            })
        
        # Create DataFrame
        print("✓ Creating DataFrame...")
        df = spark.createDataFrame(sample_data)
        
        # Cache the DataFrame
        df.cache()
        
        print(f"✓ DataFrame created with {df.count()} records")
        
        # Simulate processing delays to make jobs visible
        print("\n--- Processing Data ---")
        time.sleep(2)
        
        # Apply fraud detection logic
        print("✓ Applying fraud detection logic...")
        fraud_df = df.withColumn(
            "fraud_label",
            when((col("number_of_clicks_last_1_hour") > 30) | (col("click_duration_sec") < 3), "FRAUD")
            .when(((col("number_of_clicks_last_1_hour") >= 20) & (col("number_of_clicks_last_1_hour") <= 30)) |
                  ((col("click_duration_sec") >= 3) & (col("click_duration_sec") <= 5)), "SUSPICIOUS")
            .otherwise("REAL")
        )
        
        time.sleep(1)
        
        # Count records by fraud label
        print("✓ Counting records by fraud label...")
        label_counts = fraud_df.groupBy("fraud_label").count().collect()
        
        time.sleep(1)
        
        # Show results
        print("\n--- Results ---")
        for row in label_counts:
            print(f"  {row['fraud_label']}: {row['count']} records")
        
        time.sleep(1)
        
        # Get top flagged IPs
        print("✓ Getting top flagged IPs...")
        top_ips = fraud_df.filter(col("fraud_label") == "FRAUD") \
                   .groupBy("ip_address") \
                   .agg(count("*").alias("fraud_count")) \
                   .orderBy(desc("fraud_count")) \
                   .limit(10) \
                   .collect()
        
        time.sleep(1)
        
        print("\n--- Top Flagged IPs ---")
        for row in top_ips:
            print(f"  {row['ip_address']}: {row['fraud_count']} fraud clicks")
        
        # Clean up
        spark.stop()
        print("\n✓ Spark processing demonstration completed successfully!")
        print("\nTo view the Spark Web UI:")
        print("1. Make sure this script is still running")
        print("2. Open your browser and go to: http://localhost:4040")
        print("3. You should see jobs, stages, and storage information")
        
    except Exception as e:
        print(f"✗ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    demonstrate_spark_processing()