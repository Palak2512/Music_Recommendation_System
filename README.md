# Music Recommendation System

A web-based music recommendation system built with Flask that provides personalized song recommendations using hybrid filtering techniques combining content-based and collaborative filtering approaches.

## Features

- **Hybrid Recommendation Engine**: Combines content-based filtering (analyzing song features like lyrics, genre, artist) with collaborative filtering for accurate recommendations
- **Web Interface**: User-friendly web application with a clean, responsive design
- **Real-time Recommendations**: Get instant song recommendations by entering a track name
- **Dataset Support**: Works with a comprehensive music dataset including Bollywood and Hindi songs
- **Preprocessing Utilities**: Tools for data cleaning, feature extraction, and dataset expansion

## Project Structure

```
music-recommendation/
├── app.py                          # Main Flask application
├── dataset.csv                     # Music dataset
├── requirements.txt                # Python dependencies
├── README.md                       # Project documentation
├── models/
│   ├── collaborative.py            # Collaborative filtering model
│   ├── content_based.py            # Content-based filtering model
│   └── hybrids.py                  # Hybrid recommendation engine
├── static/
│   ├── css/
│   │   └── style.css              # Application stylesheets
│   └── js/
│       └── script.js              # Client-side JavaScript
├── templates/
│   ├── index.html                 # Main page template
│   └── recommend.html             # Recommendations display template
└── utils/
    ├── preprocess.py              # Data preprocessing utilities
    ├── add_bollywood_songs.py     # Bollywood songs addition script
    └── add_hindi_songs.py         # Hindi songs addition script
```

## Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

### Setup

1. **Clone or download the project**:
   ```bash
   git clone <repository-url>
   cd music-recommendation
   ```

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Prepare the dataset** (if needed):
   ```bash
   python utils/preprocess.py
   ```

## Usage

### Running the Application

1. **Start the Flask development server**:
   ```bash
   python app.py
   ```

2. **Open your web browser** and navigate to:
   ```
   http://127.0.0.1:5000/
   ```

3. **Get recommendations**:
   - Enter a song name in the search box
   - Click "Get Recommendations"
   - View the top 5 recommended songs

### API Usage

The application also provides a REST API endpoint:

**POST** `/recommend`

**Request Body** (form-data):
- `track_name`: The name of the song to get recommendations for

**Response** (JSON):
```json
[
  {
    "track_name": "Recommended Song 1",
    "artists": "Artist Name",
    "album_name": "Album Name",
    "similarity_score": 0.95
  },
  ...
]
```

## Models

### Content-Based Filtering (`content_based.py`)
- Uses TF-IDF vectorization on song features
- Finds similar songs based on textual content (lyrics, genre, artist)
- Employs Nearest Neighbors algorithm for efficient similarity search

### Collaborative Filtering (`collaborative.py`)
- Analyzes user-item interactions
- Provides recommendations based on similar user preferences
- (Note: Implementation details may vary based on available data)

### Hybrid Approach (`hybrids.py`)
- Combines strengths of both content-based and collaborative filtering
- Provides more accurate and diverse recommendations
- Currently uses content-based as primary method with collaborative enhancements

## Data Preprocessing

The `utils/` directory contains scripts for data preparation:

- **`preprocess.py`**: Main data cleaning and feature extraction script
- **`add_bollywood_songs.py`**: Script to add Bollywood songs to the dataset
- **`add_hindi_songs.py`**: Script to add Hindi songs to the dataset

Run these scripts before starting the application if you need to update or expand the dataset.

## Configuration

### Environment Variables

You can set the following environment variables:

- `FLASK_ENV`: Set to `development` for debug mode (default: `production`)
- `FLASK_APP`: Main application file (default: `app.py`)

### Model Parameters

Recommendation parameters can be adjusted in the model files:

- Number of recommendations (`top_n` parameter)
- TF-IDF features (`max_features` in `content_based.py`)
- Similarity thresholds

## Development

### Adding New Features

1. **New Recommendation Models**:
   - Add your model class in the `models/` directory
   - Implement a `recommend(track_name, top_n)` method
   - Update `hybrids.py` to incorporate the new model

2. **New Data Sources**:
   - Add data processing scripts in `utils/`
   - Update `preprocess.py` to handle new data formats
   - Ensure data is saved to `dataset.csv`

3. **Frontend Changes**:
   - Modify templates in `templates/`
   - Update styles in `static/css/`
   - Add JavaScript functionality in `static/js/`

### Testing

Run the application and test recommendations with various song inputs. Check the console logs for any errors during model initialization or recommendation generation.

## Deployment

### Local Deployment

For local production deployment:

```bash
export FLASK_ENV=production
python app.py
```

### Production Deployment

For production environments, consider using:

- **Gunicorn**: `gunicorn --bind 0.0.0.0:8000 app:app`
- **Docker**: Create a Dockerfile for containerized deployment
- **Cloud Platforms**: Deploy to Heroku, AWS, or Azure

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/new-feature`)
3. Commit your changes (`git commit -am 'Add new feature'`)
4. Push to the branch (`git push origin feature/new-feature`)
5. Create a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- Built with Flask web framework
- Uses scikit-learn for machine learning algorithms
- Dataset preprocessing with pandas and numpy

## Troubleshooting

### Common Issues

1. **Model initialization fails**:
   - Ensure `dataset.csv` exists and is properly formatted
   - Check that all required dependencies are installed
   - Run preprocessing scripts if data is missing

2. **No recommendations returned**:
   - Verify the song name exists in the dataset
   - Check console logs for error messages
   - Ensure the hybrid model is properly initialized

3. **Web interface not loading**:
   - Confirm Flask is running on the correct port
   - Check for template or static file errors
   - Ensure all dependencies are installed

### Getting Help

If you encounter issues:
1. Check the console output for error messages
2. Verify your Python environment and dependencies
3. Review the code comments for implementation details
4. Open an issue on the project repository

## Future Enhancements

- [ ] Add user authentication and personalized profiles
- [ ] Implement collaborative filtering with user ratings
- [ ] Add audio feature analysis (tempo, key, etc.)
- [ ] Create a mobile application
- [ ] Integrate with music streaming APIs
- [ ] Add recommendation explanation features