import pandas as pd
import numpy as np
from faker import Faker

def generate_hindi_songs(num_songs=100):
    fake = Faker()
    
    # Hindi song data
    hindi_songs = [
        {
            'track_id': f'hindi_{i}',
            'artists': 'Arijit Singh',
            'album_name': 'Hindi Hits',
            'track_name': f'Hindi Song {i}',
            'popularity': np.random.randint(70, 100),
            'danceability': np.random.uniform(0.5, 0.9),
            'energy': np.random.uniform(0.4, 0.8),
            'loudness': np.random.uniform(-10, -5),
            'speechiness': np.random.uniform(0.1, 0.3),
            'acousticness': np.random.uniform(0.2, 0.6),
            'instrumentalness': np.random.uniform(0.0, 0.2),
            'liveness': np.random.uniform(0.1, 0.3),
            'valence': np.random.uniform(0.4, 0.8),
            'tempo': np.random.uniform(80, 140),
            'track_genre': 'hindi'
        }
        for i in range(num_songs)
    ]
    
    # Add some popular Hindi songs
    popular_hindi_songs = [
        {
            'track_id': 'hindi_101',
            'artists': 'Arijit Singh',
            'album_name': 'Hindi Hits',
            'track_name': 'Tum Hi Ho',
            'popularity': 95,
            'danceability': 0.7,
            'energy': 0.6,
            'loudness': -7.2,
            'speechiness': 0.2,
            'acousticness': 0.4,
            'instrumentalness': 0.1,
            'liveness': 0.2,
            'valence': 0.6,
            'tempo': 120,
            'track_genre': 'hindi'
        },
        {
            'track_id': 'hindi_102',
            'artists': 'Shreya Ghoshal',
            'album_name': 'Hindi Hits',
            'track_name': 'Manwa Laage',
            'popularity': 92,
            'danceability': 0.8,
            'energy': 0.7,
            'loudness': -6.8,
            'speechiness': 0.15,
            'acousticness': 0.3,
            'instrumentalness': 0.05,
            'liveness': 0.15,
            'valence': 0.7,
            'tempo': 115,
            'track_genre': 'hindi'
        },
        {
            'track_id': 'hindi_103',
            'artists': 'Sonu Nigam',
            'album_name': 'Hindi Hits',
            'track_name': 'Kal Ho Naa Ho',
            'popularity': 90,
            'danceability': 0.65,
            'energy': 0.5,
            'loudness': -8.0,
            'speechiness': 0.18,
            'acousticness': 0.5,
            'instrumentalness': 0.08,
            'liveness': 0.2,
            'valence': 0.5,
            'tempo': 110,
            'track_genre': 'hindi'
        }
    ]
    
    hindi_songs.extend(popular_hindi_songs)
    return pd.DataFrame(hindi_songs)

def main():
    # Load existing dataset
    try:
        existing_df = pd.read_csv('dataset.csv')
    except FileNotFoundError:
        print("Existing dataset not found. Creating new dataset with Hindi songs.")
        existing_df = pd.DataFrame()
    
    # Generate Hindi songs
    hindi_df = generate_hindi_songs()
    
    # Combine datasets
    combined_df = pd.concat([existing_df, hindi_df], ignore_index=True)
    
    # Save the combined dataset
    combined_df.to_csv('dataset.csv', index=False)
    print(f"Successfully added {len(hindi_df)} Hindi songs to the dataset.")

if __name__ == '__main__':
    main() 