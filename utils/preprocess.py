import pandas as pd
import numpy as np
import logging

logger = logging.getLogger(__name__)

def load_data(filepath="dataset.csv"):
    try:
        # Read CSV with proper type handling
        logger.info(f"Loading dataset from {filepath}")
        df = pd.read_csv(filepath, low_memory=False)
        
        # Drop the unnamed index column if it exists
        if 'Unnamed: 0' in df.columns:
            df = df.drop('Unnamed: 0', axis=1)
            logger.info("Dropped unnamed index column")
        
        # Select and clean required columns
        required_columns = ['track_id', 'artists', 'album_name', 'track_name', 'popularity', 
                          'danceability', 'energy', 'loudness', 'speechiness', 'acousticness',
                          'instrumentalness', 'liveness', 'valence', 'tempo', 'track_genre']
        
        # Ensure all required columns exist
        missing_columns = [col for col in required_columns if col not in df.columns]
        if missing_columns:
            logger.error(f"Missing required columns: {missing_columns}")
            return None
        
        # Select only required columns
        df = df[required_columns].copy()
        logger.info(f"Selected {len(required_columns)} required columns")
        
        # Clean data
        initial_count = len(df)
        df = df.dropna(subset=['track_name', 'artists'])
        removed_count = initial_count - len(df)
        if removed_count > 0:
            logger.warning(f"Removed {removed_count} rows with missing track names or artists")
        
        # Convert numeric columns to float, handling any non-numeric values
        numeric_columns = ['popularity', 'danceability', 'energy', 'loudness', 'speechiness', 
                         'acousticness', 'instrumentalness', 'liveness', 'valence', 'tempo']
        
        for col in numeric_columns:
            df[col] = pd.to_numeric(df[col], errors='coerce')
            invalid_count = df[col].isna().sum()
            if invalid_count > 0:
                logger.warning(f"Found {invalid_count} invalid values in column {col}")
        
        # Fill remaining missing values with reasonable defaults
        df.fillna({
            'popularity': 0,
            'danceability': 0.5,
            'energy': 0.5,
            'loudness': -10,
            'speechiness': 0.1,
            'acousticness': 0.1,
            'instrumentalness': 0.0,
            'liveness': 0.1,
            'valence': 0.5,
            'tempo': 120,
            'track_genre': 'unknown',
            'album_name': 'unknown',
            'artists': 'unknown'
        }, inplace=True)
        
        # Clean text columns
        text_columns = ['track_name', 'artists', 'album_name', 'track_genre']
        for col in text_columns:
            df[col] = df[col].astype(str).str.strip()
        
        # Remove any duplicate tracks
        df = df.drop_duplicates(subset=['track_id', 'track_name'])
        
        logger.info(f"Successfully loaded dataset with {len(df)} songs")
        return df
        
    except Exception as e:
        logger.error(f"Error loading dataset: {str(e)}")
        return None
