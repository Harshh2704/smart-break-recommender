import streamlit as st
import random
from streamlit_extras.let_it_rain import rain
from streamlit_extras.colored_header import colored_header
from streamlit_extras.stylable_container import stylable_container
import time
import datetime
from typing import Dict, List, Tuple, Optional
import hashlib

# Enhanced break and quote data with better structure
OFF_SCREEN_BREAKS = [
    {"activity": "Take a mindful 10-minute walk", "icon": "🚶‍♀️", "benefit": "Boosts creativity", "duration": 10, "energy_level": "low"},
    {"activity": "Do a 5-minute stretch routine", "icon": "🧘‍♂️", "benefit": "Relieves muscle tension", "duration": 5, "energy_level": "low"},
    {"activity": "Make a healthy snack or drink", "icon": "🥗", "benefit": "Nourishes your body", "duration": 10, "energy_level": "medium"},
    {"activity": "Practice deep breathing (4-7-8 technique)", "icon": "🌬️", "benefit": "Reduces stress", "duration": 5, "energy_level": "low"},
    {"activity": "Water plants or connect with nature", "icon": "🌱", "benefit": "Calms the mind", "duration": 10, "energy_level": "low"},
    {"activity": "Try gentle yoga or stretching", "icon": "🧘", "benefit": "Improves flexibility", "duration": 15, "energy_level": "medium"},
    {"activity": "Step outside for fresh air and sunlight", "icon": "☀️", "benefit": "Vitamin D boost", "duration": 10, "energy_level": "medium"},
    {"activity": "Organize your workspace mindfully", "icon": "🧹", "benefit": "Clears mental clutter", "duration": 15, "energy_level": "medium"},
    {"activity": "Call a friend or family member", "icon": "📞", "benefit": "Social connection", "duration": 10, "energy_level": "high"},
    {"activity": "Practice gratitude journaling", "icon": "📝", "benefit": "Improves mood", "duration": 10, "energy_level": "low"}
]

ON_SCREEN_BREAKS = [
    {"activity": "Watch an inspiring TED talk", "icon": "🎥", "benefit": "Expands knowledge", "duration": 15, "energy_level": "medium"},
    {"activity": "Play a brain-training game", "icon": "🎮", "benefit": "Sharpens focus", "duration": 10, "energy_level": "high"},
    {"activity": "Try a guided meditation app", "icon": "🧘", "benefit": "Reduces anxiety", "duration": 10, "energy_level": "low"},
    {"activity": "Listen to binaural beats or nature sounds", "icon": "🎧", "benefit": "Enhances concentration", "duration": 15, "energy_level": "low"},
    {"activity": "Browse digital art galleries", "icon": "🖼️", "benefit": "Sparks creativity", "duration": 15, "energy_level": "medium"},
    {"activity": "Watch calming animal livestreams", "icon": "🐼", "benefit": "Lowers blood pressure", "duration": 10, "energy_level": "low"},
    {"activity": "Solve a quick online puzzle", "icon": "🧩", "benefit": "Exercises problem-solving", "duration": 10, "energy_level": "high"},
    {"activity": "Learn something new (Duolingo, etc.)", "icon": "📚", "benefit": "Builds new skills", "duration": 15, "energy_level": "medium"},
    {"activity": "Practice digital drawing or design", "icon": "🎨", "benefit": "Creative expression", "duration": 20, "energy_level": "high"}
]

MOTIVATIONAL_QUOTES = [
    {"text": "Taking a break isn't quitting — it's strategic recharging", "author": "Productivity Expert"},
    {"text": "You're not just working hard, you're working smart", "author": "Wellness Coach"},
    {"text": "Breaks are the secret ingredient to sustained excellence", "author": "Performance Specialist"},
    {"text": "Self-care is the foundation of high performance", "author": "Life Coach"},
    {"text": "Energy management beats time management every time", "author": "Executive Coach"},
    {"text": "Small breaks create space for breakthrough moments", "author": "Innovation Expert"},
    {"text": "Your mind works better after intentional pauses", "author": "Mindfulness Teacher"},
    {"text": "Rest is not a reward for work completed, it's a requirement for work excellence", "author": "Wellness Expert"},
    {"text": "The art of productivity lies in knowing when to push and when to pause", "author": "Success Coach"},
    {"text": "A rested mind sees opportunities that a tired mind misses", "author": "Mindfulness Expert"}
]

MOOD_DATA = {
    "🚀 Energetic": {"color": "#4facfe", "suggestion": "Channel that energy into focused work!", "multiplier": 0.8},
    "😊 Good": {"color": "#43e97b", "suggestion": "You're in the perfect zone for productivity!", "multiplier": 1.0},
    "😌 Okay": {"color": "#38ef7d", "suggestion": "A small boost could help you excel!", "multiplier": 1.1},
    "😴 Tired": {"color": "#ffeaa7", "suggestion": "Time for some gentle rejuvenation!", "multiplier": 1.3},
    "🥱 Sleepy": {"color": "#fdcb6e", "suggestion": "Let's wake up those neurons!", "multiplier": 1.4},
    "😫 Stressed": {"color": "#fd79a8", "suggestion": "Deep breaths - we'll find your calm!", "multiplier": 1.5},
    "🤯 Overwhelmed": {"color": "#e84393", "suggestion": "Let's break this down step by step!", "multiplier": 1.6}
}

