
import warnings
warnings.filterwarnings("ignore")
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.feature_selection import RFE
from sklearn.ensemble import RandomForestClassifier
from xgboost import XGBClassifier
from sklearn.metrics import f1_score, roc_auc_score, accuracy_score, classification_report, precision_recall_curve
import joblib
import category_encoders as ce
from sklearn.preprocessing import StandardScaler

file_path = 'C:/Users/SOURABH/Desktop/DBDA/Project/flight_2019_2023_data.csv'

# Load the CSV
df = pd.read_csv(file_path)

# Convert DELAY_DUE_WEATHER to 'Yes'/'No'
df['DELAY_DUE_WEATHER_YN'] = df['DELAY_DUE_WEATHER'].apply(lambda x: 'Yes' if pd.notna(x) and x != 0 else 'No')

# Count total records
total_flights = len(df)

# Count flights delayed due to weather
weather_delayed_flights = len(df[df['DELAY_DUE_WEATHER_YN'] == 'Yes'])

# Calculate percentage
weather_delay_percent = (weather_delayed_flights / total_flights) * 100
