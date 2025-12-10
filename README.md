# Web-Based Ad Click Fraud Detection using PySpark

This project implements a web-based ad click fraud detection system using PySpark for big data processing. The application allows users to upload clickstream datasets, processes them using PySpark, classifies clicks as REAL, SUSPICIOUS, or FRAUD, and displays results through an interactive web interface.

## Features

- **Dataset Upload**: Upload CSV or JSON clickstream datasets
- **PySpark Processing**: Process large datasets efficiently using Apache Spark
- **Fraud Detection**: Classify clicks based on behavioral patterns
- **Interactive Dashboard**: View results with charts and tables
- **Spark Web UI Integration**: Monitor processing jobs in real-time
- **Data Export**: Download classified results as CSV files

## Requirements

- Python 3.7+
- PySpark 3.4+
- Flask
- Pandas
- Plotly
- Waitress

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd ad-fraud-detection
   ```

2. Install required packages:
   ```bash
   pip install -r requirements.txt
   ```

3. Install Java (required for Spark):
   - Download and install Java 8 or higher
   - Set JAVA_HOME environment variable

## Usage

1. Start the application:
   ```bash
   python app.py
   ```

2. Open your browser and navigate to `http://localhost:5000`

3. Upload a clickstream dataset (CSV or JSON) with the required columns:
   - `user_id`
   - `ip_address`
   - `device_type`
   - `ad_id`
   - `click_timestamp`
   - `click_duration_sec`
   - `number_of_clicks_last_1_hour`
   - `location`
   - `browser_agent`
   - `referrer_domain`

4. View the fraud detection results in the dashboard

5. Access the Spark Web UI at `http://localhost:4040` to monitor processing jobs

## Fraud Detection Logic

The system classifies clicks based on these rules:

| Condition | Label |
|-----------|-------|
| `number_of_clicks_last_1_hour > 30` OR `click_duration_sec < 3` | FRAUD |
| `20–30 clicks/hour` OR `click_duration_sec 3–5 sec` | SUSPICIOUS |
| Otherwise | REAL |

## Project Structure

```
ad-fraud-detection/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── README.md             # Project documentation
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
└── processed/            # Processed results (created automatically)
```

## Exporting Results

The application allows you to export classified data:
- Fraud users (`fraud_users.csv`)
- Suspicious users (`suspicious_users.csv`)
- Real users (`real_users.csv`)

## Technologies Used

- **Backend**: Flask, PySpark, Pandas
- **Frontend**: Bootstrap 5, Chart.js, DataTables
- **Processing**: Apache Spark (via PySpark)
- **Deployment**: Waitress WSGI server

## License

This project is licensed under the MIT License - see the LICENSE file for details.