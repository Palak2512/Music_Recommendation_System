from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.neighbors import NearestNeighbors
import numpy as np
from utils.preprocess import load_data
import logging

logger = logging.getLogger(__name__)

class ContentBasedRecommender:
    def __init__(self):
        try:
            self.df = load_data()
            if self.df is None:
                raise ValueError("Failed to load dataset")
            
            self.tfidf = TfidfVectorizer(stop_words='english', max_features=5000)
            self.nn_model = None
            self.feature_matrix = None
            self.track_to_idx = None
            logger.info("ContentBasedRecommender initialized successfully")
        except Exception as e:
            logger.error(f"Error initializing ContentBasedRecommender: {str(e)}")
            raise

    def fit(self):
        try:
            if self.df is None or len(self.df) == 0:
                raise ValueError("Dataset is empty or not loaded")

            
            self.df['combined_features'] = (
                self.df['artists'].fillna('') + " " + 
                self.df['album_name'].fillna('') + " " +
                self.df['track_name'].fillna('') + " " + 
                self.df['track_genre'].fillna('')
            )
            
            
            self.feature_matrix = self.tfidf.fit_transform(self.df['combined_features'])
            logger.info("TF-IDF matrix created successfully")

            
            self.nn_model = NearestNeighbors(n_neighbors=6, metric='cosine')
            self.nn_model.fit(self.feature_matrix)
            logger.info("Nearest neighbors model fitted successfully")
            
            
            self.track_to_idx = {track.lower(): idx for idx, track in enumerate(self.df['track_name'])}
            logger.info(f"Created track mappings for {len(self.track_to_idx)} songs")
        except Exception as e:
            logger.error(f"Error in fit method: {str(e)}")
            raise

    def find_track(self, track_name):
        try:
            if not track_name or not isinstance(track_name, str):
                return None
                
            track_name = track_name.lower().strip()
            
            
            if track_name in self.track_to_idx:
                logger.info(f"Found exact match for: {track_name}")
                return track_name
            
            
            matches = []
            for track in self.track_to_idx.keys():
                if track_name in track or track in track_name:
                    matches.append(track)
            
            if matches:
                
                best_match = max(matches, key=lambda x: len(set(track_name.split()) & set(x.split())))
                logger.info(f"Found partial match for {track_name}: {best_match}")
                return best_match
            
            logger.warning(f"No match found for: {track_name}")
            return None
        except Exception as e:
            logger.error(f"Error in find_track: {str(e)}")
            return None

    def recommend(self, track_name, top_n=5):
        try:
            if self.nn_model is None:
                self.fit()

            
            matched_track = self.find_track(track_name)
            if matched_track is None:
                return [{"error": "Track not found. Try searching with a different name or check the spelling."}]

            idx = self.track_to_idx[matched_track]
            _, indices = self.nn_model.kneighbors(self.feature_matrix[idx])
            logger.info(f"Found {len(indices[0])} similar songs for {track_name}")

            
            recommendations = []
            for i in indices[0][1:top_n+1]:  # Skip the input track
                try:
                    original_row = self.df.iloc[i]
                    recommendations.append({
                        "track_name": str(original_row['track_name']),
                        "artists": str(original_row['artists']),
                        "album_name": str(original_row['album_name']),
                        "popularity": float(original_row['popularity']),
                        "genre": str(original_row['track_genre'])
                    })
                except Exception as e:
                    logger.warning(f"Error processing recommendation {i}: {str(e)}")
                    continue

            if not recommendations:
                return [{"error": "No similar songs found. Try a different song."}]

            logger.info(f"Generated {len(recommendations)} recommendations")
            return recommendations

        except Exception as e:
            logger.error(f"Error in recommend method: {str(e)}")
            return [{"error": f"An error occurred while generating recommendations: {str(e)}"}]
