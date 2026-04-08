import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from scipy.sparse import csr_matrix
from utils.preprocess import load_data

class CollaborativeRecommender:
    def __init__(self):
        self.df = load_data()
        if self.df is None:
            raise ValueError("Failed to load dataset")
            
        self.feature_matrix = None
        self.track_to_idx = None
        self.idx_to_track = None
        self.artist_to_tracks = None

    def fit(self):
        
        self.df = self.df.drop_duplicates(subset=['track_id', 'track_name'])
        if len(self.df) > 10000:  
            self.df = self.df.sample(n=10000, random_state=42)
        
       
        features = ['popularity', 'danceability', 'energy', 'loudness', 'speechiness', 
                   'acousticness', 'instrumentalness', 'liveness', 'valence', 'tempo']
        
        
        self.feature_matrix = self.df[features].values
        self.feature_matrix = (self.feature_matrix - self.feature_matrix.mean(axis=0)) / self.feature_matrix.std(axis=0)
        
       
        self.track_to_idx = {track.lower(): idx for idx, track in enumerate(self.df['track_name'])}
        self.idx_to_track = {idx: track for track, idx in self.track_to_idx.items()}
        
        
        self.artist_to_tracks = {}
        for idx, row in self.df.iterrows():
            artist = row['artists'].lower()
            track = row['track_name'].lower()
            if artist not in self.artist_to_tracks:
                self.artist_to_tracks[artist] = []
            self.artist_to_tracks[artist].append(track)

    def find_track(self, track_name):
        if not track_name or not isinstance(track_name, str):
            return None
            
        track_name = track_name.lower().strip()
        
        
        if track_name in self.track_to_idx:
            return track_name
        
       
        matches = []
        for track in self.track_to_idx.keys():
            if track_name in track or track in track_name:
                matches.append(track)
        
        if matches:
            
            return max(matches, key=lambda x: len(set(track_name.split()) & set(x.split())))
        
        return None

    def recommend(self, track_name, top_n=5):
        try:
            if self.feature_matrix is None:
                self.fit()

            
            matched_track = self.find_track(track_name)
            if matched_track is None:
                return [{"error": "Track not found. Try searching with a different name or check the spelling."}]

            track_idx = self.track_to_idx[matched_track]
            track_features = self.feature_matrix[track_idx]
            
           
            similarities = []
            for i in range(len(self.feature_matrix)):
                if i != track_idx:  
                    similarity = np.dot(track_features, self.feature_matrix[i]) / (
                        np.linalg.norm(track_features) * np.linalg.norm(self.feature_matrix[i])
                    )
                    similarities.append((i, similarity))
            
            
            similarities.sort(key=lambda x: x[1], reverse=True)
            top_indices = [idx for idx, _ in similarities[:top_n]]
            
            
            recommendations = []
            for idx in top_indices:
                if idx in self.idx_to_track:
                    track_name = self.idx_to_track[idx]
                    original_row = self.df[self.df['track_name'].str.lower() == track_name].iloc[0]
                    recommendations.append({
                        "track_name": original_row['track_name'],
                        "artists": original_row['artists'],
                        "album_name": original_row['album_name'],
                        "popularity": original_row['popularity']
                    })
            
            return recommendations
            
        except Exception as e:
            return [{"error": f"An error occurred while generating recommendations: {str(e)}"}]
