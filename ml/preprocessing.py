"""Data preprocessing - Prepare data for ML models"""
import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler, MinMaxScaler


class DataPreprocessor:
    """Handles data preprocessing for ML pipeline"""
    
    def __init__(self):
        self.scaler = StandardScaler()
        self.min_max_scaler = MinMaxScaler()
        self.feature_names = None
    
    def load_data(self, filepath: str) -> pd.DataFrame:
        """Load CSV data"""
        return pd.read_csv(filepath)
    
    def handle_missing_values(self, data: pd.DataFrame) -> pd.DataFrame:
        """Handle missing values in data"""
        # Forward fill for time series data
        return data.fillna(method='ffill').fillna(method='bfill')
    
    def remove_outliers(self, data: pd.DataFrame, columns: list, std_threshold: float = 3) -> pd.DataFrame:
        """Remove outliers using z-score method"""
        z_scores = np.abs((data[columns] - data[columns].mean()) / data[columns].std())
        return data[(z_scores < std_threshold).all(axis=1)]
    
    def normalize_features(self, data: pd.DataFrame, features: list) -> np.ndarray:
        """Normalize features to [0, 1] range"""
        return self.min_max_scaler.fit_transform(data[features])
    
    def standardize_features(self, data: pd.DataFrame, features: list) -> np.ndarray:
        """Standardize features (zero mean, unit variance)"""
        return self.scaler.fit_transform(data[features])
    
    def create_sequences(self, data: np.ndarray, sequence_length: int) -> tuple:
        """Create sequences for LSTM/time-series models"""
        X, y = [], []
        for i in range(len(data) - sequence_length):
            X.append(data[i:i + sequence_length])
            y.append(data[i + sequence_length])
        return np.array(X), np.array(y)


preprocessor = DataPreprocessor()