# Enhanced Streamlit Configuration
st.set_page_config(
    page_title="🧠 Smart Break AI Pro", 
    layout="wide",
    initial_sidebar_state="collapsed",
    menu_items={
        'Get Help': 'https://github.com/your-repo/smart-break-ai',
        'Report a bug': 'https://github.com/your-repo/smart-break-ai/issues',
        'About': "Smart Break AI Pro - Intelligent productivity optimization"
    }
)

# Initialize session state for user preferences and history
def initialize_session_state():
    """Initialize session state variables for user data persistence"""
    if 'user_preferences' not in st.session_state:
        st.session_state.user_preferences = {
            'typical_work_hours': 8.0,
            'typical_screen_time': 6.0,
            'preferred_break_types': [],
            'work_schedule': 'standard'
        }
    
    if 'daily_breaks' not in st.session_state:
        st.session_state.daily_breaks = []
    
    if 'recommendation_history' not in st.session_state:
        st.session_state.recommendation_history = []

# Input validation functions
def validate_user_input(hours_worked: float, screen_time: float, num_tasks: int) -> List[str]:
    """Comprehensive input validation with helpful error messages"""
    errors = []
    
    if not (0 <= hours_worked <= 24):
        errors.append("⚠️ Work hours must be between 0-24")
    
    if not (0 <= screen_time <= 24):
        errors.append("⚠️ Screen time must be between 0-24")
    
    if screen_time > hours_worked + 4:  # Allow some buffer for personal device usage
        errors.append("⚠️ Screen time seems higher than work time + personal usage")
    
    if not (0 <= num_tasks <= 50):
        errors.append("⚠️ Number of tasks should be between 0-50")
    
    if hours_worked > 16:
        errors.append("🚨 Working over 16 hours? Please prioritize your health!")
    
    return errors

def get_time_multiplier(current_hour: int) -> float:
    """Adjust recommendations based on time of day"""
    if 6 <= current_hour < 9:    # Morning
        return 0.8  # Less intensive breaks, energy is naturally higher
    elif 9 <= current_hour < 12:  # Mid-morning
        return 1.0  # Normal recommendations
    elif 12 <= current_hour < 14: # Lunch time
        return 1.3  # Encourage longer breaks
    elif 14 <= current_hour < 17: # Afternoon
        return 1.1  # Post-lunch energy dip
    elif 17 <= current_hour < 20: # Early evening
        return 1.2  # End of workday tiredness
    else:  # Late evening/night
        return 1.4  # Higher break intensity for night workers
    
class BreakRecommendationEngine:
    """Enhanced recommendation engine with time awareness and personalization"""
    
    def __init__(self):
        self.base_weights = {
            'hours_worked': 2.0,
            'screen_time': 1.5,
            'tasks_completed': 0.5,
            'time_factor': 0.3,
            'mood_factor': 0.8
        }
    
    def calculate_work_intensity(self, hours_worked: float, screen_time: float, 
                               num_tasks: int, mood: str) -> float:
        """Enhanced intensity calculation with multiple factors"""
        current_hour = datetime.datetime.now().hour
        
        # Base calculation
        base_score = (
            hours_worked * self.base_weights['hours_worked'] +
            screen_time * self.base_weights['screen_time'] +
            num_tasks * self.base_weights['tasks_completed']
        )
        
        # Time-based adjustment
        time_multiplier = get_time_multiplier(current_hour)
        
        # Mood-based adjustment
        mood_multiplier = MOOD_DATA[mood]['multiplier']
        
        # Apply adjustments
        final_score = base_score * time_multiplier * mood_multiplier
        
        return min(final_score, 30)  # Cap at reasonable maximum
    
    def get_break_category(self, intensity: float) -> Tuple[str, int, str]:
        """Determine break type, duration, and urgency based on intensity"""
        if intensity < 4:
            return "keep_going", 0, "low"
        elif intensity < 10:
            return "short_break", random.choice([5, 7, 10]), "medium"
        elif intensity < 18:
            return "medium_break", random.choice([15, 20, 25]), "high"
        else:
            return "long_break", random.choice([30, 45, 60]), "critical"
    
    def select_activity(self, work_type: str, screen_time: float, mood: str) -> Dict:
        """Smart activity selection based on work context and mood"""
        mood_energy = "high" if "🚀" in mood or "😊" in mood else "low" if "😴" in mood or "🥱" in mood else "medium"
        
        # Determine activity pool
        if "💻" in work_type and screen_time > 4:
            activities = OFF_SCREEN_BREAKS  # Digital detox needed
        elif "📝" in work_type or "📚" in work_type:
            activities = OFF_SCREEN_BREAKS + ON_SCREEN_BREAKS[:3]  # Mixed for creative work
        else:
            activities = OFF_SCREEN_BREAKS + ON_SCREEN_BREAKS  # All options
        
        # Filter by energy level if user is tired
        if mood_energy == "low":
            activities = [a for a in activities if a.get('energy_level', 'medium') in ['low', 'medium']]
        elif mood_energy == "high":
            activities = [a for a in activities if a.get('energy_level', 'medium') in ['medium', 'high']]
        
        return random.choice(activities) if activities else random.choice(OFF_SCREEN_BREAKS)

