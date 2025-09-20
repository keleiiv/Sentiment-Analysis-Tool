from flask import Flask, request, jsonify, render_template
from textblob import TextBlob

app = Flask(__name__)

# Route to serve the HTML page
@app.route("/", methods=["GET"])
def home():
    """Renders the main HTML page for the user interface."""
    return render_template("index.html")

# Route for the sentiment analysis API
@app.route("/analyze", methods=["POST"])
def analyze_sentiment():
    """
    Analyzes the sentiment of the text received in the POST request.
    Returns a JSON object with the sentiment, polarity, and subjectivity scores.
    """
    # Check if the request body contains JSON data and a 'text' key.
    if not request.json or 'text' not in request.json:
        # Return a 400 Bad Request error if the required data is missing.
        return jsonify({'error': 'Please provide a "text" key in the request body.'}), 400
    
    # Extract the text from the JSON request.
    text = request.json['text']
    
    # Use TextBlob to analyze the sentiment of the text.
    analysis = TextBlob(text)
    
    # Determine the sentiment label based on the polarity score.
    sentiment = "Positive"
    if analysis.sentiment.polarity < 0:
        sentiment = "Negative"
    elif analysis.sentiment.polarity == 0:
        sentiment = "Neutral"

    # Return the results as a JSON object.
    return jsonify({
        'sentiment': sentiment,
        'polarity': analysis.sentiment.polarity,
        'subjectivity': analysis.sentiment.subjectivity
    })

if __name__ == "__main__":
    # Run the Flask app in debug mode for development.
    # This automatically reloads the server on code changes and provides a debugger.
    app.run(debug=True)