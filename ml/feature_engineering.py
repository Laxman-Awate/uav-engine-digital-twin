"""Feature engineering - Create features for ML models"""
import numpy as np
import pandas as pd


class FeatureEngineer:
    """Creates engineered features from raw sensor data"""
    
    def __init__(self):
        self.feature_list = []
    
    def create_rolling_statistics(self, data: pd.DataFrame, column: str, window: int = 10) -> pd.DataFrame:
        """Create rolling statistics features"""
        df = data.copy()
        df[f"{column}_mean_{window}"] = data[column].rolling(window=window).mean()
        df[f"{column}_std_{window}"] = data[column].rolling(window=window).std()
        df[f"{column}_min_{window}"] = data[column].rolling(window=window).min()
        df[f"{column}_max_{window}"] = data[column].rolling(window=window).max()
        return df
    
    def create_derivative_features(self, data: pd.DataFrame, column: str) -> pd.DataFrame:
        """Create time derivative features"""
        df = data.copy()
        df[f"{column}_rate"] = data[column].diff()
        df[f"{column}_acceleration"] = data[column].diff().diff()
        return df
    
    def create_interaction_features(self, data: pd.DataFrame, col1: str, col2: str) -> pd.DataFrame:
        """Create interaction features between two columns"""
        df = data.copy()
        df[f"{col1}_x_{col2}"] = data[col1] * data[col2]
        df[f"{col1}_div_{col2}"] = data[col1] / (data[col2] + 1e-6)
        return df
    
    def create_ratio_features(self, data: pd.DataFrame, col_numerator: str, col_denominator: str) -> pd.DataFrame:
        """Create ratio features"""
        df = data.copy()
        df[f"{col_numerator}_{col_denominator}_ratio"] = data[col_numerator] / (data[col_denominator] + 1e-6)
        return df
    
    def create_all_features(self, data: pd.DataFrame) -> pd.DataFrame:
        """Create comprehensive feature set"""
        df = data.copy()
        
        # Rolling statistics for key columns
        for col in ["engine_rpm", "temperature", "oil_pressure"]:
            if col in df.columns:
                df = self.create_rolling_statistics(df, col, window=5)
                df = self.create_derivative_features(df, col)
        
        # Drop NaN values created by rolling/derivative operations
        return df.dropna()


feature_engineer = FeatureEngineer()