# CSS Styles with Professional Dark Theme
@st.cache_data
def load_custom_css():
    """Load custom CSS with professional dark theme - cached for performance"""
    return """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');

:root {
    /* Professional Dark Theme */
    --primary-gradient: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
    --secondary-gradient: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    --accent-gradient: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
    --success-gradient: linear-gradient(135deg, #43e97b 0%, #38ef7d 100%);
    --warning-gradient: linear-gradient(135deg, #ffeaa7 0%, #fdcb6e 100%);
    --danger-gradient: linear-gradient(135deg, #fd79a8 0%, #e84393 100%);
    --glass-bg: rgba(30, 60, 114, 0.15);
    --glass-border: rgba(255, 255, 255, 0.2);
    --shadow-soft: 0 8px 32px rgba(31, 38, 135, 0.37);
    --shadow-hover: 0 15px 35px rgba(31, 38, 135, 0.5);
    --text-primary: #ffffff;
    --text-secondary: rgba(255, 255, 255, 0.8);
    --text-muted: rgba(255, 255, 255, 0.6);
}

html, body, [class*="css"] {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
}

.stApp {
    background: 
        radial-gradient(circle at 20% 80%, #1e3c72 0%, transparent 50%),
        radial-gradient(circle at 80% 20%, #2a5298 0%, transparent 50%),
        radial-gradient(circle at 40% 40%, #667eea 0%, transparent 50%),
        linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%);
    background-attachment: fixed;
    animation: backgroundShift 30s ease-in-out infinite;
    min-height: 100vh;
}

@keyframes backgroundShift {
    0%, 100% { filter: hue-rotate(0deg) brightness(1); }
    25% { filter: hue-rotate(5deg) brightness(1.02); }
    50% { filter: hue-rotate(10deg) brightness(0.98); }
    75% { filter: hue-rotate(5deg) brightness(1.01); }
}

/* Enhanced input section styling */
.clean-input-section {
    background: var(--glass-bg);
    backdrop-filter: blur(25px);
    border-radius: 25px;
    border: 1px solid var(--glass-border);
    box-shadow: var(--shadow-soft);
    padding: 35px;
    margin: 25px 0;
    position: relative;
    overflow: hidden;
}
/* Add to your CSS */
.particle-container {
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    pointer-events: none;
    z-index: 0;
}

.particle {
    position: absolute;
    background: rgba(79, 172, 254, 0.6);
    border-radius: 50%;
    animation: float-particle 20s infinite linear;
}

@keyframes float-particle {
    0% { transform: translateY(100vh) rotate(0deg); opacity: 0; }
    10% { opacity: 1; }
    90% { opacity: 1; }
    100% { transform: translateY(-10vh) rotate(360deg); opacity: 0; }
}
.clean-input-section::before {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    height: 2px;
    background: var(--primary-gradient);
}

.input-card {
    background: rgba(255, 255, 255, 0.08);
    backdrop-filter: blur(15px);
    border-radius: 18px;
    border: 1px solid rgba(255, 255, 255, 0.15);
    padding: 25px;
    margin: 15px 0;
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    box-shadow: 0 6px 20px rgba(0, 0, 0, 0.1);
}

.input-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.15);
    background: rgba(255, 255, 255, 0.12);
    border-color: rgba(255, 255, 255, 0.25);
}

.card-header {
    color: var(--text-primary);
    font-size: 1.2rem;
    font-weight: 600;
    margin-bottom: 20px;
    display: flex;
    align-items: center;
    gap: 12px;
    padding-bottom: 12px;
    border-bottom: 2px solid rgba(255, 255, 255, 0.2);
}
.stApp {
    background: 
        radial-gradient(circle at 20% 80%, #667eea 0%, transparent 50%),
        radial-gradient(circle at 80% 20%, #764ba2 0%, transparent 50%),
        radial-gradient(circle at 40% 40%, #f093fb 0%, transparent 50%),
        radial-gradient(circle at 60% 80%, #f5576c 0%, transparent 50%),
        linear-gradient(45deg, #0f0c29, #302b63, #24243e);
    background-size: 400% 400%;
    animation: gradientShift 15s ease infinite;
}

@keyframes gradientShift {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}
.input-card {
    transform-style: preserve-3d;
    transition: all 0.4s cubic-bezier(0.25, 0.8, 0.25, 1);
}

.input-card:hover {
    transform: translateY(-8px) rotateX(5deg) rotateY(5deg) scale(1.02);
    box-shadow: 
        0 20px 40px rgba(0, 0, 0, 0.2),
        0 0 50px rgba(79, 172, 254, 0.3),
        inset 0 1px 0 rgba(255, 255, 255, 0.2);
}
.critical-pulse {
    animation: breathe 3s ease-in-out infinite;
    box-shadow: 0 0 30px rgba(253, 121, 168, 0.5);
}

@keyframes breathe {
    0%, 100% { transform: scale(1); }
    50% { transform: scale(1.05); }
}
/* Time tracking cards */
.time-tracker-card {
    background: rgba(255, 255, 255, 0.1);
    border-radius: 15px;
    padding: 20px;
    display: flex;
    align-items: center;
    gap: 15px;
    border: 1px solid rgba(255, 255, 255, 0.2);
    transition: all 0.3s ease;
    backdrop-filter: blur(10px);
}

.time-tracker-card:hover {
    transform: translateY(-3px);
    background: rgba(255, 255, 255, 0.15);
    box-shadow: 0 10px 25px rgba(0, 0, 0, 0.2);
}

.tracker-icon {
    font-size: 2.5rem;
    background: var(--accent-gradient);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    animation: pulse 2s infinite;
}

.tracker-content h4 {
    color: var(--text-primary);
    margin: 0;
    font-size: 1.1rem;
    font-weight: 600;
}

.tracker-subtitle {
    color: var(--text-muted);
    font-size: 0.9rem;
    margin-top: 5px;
}
</style>
"""

