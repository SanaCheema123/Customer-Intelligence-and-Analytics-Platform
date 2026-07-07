@echo off
echo Installing required libraries...
py -m pip install -r requirements.txt

echo Cleaning data...
py src\preprocess.py

echo Building customer features...
py src\feature_engineering.py

echo Starting Customer Intelligence Platform...
py -m streamlit run app\app.py

pause
