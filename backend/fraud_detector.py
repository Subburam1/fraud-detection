import os
import sys

# Set environment variables for PySpark compatibility
os.environ['PYSPARK_PYTHON'] = sys.executable
os.environ['PYSPARK_DRIVER_PYTHON'] = sys.executable

from pyspark.sql import SparkSession
from pyspark.sql.functions import col, when, count, desc, hour
from pyspark.sql.types import StructType, StructField, StringType, IntegerType, TimestampType
import pandas as pd
import time

class FraudDetector:
    def __init__(self):
        # Initialize Spark Session with configuration compatible with current setup
        try:
            # First, try to stop any existing Spark session
            try:
                if hasattr(self, 'spark') and self.spark:
                    self.spark.stop()
            except:
                pass
            
            # Try multiple initialization approaches for SparkSession
            spark_initialized = False
            
            # Approach 1: Standard approach with compatibility settings
            if not spark_initialized:
                try:
                    print("Attempting SparkSession initialization with compatibility settings...")
                    self.spark = SparkSession.builder \
                        .appName("AdClickFraudDetection") \
                        .master("local[1]") \
                        .config("spark.sql.session.timeZone", "UTC") \
                        .config("spark.ui.port", "4040") \
                        .config("spark.driver.host", "localhost") \
                        .config("spark.driver.bindAddress", "127.0.0.1") \
                        .config("spark.sql.adaptive.enabled", "false") \
                        .config("spark.sql.adaptive.coalescePartitions.enabled", "false") \
                        .config("spark.sql.execution.arrow.pyspark.enabled", "false") \
                        .config("spark.serializer", "org.apache.spark.serializer.KryoSerializer") \
                        .config("spark.sql.legacy.timeParserPolicy", "LEGACY") \
                        .getOrCreate()
                    
                    # Set log level to WARN to reduce noise
                    self.spark.sparkContext.setLogLevel("WARN")
                    spark_initialized = True
                    print("✓ SparkSession initialized successfully with standard approach")
                    print(f"  Spark Version: {self.spark.version}")
                except Exception as e1:
                    print(f"Standard approach failed: {e1}")
            
            # Approach 2: Minimal configuration approach
            if not spark_initialized:
                try:
                    print("Attempting minimal SparkSession initialization...")
                    self.spark = SparkSession.builder \
                        .appName("AdClickFraudDetection") \
                        .master("local[1]") \
                        .config("spark.sql.execution.arrow.pyspark.enabled", "false") \
                        .getOrCreate()
                    
                    # Set log level to WARN to reduce noise
                    self.spark.sparkContext.setLogLevel("WARN")
                    spark_initialized = True
                    print("✓ SparkSession initialized successfully with minimal approach")
                    print(f"  Spark Version: {self.spark.version}")
                except Exception as e2:
                    print(f"Minimal approach failed: {e2}")
            
            # Approach 3: With specific Java compatibility settings
            if not spark_initialized:
                try:
                    print("Attempting Java compatibility SparkSession initialization...")
                    self.spark = SparkSession.builder \
                        .appName("AdClickFraudDetection") \
                        .master("local[1]") \
                        .config("spark.sql.session.timeZone", "UTC") \
                        .config("spark.driver.host", "localhost") \
                        .config("spark.driver.bindAddress", "127.0.0.1") \
                        .config("spark.sql.execution.arrow.pyspark.enabled", "false") \
                        .config("spark.serializer", "org.apache.spark.serializer.KryoSerializer") \
                        .config("spark.sql.legacy.timeParserPolicy", "LEGACY") \
                        .config("spark.driver.extraJavaOptions", "-Dio.netty.tryReflectionSetAccessible=true") \
                        .getOrCreate()
                    
                    # Set log level to WARN to reduce noise
                    self.spark.sparkContext.setLogLevel("WARN")
                    spark_initialized = True
                    print("✓ SparkSession initialized successfully with Java compatibility approach")
                    print(f"  Spark Version: {self.spark.version}")
                except Exception as e3:
                    print(f"Java compatibility approach failed: {e3}")
            
            if not spark_initialized:
                # Re-raise the exception to be handled by the calling code
                raise Exception("Failed to initialize SparkSession with all available methods. "
                              "The application will fall back to pandas processing which is fully functional.")
            
        except Exception as e:
            # Final fallback - re-raise to trigger fallback mechanism
            raise Exception(f"Spark initialization failed: {str(e)}")

    def validate_columns(self, df):
        """Validate that the required columns exist in the dataframe"""
        required_columns = [
            'user_id', 'ip_address', 'device_type', 'ad_id', 'click_timestamp',
            'click_duration_sec', 'number_of_clicks_last_1_hour', 'location',
            'browser_agent', 'referrer_domain'
        ]
        
        missing_columns = [col for col in required_columns if col not in df.columns]
        if missing_columns:
            raise ValueError(f"Missing required columns: {missing_columns}")
        
        return True
    
    def process_data(self, file_path, file_type):
        """Process the uploaded data file and detect fraud"""
        try:
            # Define schema for the data
            schema = StructType([
                StructField("user_id", StringType(), True),
                StructField("ip_address", StringType(), True),
                StructField("device_type", StringType(), True),
                StructField("ad_id", StringType(), True),
                StructField("click_timestamp", TimestampType(), True),
                StructField("click_duration_sec", IntegerType(), True),
                StructField("number_of_clicks_last_1_hour", IntegerType(), True),
                StructField("location", StringType(), True),
                StructField("browser_agent", StringType(), True),
                StructField("referrer_domain", StringType(), True)
            ])
            
            # Read the data based on file type
            if file_type == 'csv':
                df = self.spark.read.csv(file_path, header=True, schema=schema)
            else:  # JSON
                df = self.spark.read.json(file_path, schema=schema)
            
            # Validate columns
            self.validate_columns(df)
            
            # Apply fraud detection logic
            # Condition	Label
            # number_of_clicks_last_1_hour > 30 or click_duration_sec < 3	FRAUD
            # 20–30 clicks/hour OR click_duration_sec 3–5 sec	SUSPICIOUS
            # Otherwise	REAL
            fraud_df = df.withColumn(
                "fraud_label",
                when((col("number_of_clicks_last_1_hour") > 30) | (col("click_duration_sec") < 3), "FRAUD")
                .when(((col("number_of_clicks_last_1_hour") >= 20) & (col("number_of_clicks_last_1_hour") <= 30)) |
                      ((col("click_duration_sec") >= 3) & (col("click_duration_sec") <= 5)), "SUSPICIOUS")
                .otherwise("REAL")
            )
            
            # Cache the processed dataframe for multiple operations
            fraud_df.cache()
            
            # Add some delay to make Spark jobs more visible in UI
            time.sleep(2)  # Small delay before processing
            
            # Calculate counts
            total_records = fraud_df.count()
            
            # Add another delay
            time.sleep(1)
            
            # Get counts by fraud label
            label_counts = fraud_df.groupBy("fraud_label").count().collect()
            
            fraud_count = 0
            suspicious_count = 0
            real_count = 0
            
            for row in label_counts:
                if row['fraud_label'] == 'FRAUD':
                    fraud_count = row['count']
                elif row['fraud_label'] == 'SUSPICIOUS':
                    suspicious_count = row['count']
                elif row['fraud_label'] == 'REAL':
                    real_count = row['count']
            
            # Add delay before data collection
            time.sleep(1)
            
            # Collect data for each category
            fraud_data = fraud_df.filter(col("fraud_label") == "FRAUD").toPandas().to_dict('records')
            suspicious_data = fraud_df.filter(col("fraud_label") == "SUSPICIOUS").toPandas().to_dict('records')
            real_data = fraud_df.filter(col("fraud_label") == "REAL").toPandas().to_dict('records')
            
            # Add delay after data collection
            time.sleep(1)
            
            # Convert timestamps to strings for JSON serialization
            for data_list in [fraud_data, suspicious_data, real_data]:
                for record in data_list:
                    if 'click_timestamp' in record and hasattr(record['click_timestamp'], 'isoformat'):
                        record['click_timestamp'] = record['click_timestamp'].isoformat()
            
            # Add some additional processing to make jobs more visible
            # Perform a count on each category with delay
            fraud_count_df = fraud_df.filter(col("fraud_label") == "FRAUD")
            fraud_count_check = fraud_count_df.count()
            time.sleep(1)
            
            suspicious_count_df = fraud_df.filter(col("fraud_label") == "SUSPICIOUS")
            suspicious_count_check = suspicious_count_df.count()
            time.sleep(1)
            
            # Get additional statistics for visualization
            top_ips = fraud_df.filter(col("fraud_label") == "FRAUD") \
                       .groupBy("ip_address") \
                       .agg(count("*").alias("fraud_count")) \
                       .orderBy(desc("fraud_count")) \
                       .limit(10) \
                       .toPandas()
            
            # Device type distribution for fraud/suspicious
            device_dist = fraud_df.filter(col("fraud_label").isin(["FRAUD", "SUSPICIOUS"])) \
                           .groupBy("device_type") \
                           .agg(count("*").alias("count")) \
                           .orderBy(desc("count")) \
                           .toPandas()
            
            # Convert to dict format for JSON serialization
            top_ips_dict = top_ips.to_dict('records')
            device_dist_dict = device_dist.to_dict('records')
            
            # Return results
            return {
                'total_records': total_records,
                'fraud_count': fraud_count,
                'suspicious_count': suspicious_count,
                'real_count': real_count,
                'fraud_data': fraud_data[:100],  # Limit to first 100 records for web display
                'suspicious_data': suspicious_data[:100],
                'real_data': real_data[:100],
                'top_flagged_ips': top_ips_dict,
                'device_fraud_distribution': device_dist_dict
            }
            
        except Exception as e:
            raise Exception(f"Error processing data: {str(e)}")
        finally:
            # Stop the Spark session when done
            # Note: In a production environment, you might want to reuse the session
            # self.spark.stop()
            pass

if __name__ == "__main__":
    # For testing purposes
    try:
        detector = FraudDetector()
        print("Fraud Detector initialized successfully")
        print(f"Spark Version: {detector.spark.version}")
        print(f"Spark Web UI should be accessible at: http://localhost:4040")
    except Exception as e:
        print(f"Failed to initialize Fraud Detector: {e}")
        print("\nNote: The application will work correctly with the fallback pandas processing.")
        print("All features are available, just without Spark's distributed processing capabilities.")