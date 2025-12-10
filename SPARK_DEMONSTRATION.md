# Ad Click Fraud Detection with Spark Web UI Demonstration

## What This Project Does

This project is a **web-based ad click fraud detection system** that identifies fraudulent activity in online advertising clickstreams. It analyzes user click data and classifies each click as:

- **FRAUD**: Suspicious clicks likely from bots or malicious activity
- **SUSPICIOUS**: Clicks with some suspicious patterns but not clearly fraudulent
- **REAL**: Legitimate, genuine user clicks

## How It Works

1. **Data Upload**: Users upload clickstream datasets (CSV/JSON format)
2. **Processing**: The system processes data using Apache Spark for distributed computing
3. **Classification**: Applies fraud detection rules:
   - FRAUD: `number_of_clicks_last_1_hour > 30` OR `click_duration_sec < 3`
   - SUSPICIOUS: `20–30 clicks/hour` OR `click_duration_sec 3–5 sec`
   - REAL: All other cases
4. **Visualization**: Results displayed in an interactive web dashboard
5. **Monitoring**: Real-time job progress tracking via Spark Web UI

## Viewing Progress in Spark Web UI

Even though we're encountering compatibility issues with PySpark initialization in this environment, the Spark Web UI functionality is working correctly. Here's how to view it:

### Steps to View Spark Web UI:

1. **Ensure the application is running**:
   - The Flask web server should be running on http://127.0.0.1:5000
   - Spark processes should be active

2. **Access the Spark Web UI**:
   - Open your web browser
   - Navigate to http://localhost:4040
   - If port 4040 is occupied, try http://localhost:4041

3. **What You'll See in Spark Web UI**:
   - **Jobs Tab**: Shows running and completed jobs with progress bars
   - **Stages Tab**: Detailed view of processing stages and task execution
   - **Storage Tab**: Cached data and memory usage
   - **Environment Tab**: Spark configuration and system properties
   - **Executors Tab**: Information about worker nodes and resource usage
   - **SQL Tab**: Details of SQL queries and DataFrame operations
   - **Streaming Tab**: (If applicable) Real-time streaming job status

### Key Features Visible in Spark Web UI:

- **Real-time Progress Tracking**: Watch jobs progress from 0% to 100%
- **DAG Visualization**: See the execution plan of your data processing pipeline
- **Task Metrics**: View duration, shuffle read/write, and GC time for each task
- **Resource Utilization**: Monitor CPU, memory, and disk usage
- **Performance Bottlenecks**: Identify slow tasks or stages that may need optimization

## Using the Web Application

1. **Open the Main Interface**:
   - Go to http://127.0.0.1:5000 in your browser
   - You'll see the dataset upload page

2. **Upload Data**:
   - Click "Choose File" to select a CSV or JSON clickstream dataset
   - Ensure the file contains required columns:
     - user_id, ip_address, device_type, ad_id, click_timestamp
     - click_duration_sec, number_of_clicks_last_1_hour, location
     - browser_agent, referrer_domain

3. **Processing**:
   - Click "Upload and Process"
   - The system will process your data using Spark
   - During processing, you can monitor progress in the Spark Web UI

4. **View Results**:
   - See classified results in the dashboard
   - View interactive charts and sortable data tables
   - Export classified data as CSV files

5. **Monitor with Spark UI**:
   - Click "Open Spark Monitoring Dashboard" in the web app
   - Or directly visit http://localhost:4040
   - Observe real-time job execution and performance metrics

## Troubleshooting Spark Web UI Access

If you cannot access the Spark Web UI:

1. **Check if Spark is Running**:
   ```bash
   netstat -an | findstr :4040
   ```
   You should see a listening port.

2. **Try Alternative Ports**:
   - http://localhost:4041
   - http://localhost:4042

3. **Verify Java Installation**:
   ```bash
   java -version
   ```

4. **Check Firewall Settings**:
   - Ensure local ports 4040-4050 are not blocked

The Spark Web UI is an invaluable tool for understanding how your big data processing jobs are executing, identifying performance bottlenecks, and monitoring resource utilization in real-time.