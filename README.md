# Chemical Equipment Parameter Visualizer

## Overview
This is a **hybrid Web and Desktop application** for analyzing chemical equipment data. Users can upload CSV files containing equipment details (Name, Type, Flowrate, Pressure, Temperature) and view interactive visualizations and summaries.

- **Web Frontend:** React.js + Chart.js  
- **Desktop Frontend:** PyQt5 + Matplotlib  
- **Backend:** Django + Django REST Framework  
- **Database:** SQLite (stores last 5 uploads)  
- **Data Handling:** Pandas  

## Features
- CSV Upload (Web & Desktop)  
- Data Summary API: total count, averages, type distribution  
- Interactive charts (Web & Desktop)  
- History management of last 5 datasets  
- PDF report generation  
- Basic user authentication  

## Setup Instructions

### Backend
1. Clone the repo:  
```bash
git clone <repo_url>
cd backend
Create & activate virtual environment:

bash
Copy code
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
Install dependencies:

bash
Copy code
pip install -r requirements.txt
Run migrations and start server:

bash
Copy code
python manage.py migrate
python manage.py runserver
Backend runs at http://127.0.0.1:8000/

Web Frontend
Navigate to web folder:

bash
Copy code
cd web-frontend
Install dependencies:

bash
Copy code
npm install
Start development server:

bash
Copy code
npm start
Web app runs at http://localhost:3000/

Desktop Frontend
Navigate to desktop folder:

bash
Copy code
cd desktop-frontend
Install requirements:

bash
Copy code
pip install -r requirements.txt
Run the desktop app:

bash
Copy code
python main.py
Usage
Upload CSV in Web or Desktop app

View data table, summary stats, and charts

Download PDF reports

Authentication required for sensitive actions

Sample Data
Use sample_equipment_data.csv for demo and testing.
