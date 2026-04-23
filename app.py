from flask import Flask, render_template, request, jsonify
import json
import os

app = Flask(__name__)

# Load Knowledge Base
KB_FILE = os.path.join(os.path.dirname(__file__), 'knowledge_base.json')

def load_knowledge_base():
    try:
        with open(KB_FILE, 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        return []

knowledge_base = load_knowledge_base()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/advise', methods=['POST'])
def advise():
    data = request.json
    
    # Inference Engine: Weighted Forward Chaining
    # We score each rule based on how many user facts match the rule conditions.
    # The rule with the highest score wins.
    
    best_match = None
    highest_score = -1
    
    for rule in knowledge_base:
        cond = rule['conditions']
        score = 0
        is_valid = True
        
        # If a rule has a condition, it MUST match for the rule to be considered valid for a score boost.
        # But we also have generic fallback rules (e.g., just field_of_study and exact_degree).
        for key, val in cond.items():
            if data.get(key) == val:
                score += 1
            else:
                is_valid = False
                break
                
        if is_valid and score > highest_score:
            highest_score = score
            best_match = rule['recommendation']
            
    if not best_match:
        # Absolute fallback
        best_match = {
            "career_specialization": "Interdisciplinary Strategic Consultant",
            "reasoning": "Based on your unique combination of background and interests, you are best suited for a flexible role that bridges multiple industries and skills."
        }
        
    return jsonify(best_match)

if __name__ == '__main__':
    app.run(debug=True)