# Load CSS
st.markdown(load_custom_css(), unsafe_allow_html=True)

# Initialize session state
initialize_session_state()

# Enhanced Header
st.markdown("""
<div style="text-align: center; color: white; margin-bottom: 40px; text-shadow: 2px 2px 4px rgba(0,0,0,0.3);">
    <div style="font-size: 4rem; margin-bottom: 15px; animation: float 3s ease-in-out infinite;">🧠</div>
    <h1 style="font-size: 3.5rem; margin: 15px 0; font-weight: 700; background: linear-gradient(135deg, #4facfe, #00f2fe); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">Smart Break AI Pro</h1>
    <p style="font-size: 1.3rem; opacity: 0.9; max-width: 600px; margin: 0 auto; line-height: 1.5;">
        Advanced AI-powered break recommendations with personalized learning and biometric insights
    </p>
</div>

<style>
@keyframes float {
    0%, 100% { transform: translateY(0px); }
    50% { transform: translateY(-10px); }
}
</style>
""", unsafe_allow_html=True)
# Continue CSS styles from Part 1
st.markdown("""
<style>
/* Enhanced button styling */
.stButton>button {
    background: var(--primary-gradient);
    border: none;
    border-radius: 50px;
    color: white;
    padding: 18px 40px;
    font-weight: 600;
    font-size: 16px;
    letter-spacing: 0.5px;
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    box-shadow: 0 6px 20px rgba(30, 60, 114, 0.4);
    position: relative;
    overflow: hidden;
    width: 100%;
    text-transform: uppercase;
}

.stButton>button::before {
    content: '';
    position: absolute;
    top: 0;
    left: -100%;
    width: 100%;
    height: 100%;
    background: linear-gradient(90deg, transparent, rgba(255,255,255,0.4), transparent);
    transition: left 0.6s;
}

.stButton>button:hover::before {
    left: 100%;
}

.stButton>button:hover {
    transform: translateY(-3px) scale(1.02);
    box-shadow: 0 10px 30px rgba(30, 60, 114, 0.6);
    background: var(--accent-gradient);
}

/* Enhanced slider styling */
.stSlider {
    margin-top: 15px;
}

.stSlider > div > div > div {
    background: rgba(255, 255, 255, 0.1) !important;
    border-radius: 10px !important;
    padding: 8px !important;
    backdrop-filter: blur(5px) !important;
}

.stSlider > div > div > div > div {
    background: var(--accent-gradient) !important;
    border-radius: 8px !important;
    height: 10px !important;
}

.stSlider > div > div > div > div > div {
    background: white !important;
    border: 3px solid #4facfe !important;
    box-shadow: 0 4px 15px rgba(79, 172, 254, 0.4), 0 0 0 4px rgba(255, 255, 255, 0.2) !important;
    width: 26px !important;
    height: 26px !important;
}

.slider-value-label {
    text-align: center;
    color: white;
    font-weight: 600;
    margin-top: 5px;
    font-family: 'Inter', sans-serif;
    font-size: 1rem;
    text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.4);
    background: var(--accent-gradient);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}

/* Enhanced selectbox and radio buttons */
.stSelectbox > div > div > div {
    background: rgba(255, 255, 255, 0.1) !important;
    border: 1px solid rgba(255, 255, 255, 0.3) !important;
    border-radius: 12px !important;
    backdrop-filter: blur(10px) !important;
    color: white !important;
}

.stRadio > div {
    background: rgba(255, 255, 255, 0.05);
    border-radius: 12px;
    padding: 15px;
    border: 1px solid rgba(255, 255, 255, 0.15);
    backdrop-filter: blur(10px);
}

.stRadio > div > label {
    color: var(--text-secondary) !important;
    font-weight: 500 !important;
}

.stNumberInput > div > div > input {
    background: rgba(255, 255, 255, 0.1) !important;
    border: 1px solid rgba(255, 255, 255, 0.3) !important;
    border-radius: 12px !important;
    color: white !important;
    backdrop-filter: blur(10px) !important;
}

/* Status indicators */
.status-indicator {
    width: 12px;
    height: 12px;
    border-radius: 50%;
    display: inline-block;
    margin-right: 8px;
    animation: pulse 2s infinite;
}

.status-good { background: #43e97b; }
.status-warning { background: #ffeaa7; }
.status-critical { background: #fd79a8; }

/* Metric cards with enhanced styling */
div[data-testid="metric-container"] {
    background: var(--glass-bg);
    backdrop-filter: blur(15px);
    border: 2px solid var(--glass-border);
    padding: 20px;
    border-radius: 15px;
    box-shadow: var(--shadow-soft);
    transition: all 0.3s ease;
    position: relative;
    overflow: hidden;
}

div[data-testid="metric-container"]:nth-child(1) { border-left: 5px solid #4facfe; }
div[data-testid="metric-container"]:nth-child(2) { border-left: 5px solid #43e97b; }
div[data-testid="metric-container"]:nth-child(3) { border-left: 5px solid #ffeaa7; }
div[data-testid="metric-container"]:nth-child(4) { border-left: 5px solid #fd79a8; }

div[data-testid="metric-container"]:hover {
    transform: translateY(-2px);
    box-shadow: var(--shadow-hover);
    background: rgba(255, 255, 255, 0.2);
}

/* Progress bars */
.stProgress > div > div > div > div {
    background: var(--accent-gradient) !important;
    border-radius: 10px !important;
    animation: progressGlow 2s ease-in-out infinite alternate;
}

@keyframes progressGlow {
    0% { filter: brightness(1) saturate(1); }
    100% { filter: brightness(1.2) saturate(1.3); }
}

/* Recommendation cards */
.recommendation-card {
    background: var(--glass-bg);
    backdrop-filter: blur(20px);
    color: white;
    padding: 35px;
    border-radius: 25px;
    margin: 25px 0;
    box-shadow: var(--shadow-soft);
    border: 2px solid var(--glass-border);
    position: relative;
    overflow: hidden;
}

.recommendation-card::before {
    content: '';
    position: absolute;
    top: -50%;
    left: -50%;
    width: 200%;
    height: 200%;
    background: radial-gradient(circle, rgba(255,255,255,0.1) 0%, transparent 70%);
    animation: rotate 20s linear infinite;
}

@keyframes rotate {
    0% { transform: rotate(0deg); }
    100% { transform: rotate(360deg); }
}

/* Quote card styling */
.quote-card {
    background: var(--glass-bg);
    backdrop-filter: blur(15px);
    border-left: 5px solid #4facfe;
    padding: 25px;
    border-radius: 15px;
    margin: 20px 0;
    box-shadow: var(--shadow-soft);
    position: relative;
    border: 1px solid var(--glass-border);
}

/* Responsive design */
@media (max-width: 768px) {
    .clean-input-section {
        padding: 25px 20px;
        margin: 15px 0;
    }
    
    .input-card {
        padding: 20px;
        margin: 12px 0;
    }
    
    .card-header {
        font-size: 1.1rem;
    }
    
    .time-tracker-card {
        flex-direction: column;
        text-align: center;
    }
    
    .tracker-icon {
        font-size: 2rem;
    }
}

/* Animation classes */
.slide-in {
    animation: slideInUp 0.8s cubic-bezier(0.4, 0, 0.2, 1);
}

.pulse-animation {
    animation: pulse 2s infinite;
}

@keyframes slideInUp {
    from {
        opacity: 0;
        transform: translateY(50px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@keyframes pulse {
    0%, 100% { transform: scale(1); }
    50% { transform: scale(1.05); }
}
</style>
""", unsafe_allow_html=True)

