📡 Dynamic IMU Data Dashboard

A real-time, modular dashboard for visualizing and analyzing IMU (Inertial Measurement Unit) sensor data stored in a PostgreSQL database. The application is built using Streamlit and provides dynamic visualization, anomaly detection, and data exploration features.

🚀 Features
📊 Dynamic Data Visualization
Automatically detects numeric columns
Interactive time-series plots
3D visualization for multi-axis data
⚙️ Modular Architecture
Clean separation of concerns (DB, preprocessing, visualization, anomaly detection)
🔄 Real-Time Updates
Auto-refresh with adjustable interval
📈 Live Metrics
Displays latest sensor values
Calculates data rate (points per second)
⚠️ Anomaly Detection
Statistical detection using mean and standard deviation
Highlights abnormal sensor behavior
📥 Data Export
Download processed data as CSV
🏗️ Project Structure
imu_project/
│
├── app.py              # Main Streamlit application
├── db.py               # Database connection logic
├── data_loader.py      # Data fetching from PostgreSQL
├── preprocess.py       # Data preprocessing & column detection
├── visualization.py    # Plotting functions
├── anomaly.py          # Anomaly detection logic
🧰 Tech Stack
Frontend: Streamlit
Database: PostgreSQL
Backend: Python
Visualization: Plotly
Data Processing: Pandas
⚙️ Setup Instructions
1. Clone the Repository
git clone <your-repo-url>
cd imu_project
2. Create Virtual Environment
python -m venv env
source env/bin/activate   # Linux/Mac
env\Scripts\activate      # Windows
3. Install Dependencies
pip install -r requirements.txt
4. Configure Database

Update db.py with your PostgreSQL credentials:

dbname="imu"
user="postgres"
password="your_password"
host="localhost"
port="5432"
5. Run the Application
streamlit run app.py
📊 Data Requirements

Your PostgreSQL table (imu_table) should contain:

A time column (e.g., time_new, timestamp)
Multiple numeric sensor columns such as:
Acceleration (ax, ay, az)
Gyroscope (gx, gy, gz)
Magnetometer (mx, my, mz)

👉 The system automatically detects:

Time column
Numeric columns
🔍 How It Works
Data is fetched from PostgreSQL
Time column is automatically detected and sorted
Numeric columns are identified dynamically
User selects columns for visualization
Charts and metrics update in real-time
Anomaly detection flags abnormal values
⚠️ Anomaly Detection Logic

An anomaly is detected when:

|value - mean| > 3 × standard deviation

This helps identify:

Sudden spikes
Sensor noise
Irregular motion patterns
📸 Dashboard Capabilities
📈 Time-series line charts
🌐 3D scatter visualization
📊 Real-time metrics
⚠️ Anomaly alerts
📥 Data export
🔮 Future Improvements
Add AI-based insights
Integrate machine learning models for motion classification
Deploy dashboard online
Add real-time streaming from ESP32
👨‍💻 Author

Neeraj Solanky
Data Science Intern

⭐ Summary

This project demonstrates a complete pipeline:

IMU Sensor Data → PostgreSQL → Streamlit Dashboard → Insights

It showcases skills in:

Data engineering
Real-time visualization
Modular software design
