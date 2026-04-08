from flask import Flask, render_template, request, jsonify
from models.hybrids import HybridRecommender
import logging
import traceback

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)

try:
    hybrid_model = HybridRecommender()
    logger.info("Successfully initialized HybridRecommender")
except Exception as e:
    logger.error(f"Failed to initialize HybridRecommender: {str(e)}")
    logger.error(traceback.format_exc())
    raise

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/recommend', methods=['POST'])
def recommend():
    try:
        track_name = request.form.get('track_name', '').strip()
        logger.info(f"Received recommendation request for: {track_name}")

        if not track_name:
            logger.warning("Empty track name received")
            return jsonify({"error": "Please enter a song name"})

        recommendations = hybrid_model.recommend(track_name, top_n=5)
        logger.info(f"Generated recommendations: {recommendations}")
        
        return jsonify(recommendations)

    except Exception as e:
        logger.error(f"Error in recommend endpoint: {str(e)}")
        logger.error(traceback.format_exc())
        return jsonify({"error": "An error occurred while generating recommendations. Please try again."})

if __name__ == '__main__':
    app.run(debug=True)

