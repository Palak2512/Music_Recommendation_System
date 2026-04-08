document.addEventListener('DOMContentLoaded', () => {
    const trackInput = document.getElementById('track-input');
    const recommendBtn = document.getElementById('recommend-btn');
    const recommendationsDiv = document.getElementById('recommendations');
    const recommendationList = document.getElementById('recommendation-list');
    const loadingDiv = document.getElementById('loading');
    const errorMessageDiv = document.getElementById('error-message');

    function showError(message) {
        errorMessageDiv.textContent = message;
        errorMessageDiv.classList.remove('hidden');
        recommendationsDiv.classList.add('hidden');
        loadingDiv.classList.add('hidden');
    }

    function showLoading() {
        loadingDiv.classList.remove('hidden');
        recommendationsDiv.classList.add('hidden');
        errorMessageDiv.classList.add('hidden');
    }

    function hideLoading() {
        loadingDiv.classList.add('hidden');
    }

    recommendBtn.addEventListener('click', async () => {
        const trackName = trackInput.value.trim();
        
        if (!trackName) {
            showError('Please enter a song name');
            return;
        }

        showLoading();

        try {
            const response = await fetch('/recommend', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/x-www-form-urlencoded',
                },
                body: `track_name=${encodeURIComponent(trackName)}`
            });

            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }

            const data = await response.json();
            hideLoading();

            if (data.error) {
                showError(data.error);
                return;
            }

            if (!data || (Array.isArray(data) && data.length === 0)) {
                showError('No recommendations found. Try a different song.');
                return;
            }

            displayRecommendations(data);
            
        } catch (error) {
            console.error('Error:', error);
            showError('An error occurred while fetching recommendations. Please try again.');
        }
    });

    function displayRecommendations(recommendations) {
        recommendationList.innerHTML = '';
        
        recommendations.forEach(rec => {
            if (rec.error) {
                showError(rec.error);
                return;
            }

            const card = document.createElement('div');
            card.className = 'recommendation-card';
            
            card.innerHTML = `
                <h4>${rec.track_name}</h4>
                <p>Artist: ${rec.artists}</p>
                <p>Album: ${rec.album_name}</p>
                <span class="popularity">Popularity: ${rec.popularity}/100</span>
            `;
            
            recommendationList.appendChild(card);
        });

        recommendationsDiv.classList.remove('hidden');
        errorMessageDiv.classList.add('hidden');
    }

    // Add keyboard support
    trackInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') {
            recommendBtn.click();
        }
    });
});