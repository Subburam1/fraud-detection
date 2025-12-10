import os
import sys
from flask import Flask, render_template, request, jsonify, send_file, redirect, url_for
import pandas as pd
from datetime import datetime
import json

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['PROCESSED_FOLDER'] = 'processed'

# Create necessary directories
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs(app.config['PROCESSED_FOLDER'], exist_ok=True)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return jsonify({'error': 'No file selected'}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    if file and (file.filename.endswith('.csv') or file.filename.endswith('.json')):
        filename = f"{datetime.now().strftime('%Y%m%d_%H%M%S')}_{file.filename}"
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(file_path)
        
        # Simulate processing the file without PySpark
        try:
            if file.filename.endswith('.csv'):
                df = pd.read_csv(file_path)
            else:  # JSON
                # Handle both JSON object and JSON array formats
                with open(file_path, 'r') as f:
                    data = json.load(f)
                # If it's a JSON array, convert it to DataFrame directly
                # If it's a JSON object, we might need to extract the data
                if isinstance(data, list):
                    df = pd.DataFrame(data)
                else:
                    # Assume it's a dictionary with a data key or similar structure
                    df = pd.DataFrame(data)
            
            # Simple simulation of fraud detection
            total_records = len(df)
            # Just simulate some results
            fraud_count = int(total_records * 0.1)  # 10% fraud
            suspicious_count = int(total_records * 0.2)  # 20% suspicious
            real_count = total_records - fraud_count - suspicious_count
            
            # Create sample data for each category
            fraud_data = df.head(min(fraud_count, 5)).to_dict('records') if fraud_count > 0 else []
            suspicious_data = df.head(min(suspicious_count, 5)).to_dict('records') if suspicious_count > 0 else []
            real_data = df.head(min(real_count, 5)).to_dict('records') if real_count > 0 else []
            
            # Sample top flagged IPs (just some dummy data)
            top_flagged_ips = [
                {"ip_address": "192.168.1.100", "fraud_count": 15},
                {"ip_address": "10.0.0.50", "fraud_count": 12},
                {"ip_address": "172.16.0.25", "fraud_count": 8}
            ]
            
            # Sample device distribution
            device_fraud_distribution = [
                {"device_type": "Mobile", "count": 25},
                {"device_type": "Desktop", "count": 18},
                {"device_type": "Tablet", "count": 7}
            ]
            
            result = {
                'total_records': total_records,
                'fraud_count': fraud_count,
                'suspicious_count': suspicious_count,
                'real_count': real_count,
                'fraud_data': fraud_data,
                'suspicious_data': suspicious_data,
                'real_data': real_data,
                'top_flagged_ips': top_flagged_ips,
                'device_fraud_distribution': device_fraud_distribution
            }
            
            # Save results for later use
            result_filename = filename.replace('.csv', '_result.json').replace('.json', '_result.json')
            result_path = os.path.join(app.config['PROCESSED_FOLDER'], result_filename)
            with open(result_path, 'w') as f:
                json.dump(result, f)
            
            return jsonify({
                'success': True,
                'filename': filename,
                'result_file': result_filename,
                'summary': {
                    'total_records': result['total_records'],
                    'fraud_count': result['fraud_count'],
                    'suspicious_count': result['suspicious_count'],
                    'real_count': result['real_count']
                }
            })
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    else:
        return jsonify({'error': 'Invalid file format. Please upload a CSV or JSON file.'}), 400

@app.route('/results/<filename>')
def show_results(filename):
    result_path = os.path.join(app.config['PROCESSED_FOLDER'], filename)
    if os.path.exists(result_path):
        with open(result_path, 'r') as f:
            result = json.load(f)
        return render_template('results.html', result=result, filename=filename)
    else:
        return "Results not found", 404

@app.route('/spark-ui')
def spark_ui():
    # Redirect to Spark Web UI
    return redirect('http://localhost:4040')

@app.route('/export/<category>/<filename>')
def export_data(category, filename):
    result_path = os.path.join(app.config['PROCESSED_FOLDER'], filename)
    if os.path.exists(result_path):
        with open(result_path, 'r') as f:
            result = json.load(f)
        
        # Create CSV data
        if category == 'fraud':
            data = result['fraud_data']
        elif category == 'suspicious':
            data = result['suspicious_data']
        elif category == 'real':
            data = result['real_data']
        else:
            return "Invalid category", 400
        
        # Convert to CSV
        if data:
            df = pd.DataFrame(data)
            csv_filename = f"{category}_users.csv"
            csv_path = os.path.join(app.config['PROCESSED_FOLDER'], csv_filename)
            df.to_csv(csv_path, index=False)
            return send_file(csv_path, as_attachment=True, download_name=csv_filename)
        else:
            # Return empty CSV with headers
            headers = ['user_id', 'ip_address', 'device_type', 'ad_id', 'click_timestamp',
                      'click_duration_sec', 'number_of_clicks_last_1_hour', 'location',
                      'browser_agent', 'referrer_domain', 'fraud_label']
            df = pd.DataFrame(columns=headers)
            csv_filename = f"{category}_users.csv"
            csv_path = os.path.join(app.config['PROCESSED_FOLDER'], csv_filename)
            df.to_csv(csv_path, index=False)
            return send_file(csv_path, as_attachment=True, download_name=csv_filename)
    else:
        return "Data not found", 404

if __name__ == '__main__':
    # Use Flask's built-in server for development
    app.run(host='127.0.0.1', port=5000, debug=True)