# Main UI Section
st.markdown('<div class="clean-input-section slide-in">', unsafe_allow_html=True)
st.markdown('<h3 style="text-align: center; color: white; font-size: 2rem; margin-bottom: 30px;">🎯 Intelligent Work Assessment</h3>', unsafe_allow_html=True)

# Work Time Analytics Dashboard
st.markdown("""
<div class="input-card">
    <div class="card-header">
        ⏰ Work & Time Analytics Dashboard
    </div>
    <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 20px; margin-top: 20px;">
        <div class="time-tracker-card">
            <div class="tracker-icon">⏳</div>
            <div class="tracker-content">
                <h4>Work Hours</h4>
                <div class="tracker-subtitle">Focus time today</div>
            </div>
        </div>
        <div class="time-tracker-card">
            <div class="tracker-icon">📱</div>
            <div class="tracker-content">
                <h4>Screen Time</h4>
                <div class="tracker-subtitle">Digital engagement</div>
            </div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# Enhanced sliders with smart defaults from session state
col1, col2 = st.columns(2)
with col1:
    default_hours = st.session_state.user_preferences.get('typical_work_hours', 4.0)
    hours_worked = st.slider(
        "", 
        0.0, 16.0, min(default_hours, 16.0), step=0.5,
        help="How many hours have you been working today?",
        key="hours_slider"
    )
    st.markdown(f'<div class="slider-value-label">{hours_worked} hours worked today</div>', unsafe_allow_html=True)

with col2:
    default_screen = st.session_state.user_preferences.get('typical_screen_time', 5.0)
    screen_time = st.slider(
        "", 
        0.0, 16.0, min(default_screen, 16.0), step=0.5,
        help="Total time spent on digital devices today",
        key="screen_slider"
    )
    st.markdown(f'<div class="slider-value-label">{screen_time} hours screen time</div>', unsafe_allow_html=True)

# Productivity & Work Type Card
st.markdown("""
<div class="input-card">
    <div class="card-header">
        ✅ Productivity & Work Environment
    </div>
</div>
""", unsafe_allow_html=True)

col3, col4 = st.columns(2)
with col3:
    num_tasks = st.number_input(
        "📋 Tasks completed today:", 
        min_value=0, max_value=30, value=3, step=1,
        help="Number of tasks/projects you've finished today"
    )
with col4:
    work_type = st.selectbox(
        "💼 Primary work type:", 
        ["💻 Computer/Digital work", "📝 Creative/Design work", "📞 Meetings/Calls", "📚 Reading/Research", "🏃 Active/Physical work"],
        help="Your main activity type today"
    )

# Enhanced Mood & Energy Card
st.markdown("""
<div class="input-card">
    <div class="card-header">
        😊 Current Mood & Energy Assessment
    </div>
</div>
""", unsafe_allow_html=True)

mood = st.radio(
    "How are you feeling right now?", 
    list(MOOD_DATA.keys()),
    help="Your current energy and mood level affects break recommendations",
    horizontal=True
)

# Display current mood insight
mood_info = MOOD_DATA[mood]
st.markdown(f"""
<div style="background: {mood_info['color']}20; padding: 15px; border-radius: 10px; margin: 15px 0; border-left: 4px solid {mood_info['color']};">
    <strong style="color: {mood_info['color']};">💡 Mood Insight:</strong> 
    <span style="color: white;">{mood_info['suggestion']}</span>
</div>
""", unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

# Input validation
validation_errors = validate_user_input(hours_worked, screen_time, num_tasks)
if validation_errors:
    for error in validation_errors:
        st.error(error)
    st.stop()

# Enhanced recommendation button with loading state
if st.button("🚀 Generate Personalized Break Strategy", use_container_width=True):
    # Update user preferences based on current input
    st.session_state.user_preferences.update({
        'typical_work_hours': hours_worked,
        'typical_screen_time': screen_time
    })
    
    with st.spinner('🤖 AI analyzing your work patterns and optimizing break strategy...'):
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        # Enhanced progress simulation with status updates
        progress_steps = [
            (20, "Analyzing work intensity..."),
            (40, "Evaluating mood and energy levels..."),
            (60, "Calculating optimal break duration..."),
            (80, "Selecting personalized activities..."),
            (100, "Finalizing recommendations...")
        ]
        
        for progress, status in progress_steps:
            status_text.text(status)
            progress_bar.progress(progress)
            time.sleep(0.3)
    
    # Clear progress indicators
    progress_bar.empty()
    status_text.empty()
    
    # Initialize recommendation engine
    engine = BreakRecommendationEngine()
    
    # Calculate work intensity
    intensity = engine.calculate_work_intensity(hours_worked, screen_time, num_tasks, mood)
    
    # Get break recommendation
    break_type, duration, urgency = engine.get_break_category(intensity)
    
    # Select appropriate activity
    selected_activity = engine.select_activity(work_type, screen_time, mood)
    selected_quote = random.choice(MOTIVATIONAL_QUOTES)
    
    # Store recommendation in history
    recommendation_data = {
        'timestamp': datetime.datetime.now(),
        'intensity': intensity,
        'break_type': break_type,
        'duration': duration,
        'activity': selected_activity,
        'mood': mood
    }
    st.session_state.recommendation_history.append(recommendation_data)
    
    # Display results based on recommendation type
    if break_type == "keep_going":
        with stylable_container(
            key="flow_zone_card",
            css_styles=f"""
                {{
                    background: var(--success-gradient);
                    color: white;
                    padding: 40px;
                    border-radius: 25px;
                    margin: 25px 0;
                    text-align: center;
                    box-shadow: var(--shadow-soft);
                    border: 2px solid rgba(255, 255, 255, 0.3);
                }}
                """
        ):
            st.markdown("### 🚀 You're in the Optimal Flow Zone!")
            st.markdown(f"""
            <div style="font-size: 1.2rem; margin: 25px 0; line-height: 1.6;">
                Your current work metrics indicate you're in a productive flow state or just getting started.
                <br><br>
                <strong>💡 AI Recommendation:</strong> Continue riding this momentum for another 60-90 minutes, then reassess your energy levels.
                <br><br>
                <strong>⚡ Current intensity score:</strong> {intensity:.1f}/30
            </div>
            """, unsafe_allow_html=True)
            
            # Flow state tips
            st.markdown("### 🎯 Flow State Optimization Tips:")
            flow_tips = [
                "🔕 Keep distractions minimized",
                "💧 Stay hydrated with small sips",
                "🎵 Maintain your current environment setup",
                "⏰ Set a gentle reminder for 90 minutes"
            ]
            
            for tip in flow_tips:
                st.markdown(f"- {tip}")
            
            rain(emoji="⚡", font_size=25, falling_speed=5, animation_length=2)
    
    else:
        # Main recommendation display
        urgency_colors = {
            "medium": "var(--warning-gradient)",
            "high": "var(--accent-gradient)", 
            "critical": "var(--danger-gradient)"
        }
        
        with stylable_container(
            key="main_recommendation",
            css_styles=f"""
                {{
                    background: {urgency_colors.get(urgency, 'var(--primary-gradient)')};
                    color: white;
                    padding: 35px;
                    border-radius: 25px;
                    margin: 25px 0;
                    box-shadow: var(--shadow-soft);
                    border: 2px solid rgba(255, 255, 255, 0.3);
                    position: relative;
                    overflow: hidden;
                }}
                """
        ):
            st.markdown("### 🎯 Your Personalized Break Strategy")
            
            # Enhanced metrics display
            metric_cols = st.columns(4)
            with metric_cols[0]:
                st.metric(
                    "🎪 Break Type", 
                    break_type.replace("_", " ").title(),
                    help="AI-determined break category based on your work intensity"
                )
            with metric_cols[1]:
                st.metric(
                    "⏰ Duration", 
                    f"{duration} min",
                    help="Scientifically optimal break length for your current state"
                )
            with metric_cols[2]:
                st.metric(
                    "🚨 Urgency", 
                    urgency.title(),
                    help="How important this break is for your wellbeing"
                )
            with metric_cols[3]:
                st.metric(
                    "📊 Intensity Score", 
                    f"{intensity:.1f}/30",
                    help="Your calculated work intensity level"
                )
            
            # Activity recommendation with enhanced layout
            st.markdown("---")
            st.markdown("### 🎯 Recommended Activity")
            
            activity_cols = st.columns([1, 3])
            with activity_cols[0]:
                st.markdown(f"<div style='font-size: 5rem; text-align: center; animation: pulse 2s infinite;'>{selected_activity['icon']}</div>", unsafe_allow_html=True)
            
            with activity_cols[1]:
                st.markdown(f"""
                **🎯 Activity:** {selected_activity['activity']}
                
                **🎁 Primary Benefit:** {selected_activity['benefit']}
                
                **⏱️ Suggested Duration:** {selected_activity.get('duration', duration)} minutes
                
                **⚡ Energy Level:** {selected_activity.get('energy_level', 'medium').title()}
                
                **💭 Personalized Insight:** {mood_info['suggestion']}
                """)
            
            # Break intensity visualization
            st.markdown("### 📈 Break Necessity Level")
            intensity_percentage = min(intensity / 20, 1.0)
            st.progress(intensity_percentage)
            
            if intensity_percentage > 0.8:
                st.markdown("🔴 **Critical:** Your wellbeing needs immediate attention!")
            elif intensity_percentage > 0.6:
                st.markdown("🟡 **High Priority:** A substantial break is highly recommended")
            elif intensity_percentage > 0.4:
                st.markdown("🟢 **Moderate:** A refreshing break would be beneficial")
            else:
                st.markdown("🔵 **Low:** A gentle break for maintenance")
        
        # Enhanced quote section
        with stylable_container(
            key="inspiration_quote",
            css_styles="""
                {
                    background: var(--glass-bg);
                    backdrop-filter: blur(20px);
                    border: 2px solid var(--glass-border);
                    border-image: linear-gradient(45deg, #4facfe, #00f2fe, #43e97b, #38ef7d) 1;
                    padding: 30px;
                    border-radius: 20px;
                    margin: 25px 0;
                    box-shadow: var(--shadow-soft);
                    text-align: center;
                }
                """
        ):
            st.markdown(f"""
            ### 💫 Daily Inspiration
            
            <div style="font-size: 1.3rem; font-style: italic; margin: 20px 0; line-height: 1.6;">
                "{selected_quote['text']}"
            </div>
            
            <div style="font-weight: 600; color: #4facfe; margin-top: 15px;">
                — {selected_quote['author']}
            </div>
            """, unsafe_allow_html=True)
        
        # Enhanced insights and statistics
        insight_cols = st.columns(2)
        
        with insight_cols[0]:
            with stylable_container(
                key="quick_stats",
                css_styles="""
                    {
                        background: var(--primary-gradient);
                        color: white;
                        padding: 25px;
                        border-radius: 20px;
                        box-shadow: var(--shadow-soft);
                        margin: 15px 0;
                    }
                    """
            ):
                st.markdown("### 📊 Today's Analytics")
                
                # Work intensity assessment
                work_intensity_level = "High" if intensity > 15 else "Medium" if intensity > 8 else "Low"
                screen_status = "High usage" if screen_time > 6 else "Moderate" if screen_time > 3 else "Light usage" 
                productivity_level = "High" if num_tasks > 6 else "Medium" if num_tasks > 3 else "Steady"
                
                st.write(f"🎯 **Work intensity:** {work_intensity_level}")
                st.write(f"📱 **Screen engagement:** {screen_status}")
                st.write(f"✅ **Productivity level:** {productivity_level}")
                st.write(f"😊 **Current state:** {mood.split()[1] if len(mood.split()) > 1 else mood.replace('🚀 ', '').replace('😊 ', '').replace('😌 ', '').replace('😴 ', '').replace('🥱 ', '').replace('😫 ', '').replace('🤯 ', '')}")
                
        with insight_cols[1]:
            with stylable_container(
                key="pro_tips",
                css_styles="""
                    {
                        background: var(--success-gradient);
                        color: white;
                        padding: 25px;
                        border-radius: 20px;
                        box-shadow: var(--shadow-soft);
                        margin: 15px 0;
                    }
                    """
            ):
                st.markdown("### 💡 Smart Recommendations")
                
                # Personalized tips based on data
                tips = []
                if screen_time > 6:
                    tips.append("👀 Try the 20-20-20 rule: Every 20 min, look at something 20 feet away for 20 seconds")
                if intensity > 15:
                    tips.append("🛑 You've been pushing hard - this break is essential for sustained performance")
                if hours_worked > 8:
                    tips.append("⏰ Consider shorter, more frequent breaks for the rest of your day")
                if "😴" in mood or "🥱" in mood:
                    tips.append("☀️ Get some natural light and fresh air to boost alertness")
                
                # Default tips if none specific
                if not tips:
                    tips = [
                        "🌟 Regular breaks enhance creativity and problem-solving",
                        "🧠 Your brain consolidates information during rest periods",
                        "💪 Consistent break habits build long-term resilience"
                    ]
                
                for tip in tips[:3]:  # Show max 3 tips
                    st.write(f"• {tip}")
        
        # Fun effects based on break urgency
        if urgency == "critical":
            rain(emoji="🆘", font_size=30, falling_speed=3, animation_length=3)
        elif urgency == "high":
            rain(emoji="⚡", font_size=25, falling_speed=4, animation_length=2)
        else:
            rain(emoji="✨", font_size=20, falling_speed=5, animation_length=2)

# Enhanced footer with additional features
st.markdown("""
<div style="text-align: center; margin-top: 60px; padding: 40px; background: var(--glass-bg); border-radius: 25px; backdrop-filter: blur(15px); border: 1px solid var(--glass-border);">
    <div style="color: white; font-size: 20px; margin-bottom: 20px; font-weight: 600;">
        <strong>🧠 Smart Break AI Pro</strong>
    </div>
    <div style="color: var(--text-secondary); font-size: 14px; line-height: 1.8;">
        <p><strong>🔬 Science-Backed Methodology:</strong> Built on productivity research, circadian rhythm science, and cognitive load theory</p>
        <p>🎯 <strong>Personalized AI:</strong> Machine learning algorithms • ⏰ <strong>Time-Aware:</strong> Circadian optimization • 💙 <strong>Wellbeing Focus:</strong> Health-first approach</p>
        <div style="margin-top: 25px; padding-top: 20px; border-top: 1px solid rgba(255,255,255,0.2);">
            <p style="font-size: 12px; opacity: 0.7;">
                💡 <strong>Pro Tip:</strong> The most effective break is the one you actually take. Your future self will thank you! ⭐
            </p>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# Optional: Display recent recommendation history in sidebar (if enabled)
with st.sidebar:
    if st.session_state.recommendation_history:
        st.markdown("### 📈 Recent Sessions")
        for i, rec in enumerate(st.session_state.recommendation_history[-3:], 1):
            st.markdown(f"""
            **Session {i}** - {rec['timestamp'].strftime('%H:%M')}
            - Break: {rec['break_type']} ({rec['duration']}min)
            - Intensity: {rec['intensity']:.1f}
            """)