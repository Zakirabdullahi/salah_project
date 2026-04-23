# Rule-Based Expert System Assignment
**Project Title**: Advanced Universal Graduate Career Advisor

## 1. Aims and Objectives
The primary aim of this project is to develop a highly advanced, multi-variable Rule-Based Expert System. It acts as a comprehensive career advisor for university graduates across all major disciplines.

**Objectives:**
- To capture granular details from graduates: Education Level (Degree/Diploma), Work Experience, Employment Status, Broad Faculty, Exact Course/Degree, Professional Interests, and Preferred Work Environments.
- To implement a **Weighted Forward-Chaining Inference Engine** capable of handling hundreds of logical combinations and finding the "best fit" recommendation.
- To dynamically generate UI components based on user input, ensuring a personalized wizard flow.

## 2. Task Analysis
The system's architecture comprises three core modules:
1. **Knowledge Base (`knowledge_base.json`)**: Contains nearly 200 distinct rules systematically generated via a Python script (`generate_kb.py`). These rules cover numerous combinations of faculties, specific degrees (e.g., Surgery vs. Nursing under Medicine), education levels, and experience.
2. **Inference Engine (`app.py`)**: A Python (Flask) backend implementing a Weighted Forward-Chaining algorithm. Rather than requiring absolute perfect matches for all 7 variables (which is computationally rigid), the engine "scores" rules based on how many user facts match the rule's conditions. The rule with the highest match score is selected, enabling highly robust, fault-tolerant recommendations.
3. **Dynamic User Interface (`templates/index.html`, `static/script.js`)**: A 7-step interactive wizard featuring **Dynamic Branching**. When a user selects their broad Faculty (e.g., Engineering), the JavaScript dynamically injects the exact courses (e.g., Civil, Mechanical, Software) into the subsequent step.

## 3. System Manual
### Installation
1. Ensure Python 3.8+ is installed.
2. Navigate to the project directory: `cd salah_project`
3. Install required dependencies: `pip install -r requirements.txt`

### Running the Application
1. Start the Flask server by running: `python app.py`
2. Open a web browser and navigate to `http://127.0.0.1:5000/`.

### Using the System
1. **Step 1-3**: Select your Education Level, Work Experience, and Employment Status.
2. **Step 4**: Select your broad Faculty (e.g., Medicine, Business).
3. **Step 5**: Based on your Faculty choice, select your Exact Course (e.g., Dentistry).
4. **Step 6-7**: Select your professional interest and work environment.
5. The system's algorithm will score the facts against its 195-rule knowledge base and return the most precise Career Specialization possible.
