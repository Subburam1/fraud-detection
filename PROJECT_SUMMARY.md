# Web-Based Ad Click Fraud Detection using PySpark - Project Summary

## Project Overview

This project implements a complete web-based ad click fraud detection system using PySpark for big data processing. The application allows users to upload clickstream datasets, processes them using PySpark, classifies clicks as REAL, SUSPICIOUS, or FRAUD, and displays results through an interactive web interface.

## Key Features Implemented

### 1. Dataset Upload and Validation
- Support for CSV and JSON file formats
- Validation of required columns in uploaded datasets
- Secure file handling with automatic timestamp-based naming

### 2. PySpark Processing Engine
- Efficient processing of large clickstream datasets
- Rule-based fraud classification logic:
  - **FRAUD**: `number_of_clicks_last_1_hour > 30` OR `click_duration_sec < 3`
  - **SUSPICIOUS**: `20–30 clicks/hour` OR `click_duration_sec 3–5 sec`
  - **REAL**: All other cases
- Data caching for improved performance
- Storage of processed results in Parquet format

### 3. Interactive Web Interface
- Modern, responsive UI built with Bootstrap 5
- Animated components with hover effects and transitions
- Real-time processing indicator during dataset analysis
- Tabbed interface for viewing different classification results

### 4. Data Visualization
- Bar chart showing distribution of REAL, SUSPICIOUS, and FRAUD clicks
- Top flagged IP addresses visualization
- Device type distribution for fraudulent activities
- Sortable and searchable data tables

### 5. Spark Web UI Integration
- Direct access to Spark's monitoring dashboard at `http://localhost:4040`
- Real-time job monitoring and performance metrics

### 6. Data Export Functionality
- Export classified data as CSV files:
  - Fraud users (`fraud_users.csv`)
  - Suspicious users (`suspicious_users.csv`)
  - Real users (`real_users.csv`)

## Technical Architecture

### Backend
- **Flask**: Web framework for handling HTTP requests
- **PySpark**: Big data processing engine for fraud detection
- **Pandas**: Data manipulation and conversion utilities
- **Waitress**: Production-grade WSGI server (configured for development)

### Frontend
- **Bootstrap 5**: Responsive UI framework
- **Chart.js**: Interactive data visualization
- **DataTables**: Advanced table functionality
- **jQuery**: DOM manipulation and AJAX handling
- **Font Awesome**: Iconography

### Data Processing
- **Apache Spark**: Distributed computing engine
- **Parquet**: Efficient columnar storage format
- **Window Functions**: Advanced analytics capabilities

## Project Structure

```
ad-fraud-detection/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── README.md             # Project documentation
├── PROJECT_SUMMARY.md    # Project summary
├── generate_sample_data.py # Sample data generator
├── backend/
│   ├── __init__.py
│   └── fraud_detector.py # PySpark fraud detection logic
├── templates/
│   ├── base.html         # Base template
│   ├── index.html        # Upload page
│   └── results.html      # Results dashboard
├── static/
│   ├── css/
│   │   └── style.css     # Custom styles
│   └── js/
│       └── main.js       # Client-side JavaScript
├── uploads/              # Uploaded datasets (created automatically)
├── processed/            # Processed results (created automatically)
├── sample_data.csv       # Sample dataset
└── sample_data.json      # Sample dataset
```

## How to Use

1. **Installation**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Start the Application**:
   ```bash
   python app.py
   ```

3. **Access the Web Interface**:
   Open your browser and navigate to `http://localhost:5000`

4. **Upload Dataset**:
   - Click "Choose File" to select a CSV or JSON clickstream dataset
   - Ensure the file contains all required columns
   - Click "Upload and Process"

5. **View Results**:
   - Analyze the fraud detection results in the dashboard
   - Explore visualizations and data tables
   - Export classified data as needed

6. **Monitor Spark Jobs**:
   - Click "Open Spark Monitoring Dashboard" to access Spark UI
   - View job progress, DAG visualization, and performance metrics

## Fraud Detection Logic

The system applies the following business rules to classify clicks:

| Condition | Label |
|-----------|-------|
| `number_of_clicks_last_1_hour > 30` OR `click_duration_sec < 3` | FRAUD |
| `20–30 clicks/hour` OR `click_duration_sec 3–5 sec` | SUSPICIOUS |
| Otherwise | REAL |

## Required Dataset Columns

Uploaded datasets must contain the following columns:
- `user_id`: Unique identifier for the user
- `ip_address`: IP address of the click
- `device_type`: Type of device (Mobile, Desktop, Tablet)
- `ad_id`: Identifier for the advertisement
- `click_timestamp`: Timestamp of the click event
- `click_duration_sec`: Duration of the click in seconds
- `number_of_clicks_last_1_hour`: Number of clicks in the last hour
- `location`: Geographic location of the user
- `browser_agent`: Browser information
- `referrer_domain`: Referring domain

## Future Enhancements

1. **Machine Learning Models**: Integrate Spark MLlib for advanced anomaly detection
2. **Real-time Processing**: Implement streaming data processing with Spark Streaming
3. **Enhanced Security**: Add user authentication and authorization
4. **Database Integration**: Store results in a persistent database
5. **Advanced Analytics**: Add more sophisticated fraud detection algorithms
6. **Multi-language Support**: Internationalization for global users

## Technologies Used

- **Backend**: Python, Flask, PySpark, Pandas
- **Frontend**: HTML5, CSS3, JavaScript, Bootstrap 5, Chart.js, DataTables
- **Big Data**: Apache Spark, Parquet
- **Deployment**: Waitress WSGI server

## Conclusion

This project successfully demonstrates a complete end-to-end solution for ad click fraud detection using modern web technologies and big data processing frameworks. The system is scalable, efficient, and provides actionable insights through intuitive visualizations and comprehensive reporting capabilities.