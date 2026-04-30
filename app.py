from flask import Flask, render_template, request, jsonify
import json
import random
import re
import os
from datetime import datetime

app = Flask(__name__)

# Load ideas data
try:
    with open("ideas.json") as file:
        ideas_data = json.load(file)
except FileNotFoundError:
    print("Error: ideas.json not found!")
    ideas_data = {}

def clean_text(text):
    """Clean and normalize user input"""
    return re.sub(r'[^a-zA-Z\s]', '', text).lower().strip()

def get_ideas(category):
    """Get random ideas from a category"""
    if category not in ideas_data:
        return ["Try AI, business, or startup"]
    
    available = ideas_data[category]
    return random.sample(available, min(3, len(available)))

def explain_idea(idea):
    """Generate explanation for an idea"""
    return f"✨ **{idea}** is a compelling concept that combines innovation with market potential. " \
           f"This idea focuses on '{idea}' and can be developed into a full business or project with proper planning, " \
           f"market research, and execution strategy. Consider these steps: 1) Validate the market demand, " \
           f"2) Identify your target audience, 3) Develop a prototype or MVP, 4) Create a business plan, " \
           f"5) Gather initial funding or resources."

# Routes
@app.route("/")
def home():
    """Render home page"""
    return render_template("index.html")

@app.route("/generate", methods=["POST"])
def generate():
    """Generate ideas based on category"""
    try:
        data = request.json
        user_input = clean_text(data.get("message", ""))
        
        if not user_input:
            return jsonify({"ideas": ["Try AI, business, or startup"]})
        
        # Check if user input matches any category
        for category in ideas_data.keys():
            if category in user_input:
                ideas = get_ideas(category)
                return jsonify({"ideas": ideas})
        
        # Default response
        return jsonify({"ideas": ["Try AI, business, or startup"]})
    
    except Exception as e:
        print(f"Error in /generate: {str(e)}")
        return jsonify({"ideas": ["Error generating ideas. Please try again."]}), 500

@app.route("/random")
def random_idea():
    """Get a random idea from any category"""
    try:
        if not ideas_data:
            return jsonify({"idea": "Loading ideas..."}), 500
        
        category = random.choice(list(ideas_data.keys()))
        idea = random.choice(ideas_data[category])
        return jsonify({"idea": idea})
    
    except Exception as e:
        print(f"Error in /random: {str(e)}")
        return jsonify({"idea": "Error fetching idea"}), 500

@app.route("/explain", methods=["POST"])
def explain():
    """Explain an idea in detail"""
    try:
        data = request.json
        idea = data.get("idea", "").strip()
        
        if not idea:
            return jsonify({"explanation": "Please provide an idea to explain."}), 400
        
        explanation = explain_idea(idea)
        return jsonify({"explanation": explanation})
    
    except Exception as e:
        print(f"Error in /explain: {str(e)}")
        return jsonify({"explanation": "Error explaining idea. Please try again."}), 500

@app.route("/api/stats")
def get_stats():
    """Get statistics about available ideas"""
    try:
        stats = {
            "total_ideas": sum(len(ideas) for ideas in ideas_data.values()),
            "categories": list(ideas_data.keys()),
            "category_counts": {cat: len(ideas) for cat, ideas in ideas_data.items()}
        }
        return jsonify(stats)
    except Exception as e:
        print(f"Error in /api/stats: {str(e)}")
        return jsonify({"error": "Error fetching stats"}), 500

# Optional: GPT integration (requires valid API key)
try:
    from openai import OpenAI
    
    api_key = os.environ.get("OPENAI_API_KEY", "")
    
    if api_key and api_key != "your_api_key_here":
        client = OpenAI(api_key=api_key)
        gpt_enabled = True
    else:
        gpt_enabled = False
except ImportError:
    gpt_enabled = False

@app.route("/explain-gpt", methods=["POST"])
def explain_idea_gpt():
    """Explain idea using GPT (if available)"""
    if not gpt_enabled:
        return jsonify({
            "explanation": explain_idea(request.json.get("idea", "")),
            "source": "local"
        })
    
    try:
        data = request.json
        idea = data.get("idea", "").strip()
        
        if not idea:
            return jsonify({"explanation": "Please provide an idea."}), 400
        
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {
                    "role": "system",
                    "content": "You are a business idea expert. Provide practical, detailed explanations."
                },
                {
                    "role": "user",
                    "content": f"Explain this idea in detail with features, benefits, and how to implement: {idea}"
                }
            ],
            max_tokens=500,
            temperature=0.7
        )
        
        explanation = response.choices[0].message.content
        return jsonify({"explanation": explanation, "source": "gpt"})
    
    except Exception as e:
        print(f"Error in /explain-gpt: {str(e)}")
        return jsonify({
            "explanation": explain_idea(request.json.get("idea", "")),
            "source": "local",
            "error": "GPT unavailable, using local explanation"
        })

# Error handlers
@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({"error": "Endpoint not found"}), 404

@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return jsonify({"error": "Internal server error"}), 500

if __name__ == "__main__":
    # Run the Flask app
    app.run(debug=True, host="localhost", port=5000)