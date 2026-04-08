import pandas as pd
import numpy as np
from faker import Faker

def generate_bollywood_songs(num_songs=200):
    # Popular Bollywood artists
    artists = [
        'Arijit Singh', 'Shreya Ghoshal', 'Sonu Nigam', 'Neha Kakkar', 
        'Jubin Nautiyal', 'Amit Trivedi', 'Pritam', 'Vishal-Shekhar',
        'Atif Aslam', 'Sunidhi Chauhan', 'KK', 'Mohit Chauhan'
    ]
    
    # Bollywood genres
    genres = ['bollywood', 'hindi', 'indian pop', 'indian film']
    
    # Popular Bollywood songs with their features
    popular_songs = [
        {
            'track_id': 'bollywood_101',
            'artists': 'Arijit Singh',
            'album_name': 'Aashiqui 2',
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
            'track_genre': 'bollywood'
        },
        {
            'track_id': 'bollywood_102',
            'artists': 'Shreya Ghoshal',
            'album_name': 'Happy New Year',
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
            'track_genre': 'bollywood'
        },
        {
            'track_id': 'bollywood_103',
            'artists': 'Sonu Nigam',
            'album_name': 'Kal Ho Naa Ho',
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
            'track_genre': 'bollywood'
        },
        {
            'track_id': 'bollywood_104',
            'artists': 'Arijit Singh',
            'album_name': 'Yeh Jawaani Hai Deewani',
            'track_name': 'Kabira',
            'popularity': 94,
            'danceability': 0.75,
            'energy': 0.55,
            'loudness': -7.5,
            'speechiness': 0.17,
            'acousticness': 0.45,
            'instrumentalness': 0.12,
            'liveness': 0.18,
            'valence': 0.65,
            'tempo': 125,
            'track_genre': 'bollywood'
        },
        {
            'track_id': 'bollywood_105',
            'artists': 'Pritam',
            'album_name': 'Barfi!',
            'track_name': 'Phir Le Aaya Dil',
            'popularity': 91,
            'danceability': 0.68,
            'energy': 0.58,
            'loudness': -7.8,
            'speechiness': 0.16,
            'acousticness': 0.42,
            'instrumentalness': 0.09,
            'liveness': 0.19,
            'valence': 0.62,
            'tempo': 118,
            'track_genre': 'bollywood'
        }
    ]
    
    # Generate additional random Bollywood songs
    fake = Faker()
    bollywood_songs = []
    
    for i in range(num_songs):
        artist = np.random.choice(artists)
        genre = np.random.choice(genres)
        
        song = {
            'track_id': f'bollywood_{i+106}',
            'artists': artist,
            'album_name': f'Bollywood Hits {fake.year()}',
            'track_name': f'Bollywood Song {i+1}',
            'popularity': np.random.randint(70, 95),
            'danceability': np.random.uniform(0.5, 0.9),
            'energy': np.random.uniform(0.4, 0.8),
            'loudness': np.random.uniform(-10, -5),
            'speechiness': np.random.uniform(0.1, 0.3),
            'acousticness': np.random.uniform(0.2, 0.6),
            'instrumentalness': np.random.uniform(0.0, 0.2),
            'liveness': np.random.uniform(0.1, 0.3),
            'valence': np.random.uniform(0.4, 0.8),
            'tempo': np.random.uniform(80, 140),
            'track_genre': genre
        }
        bollywood_songs.append(song)
    
    # Combine popular and generated songs
    all_songs = popular_songs + bollywood_songs
    return pd.DataFrame(all_songs)

def main():
    # Load existing dataset
    try:
        existing_df = pd.read_csv('dataset.csv', low_memory=False)
        if 'Unnamed: 0' in existing_df.columns:
            existing_df = existing_df.drop('Unnamed: 0', axis=1)
    except FileNotFoundError:
        print("Existing dataset not found. Creating new dataset with Bollywood songs.")
        existing_df = pd.DataFrame()
    
    # Generate Bollywood songs
    bollywood_df = generate_bollywood_songs()
    
    # Combine datasets
    combined_df = pd.concat([existing_df, bollywood_df], ignore_index=True)
    
    # Save the combined dataset
    combined_df.to_csv('dataset.csv', index=False)
    print(f"Successfully added {len(bollywood_df)} Bollywood songs to the dataset.")

if __name__ == '__main__':
    main() 