let currentStep = 1;
const totalSteps = 7;
const userFacts = {};

// Course mappings
const facultyCourses = {
    "Medicine & Health Sciences": ["General Surgery", "Dentistry", "Nursing", "Pharmacy", "Optometry"],
    "Business & Economics": ["Finance & Accounting", "Marketing", "Human Resources", "Economics"],
    "Engineering": ["Civil Engineering", "Mechanical Engineering", "Electrical Engineering", "Software Engineering"],
    "Computing & IT": ["Computer Science", "Cybersecurity", "Data Science", "IT Management"],
    "Hospitality & Tourism": ["Culinary Arts", "Hotel Management", "Tourism & Travel", "Event Management"],
    "Education & Arts": ["Graphic Design", "Literature & Linguistics", "History & Sociology", "Special Education"],
    "Law & Justice": ["Corporate Law", "Criminal Justice", "International Law", "Paralegal Studies"],
    "Agriculture & Environment": ["Agricultural Engineering", "Environmental Science", "Agribusiness", "Forestry"]
};

// Initialize Event Listeners
document.addEventListener('DOMContentLoaded', () => {
    attachListenersToStep(document.getElementById('step-1'));
    attachListenersToStep(document.getElementById('step-2'));
    attachListenersToStep(document.getElementById('step-3'));
    attachListenersToStep(document.getElementById('step-4'));
    attachListenersToStep(document.getElementById('step-6'));
    attachListenersToStep(document.getElementById('step-7'));
    updateProgressBar();
});

function attachListenersToStep(stepElement) {
    if (!stepElement) return;
    const buttons = stepElement.querySelectorAll('.option-btn');
    buttons.forEach(btn => {
        btn.addEventListener('click', handleOptionSelect);
    });
}

function updateProgressBar() {
    const progress = (currentStep / totalSteps) * 100;
    document.getElementById('progress-bar').style.width = `${progress}%`;
}

function handleOptionSelect(event) {
    const btn = event.target;
    const field = btn.getAttribute('data-field');
    const value = btn.getAttribute('data-value');

    // Save fact
    userFacts[field] = value;

    // Visual feedback
    const siblings = btn.closest('.options-grid').querySelectorAll('.option-btn');
    siblings.forEach(b => {
        b.style.borderColor = 'var(--card-border)';
        b.style.background = 'rgba(255, 255, 255, 0.05)';
    });
    btn.style.borderColor = 'var(--primary)';
    btn.style.background = 'rgba(255, 255, 255, 0.1)';

    // If step 4 (Faculty) is chosen, dynamically populate step 5
    if (field === 'field_of_study') {
        populateDynamicCourses(value);
    }

    // Move to next step automatically after a brief delay
    setTimeout(() => {
        nextStep();
    }, 400);
}

function populateDynamicCourses(faculty) {
    const courses = facultyCourses[faculty] || ["General Studies"];
    const container = document.getElementById('dynamic-courses');
    container.innerHTML = ''; // Clear old

    courses.forEach(course => {
        const btn = document.createElement('button');
        btn.className = 'option-btn';
        btn.setAttribute('data-value', course);
        btn.setAttribute('data-field', 'exact_degree');
        btn.innerText = course;
        btn.addEventListener('click', handleOptionSelect);
        container.appendChild(btn);
    });
}

function nextStep() {
    if (currentStep <= totalSteps) {
        document.getElementById(`step-${currentStep}`).classList.remove('active');
        currentStep++;
        
        if (currentStep <= totalSteps) {
            document.getElementById(`step-${currentStep}`).classList.add('active');
            updateProgressBar();
        } else {
            // Wizard complete, show loading and fetch results
            document.getElementById('step-loading').classList.add('active');
            document.getElementById('progress-bar').style.width = '100%';
            fetchRecommendation();
        }
    }
}

function prevStep() {
    if (currentStep > 1) {
        document.getElementById(`step-${currentStep}`).classList.remove('active');
        currentStep--;
        document.getElementById(`step-${currentStep}`).classList.add('active');
        updateProgressBar();
    }
}

async function fetchRecommendation() {
    try {
        const response = await fetch('/api/advise', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(userFacts)
        });
        
        const data = await response.json();
        
        // Simulate thinking time for better UX
        setTimeout(() => {
            showResults(data);
        }, 1500);
        
    } catch (error) {
        console.error('Error fetching recommendation:', error);
        alert('An error occurred while generating your recommendation. Please try again.');
        restartWizard();
    }
}

function showResults(data) {
    // Hide wizard, show results
    document.getElementById('wizard-container').classList.add('hidden');
    document.getElementById('step-loading').classList.remove('active');
    
    const resultsContainer = document.getElementById('results-container');
    resultsContainer.classList.remove('hidden');
    
    // Populate data
    document.getElementById('res-career').innerText = data.career_specialization;
    document.getElementById('res-reasoning').innerText = data.reasoning;
}

function restartWizard() {
    // Reset state
    currentStep = 1;
    for (let key in userFacts) delete userFacts[key];
    
    // Reset UI
    document.getElementById('results-container').classList.add('hidden');
    document.getElementById('wizard-container').classList.remove('hidden');
    
    document.querySelectorAll('.wizard-step').forEach(step => step.classList.remove('active'));
    document.getElementById('step-1').classList.add('active');
    
    document.querySelectorAll('.option-btn').forEach(b => {
        b.style.borderColor = 'var(--card-border)';
        b.style.background = 'rgba(255, 255, 255, 0.05)';
    });
    
    updateProgressBar();
}
