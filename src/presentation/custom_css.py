"""
Custom CSS Styles for Streamlit Application.

This module provides additional CSS styling to enhance
the visual appearance of the application.

Usage:
    Import this module and call load_custom_css() in your Streamlit app.
"""


def get_custom_css() -> str:
    """
    Get the complete custom CSS for the application.
    
    Returns:
        str: CSS code as a string
    """
    return """
    <style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&display=swap');
    
    /* ============================================
       🎨 PREMIUM FITNESS COLOR SCHEME
       Primary: Electric Orange (#FF6B35)
       Secondary: Deep Purple (#6C63FF)
       Accent: Neon Cyan (#00F5D4)
       Dark: Midnight (#1A1A2E)
       Light: Snow (#F8F9FA)
       ============================================ */
    
    :root {
        --primary: #FF6B35;
        --primary-dark: #E55A2B;
        --primary-light: #FF8C61;
        --secondary: #6C63FF;
        --secondary-dark: #5A52D5;
        --secondary-light: #8B85FF;
        --accent: #00F5D4;
        --accent-dark: #00D4B8;
        --success: #00E676;
        --warning: #FFD93D;
        --danger: #FF5252;
        --dark: #1A1A2E;
        --dark-2: #16213E;
        --dark-3: #0F3460;
        --light: #F8F9FA;
        --light-2: #E9ECEF;
        --gray: #6C757D;
        --gradient-primary: linear-gradient(135deg, #FF6B35 0%, #FF8C61 50%, #FFB088 100%);
        --gradient-secondary: linear-gradient(135deg, #6C63FF 0%, #8B85FF 50%, #A5A0FF 100%);
        --gradient-accent: linear-gradient(135deg, #00F5D4 0%, #00E5FF 100%);
        --gradient-dark: linear-gradient(135deg, #1A1A2E 0%, #16213E 50%, #0F3460 100%);
        --gradient-fire: linear-gradient(135deg, #FF6B35 0%, #FF5252 50%, #FF1744 100%);
        --gradient-ocean: linear-gradient(135deg, #6C63FF 0%, #00F5D4 100%);
        --gradient-sunset: linear-gradient(135deg, #FF6B35 0%, #6C63FF 100%);
        --shadow-sm: 0 2px 8px rgba(0,0,0,0.08);
        --shadow-md: 0 4px 20px rgba(0,0,0,0.12);
        --shadow-lg: 0 8px 40px rgba(0,0,0,0.16);
        --shadow-glow: 0 0 30px rgba(255, 107, 53, 0.4);
        --shadow-glow-secondary: 0 0 30px rgba(108, 99, 255, 0.4);
        --shadow-glow-accent: 0 0 30px rgba(0, 245, 212, 0.4);
    }
    
    /* Global Styles */
    * {
        font-family: 'Poppins', sans-serif;
    }
    
    /* Streamlit overrides for dark theme feel */
    .stApp {
        background: linear-gradient(180deg, #0F0F1A 0%, #1A1A2E 50%, #16213E 100%);
    }
    
    .main .block-container {
        background: transparent;
    }
    
    /* Main container */
    .main {
        padding: 2rem;
        max-width: 1400px;
        margin: 0 auto;
    }
    
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }
    
    /* Header styling - Premium Glassmorphism */
    .header-container {
        background: linear-gradient(135deg, rgba(255, 107, 53, 0.9) 0%, rgba(108, 99, 255, 0.9) 100%);
        backdrop-filter: blur(20px);
        -webkit-backdrop-filter: blur(20px);
        padding: 3.5rem 2.5rem;
        border-radius: 24px;
        margin-bottom: 3rem;
        color: white;
        text-align: center;
        box-shadow: 0 8px 32px rgba(255, 107, 53, 0.3), 
                    0 0 60px rgba(108, 99, 255, 0.2),
                    inset 0 1px 0 rgba(255,255,255,0.2);
        border: 1px solid rgba(255, 255, 255, 0.1);
        position: relative;
        overflow: hidden;
    }
    
    .header-container::before {
        content: '';
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: radial-gradient(circle, rgba(255,255,255,0.1) 0%, transparent 70%);
        animation: shimmer 3s ease-in-out infinite;
    }
    
    @keyframes shimmer {
        0%, 100% { transform: rotate(0deg); }
        50% { transform: rotate(180deg); }
    }
    
    .header-title {
        font-size: 3.5rem;
        font-weight: 800;
        margin-bottom: 1rem;
        text-shadow: 3px 3px 6px rgba(0,0,0,0.3);
        letter-spacing: -1px;
        position: relative;
        z-index: 1;
    }
    
    .header-subtitle {
        font-size: 1.4rem;
        opacity: 0.95;
        font-weight: 400;
        position: relative;
        z-index: 1;
    }
    
    /* Card styling - Glassmorphism Dark */
    .card {
        background: rgba(26, 26, 46, 0.8);
        backdrop-filter: blur(20px);
        -webkit-backdrop-filter: blur(20px);
        padding: 2rem;
        border-radius: 20px;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3),
                    inset 0 1px 0 rgba(255,255,255,0.05);
        margin-bottom: 1.5rem;
        border: 1px solid rgba(255, 255, 255, 0.08);
        transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
    }
    
    .card:hover {
        transform: translateY(-4px);
        box-shadow: 0 12px 40px rgba(255, 107, 53, 0.2),
                    0 0 30px rgba(108, 99, 255, 0.1);
        border-color: rgba(255, 107, 53, 0.3);
    }
    
    /* Workout plan table */
    .workout-table {
        width: 100%;
        border-collapse: separate;
        border-spacing: 0;
        margin: 1.5rem 0;
        border-radius: 16px;
        overflow: hidden;
        box-shadow: 0 4px 24px rgba(0,0,0,0.2);
    }
    
    .workout-table th {
        background: linear-gradient(135deg, #FF6B35 0%, #6C63FF 100%);
        color: white;
        padding: 18px 20px;
        text-align: left;
        font-weight: 600;
        font-size: 0.9rem;
        text-transform: uppercase;
        letter-spacing: 1.5px;
    }
    
    .workout-table td {
        padding: 16px 20px;
        border-bottom: 1px solid rgba(255, 255, 255, 0.05);
        background: rgba(26, 26, 46, 0.9);
        color: #E9ECEF;
        transition: all 0.3s ease;
    }
    
    .workout-table tr:hover td {
        background: rgba(255, 107, 53, 0.15);
        color: white;
    }
    
    .workout-table tr:last-child td {
        border-bottom: none;
    }
    
    /* Metrics styling - Neon Glow Cards */
    .metric-card {
        background: rgba(26, 26, 46, 0.9);
        border: 1px solid rgba(255, 107, 53, 0.3);
        color: white;
        padding: 2.5rem 2rem;
        border-radius: 20px;
        text-align: center;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3),
                    0 0 40px rgba(255, 107, 53, 0.15);
        transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
        position: relative;
        overflow: hidden;
    }
    
    .metric-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 3px;
        background: linear-gradient(90deg, #FF6B35, #6C63FF, #00F5D4);
        background-size: 200% 100%;
        animation: gradient-flow 3s ease infinite;
    }
    
    @keyframes gradient-flow {
        0%, 100% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
    }
    
    .metric-card:hover {
        transform: translateY(-8px) scale(1.02);
        box-shadow: 0 16px 48px rgba(255, 107, 53, 0.25),
                    0 0 60px rgba(108, 99, 255, 0.2);
        border-color: rgba(255, 107, 53, 0.6);
    }
    
    .metric-value {
        font-size: 3rem;
        font-weight: 800;
        margin-bottom: 0.5rem;
        background: linear-gradient(135deg, #FF6B35, #00F5D4);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    
    .metric-label {
        font-size: 0.9rem;
        color: #6C757D;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 2px;
    }
    
    /* Success probability bar - Animated Neon */
    .success-bar {
        height: 50px;
        background: rgba(26, 26, 46, 0.8);
        border-radius: 25px;
        overflow: hidden;
        margin: 2rem 0;
        box-shadow: inset 0 4px 8px rgba(0,0,0,0.3),
                    0 0 20px rgba(0, 245, 212, 0.1);
        border: 1px solid rgba(255, 255, 255, 0.05);
    }
    
    .success-fill {
        height: 100%;
        background: linear-gradient(90deg, #00E676 0%, #00F5D4 50%, #00E5FF 100%);
        background-size: 200% 100%;
        animation: gradient-flow 2s ease infinite;
        transition: width 1s cubic-bezier(0.4, 0, 0.2, 1);
        display: flex;
        align-items: center;
        justify-content: center;
        color: #1A1A2E;
        font-weight: 700;
        font-size: 1.2rem;
        text-shadow: 0 0 10px rgba(255,255,255,0.5);
        box-shadow: 0 0 30px rgba(0, 245, 212, 0.5);
    }
    
    /* Exercise card - Premium Dark Cards */
    .exercise-card {
        background: rgba(26, 26, 46, 0.85);
        border-left: 4px solid;
        border-image: linear-gradient(180deg, #FF6B35, #6C63FF) 1;
        padding: 2rem;
        margin-bottom: 1.5rem;
        border-radius: 16px;
        box-shadow: 0 4px 24px rgba(0,0,0,0.25);
        transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
        position: relative;
    }
    
    .exercise-card::after {
        content: '';
        position: absolute;
        top: 0;
        right: 0;
        width: 100px;
        height: 100px;
        background: radial-gradient(circle, rgba(255, 107, 53, 0.1) 0%, transparent 70%);
        border-radius: 50%;
        transform: translate(30%, -30%);
    }
    
    .exercise-card:hover {
        transform: translateX(8px) translateY(-4px);
        box-shadow: 0 8px 32px rgba(255, 107, 53, 0.2),
                    0 0 40px rgba(108, 99, 255, 0.1);
    }
    
    .exercise-name {
        font-size: 1.4rem;
        font-weight: 700;
        color: white;
        margin-bottom: 1rem;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }
    
    .exercise-details {
        color: #ADB5BD;
        font-size: 0.95rem;
        line-height: 1.7;
    }
    
    /* Reasoning explanation - Dark Neon Theme */
    .reasoning-section {
        background: rgba(26, 26, 46, 0.85);
        border: 1px solid rgba(108, 99, 255, 0.2);
        padding: 2.5rem;
        border-radius: 20px;
        margin: 2rem 0;
        box-shadow: 0 8px 32px rgba(0,0,0,0.25);
        position: relative;
        overflow: hidden;
    }
    
    .reasoning-section::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 2px;
        background: linear-gradient(90deg, #6C63FF, #00F5D4, #FF6B35);
    }
    
    .reasoning-title {
        font-size: 1.6rem;
        font-weight: 700;
        background: linear-gradient(135deg, #6C63FF, #00F5D4);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin-bottom: 2rem;
        padding-bottom: 0.75rem;
        border-bottom: 2px solid rgba(108, 99, 255, 0.3);
    }
    
    .reasoning-step {
        background: rgba(15, 52, 96, 0.5);
        padding: 1.5rem;
        margin-bottom: 1rem;
        border-radius: 12px;
        border-left: 4px solid #6C63FF;
        box-shadow: 0 2px 12px rgba(0,0,0,0.15);
        transition: all 0.3s ease;
        color: #E9ECEF;
    }
    
    .reasoning-step:hover {
        transform: translateX(8px);
        box-shadow: 0 4px 20px rgba(108, 99, 255, 0.2);
        border-left-color: #00F5D4;
    }
    
    /* Button styling - Gradient Glow */
    .stButton>button {
        background: linear-gradient(135deg, #FF6B35 0%, #FF8C61 50%, #6C63FF 100%);
        background-size: 200% 200%;
        color: white;
        border: none;
        padding: 1rem 3rem;
        border-radius: 14px;
        font-weight: 700;
        font-size: 1.1rem;
        cursor: pointer;
        transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
        box-shadow: 0 6px 24px rgba(255, 107, 53, 0.35);
        text-transform: uppercase;
        letter-spacing: 1.5px;
        animation: button-gradient 3s ease infinite;
    }
    
    @keyframes button-gradient {
        0%, 100% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
    }
    
    .stButton>button:hover {
        transform: translateY(-4px) scale(1.02);
        box-shadow: 0 12px 36px rgba(255, 107, 53, 0.45),
                    0 0 40px rgba(108, 99, 255, 0.2);
    }
    
    .stButton>button:active {
        transform: translateY(-2px) scale(1.01);
    }
    
    /* Download buttons - Accent Glow */
    .stDownloadButton>button {
        background: linear-gradient(135deg, #00F5D4 0%, #00E5FF 100%);
        color: #1A1A2E;
        border: none;
        padding: 0.9rem 2.5rem;
        border-radius: 12px;
        font-weight: 700;
        transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
        box-shadow: 0 4px 16px rgba(0, 245, 212, 0.3);
        letter-spacing: 1px;
    }
    
    .stDownloadButton>button:hover {
        transform: translateY(-4px);
        box-shadow: 0 8px 28px rgba(0, 245, 212, 0.5),
                    0 0 40px rgba(0, 245, 212, 0.2);
    }
    
    /* Warning/Info boxes - Dark Neon Style */
    .warning-box {
        background: rgba(255, 217, 61, 0.1);
        border-left: 4px solid #FFD93D;
        padding: 1.5rem 2rem;
        margin: 1.5rem 0;
        border-radius: 12px;
        box-shadow: 0 4px 16px rgba(255, 217, 61, 0.15);
        color: #FFD93D;
    }
    
    .info-box {
        background: rgba(0, 245, 212, 0.1);
        border-left: 4px solid #00F5D4;
        padding: 1.5rem 2rem;
        margin: 1.5rem 0;
        border-radius: 12px;
        box-shadow: 0 4px 16px rgba(0, 245, 212, 0.15);
        color: #00F5D4;
    }
    
    .success-box {
        background: rgba(0, 230, 118, 0.1);
        border-left: 4px solid #00E676;
        padding: 1.5rem 2rem;
        margin: 1.5rem 0;
        border-radius: 12px;
        box-shadow: 0 4px 16px rgba(0, 230, 118, 0.15);
        color: #00E676;
    }
    
    .error-box {
        background: rgba(255, 82, 82, 0.1);
        border-left: 4px solid #FF5252;
        padding: 1.5rem 2rem;
        margin: 1.5rem 0;
        border-radius: 12px;
        box-shadow: 0 4px 16px rgba(255, 82, 82, 0.15);
        color: #FF5252;
    }
    
    /* Streamlit native components - Dark Theme Override */
    .stAlert {
        border-radius: 12px;
        border-left-width: 4px;
        background: rgba(26, 26, 46, 0.8) !important;
    }
    
    .stProgress > div > div {
        background: linear-gradient(90deg, #FF6B35, #6C63FF, #00F5D4);
        background-size: 200% 100%;
        animation: gradient-flow 2s ease infinite;
        border-radius: 12px;
    }
    
    .stProgress > div {
        background: rgba(26, 26, 46, 0.8);
        border-radius: 12px;
    }
    
    /* Form styling - Glassmorphism Dark */
    .stTextInput>div>div>input,
    .stNumberInput>div>div>input,
    .stSelectbox>div>div>select {
        background: rgba(26, 26, 46, 0.9) !important;
        border-radius: 12px;
        border: 2px solid rgba(255, 255, 255, 0.1);
        padding: 0.9rem;
        color: white !important;
        transition: all 0.3s ease;
    }
    
    .stTextInput>div>div>input:focus,
    .stNumberInput>div>div>input:focus,
    .stSelectbox>div>div>select:focus {
        border-color: #667eea;
        box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
    }
    
    /* Slider styling - Neon Accent */
    .stSlider>div>div>div>div {
        background: linear-gradient(90deg, #FF6B35 0%, #6C63FF 50%, #00F5D4 100%) !important;
        border-radius: 10px;
        height: 8px;
    }
    
    .stSlider>div>div>div>div>div {
        background: #00F5D4 !important;
        border: 3px solid #1A1A2E !important;
        box-shadow: 0 0 15px rgba(0, 245, 212, 0.6);
        width: 24px !important;
        height: 24px !important;
        border-radius: 50%;
        transition: all 0.3s ease;
    }
    
    .stSlider>div>div>div>div>div:hover {
        transform: scale(1.2);
        box-shadow: 0 0 25px rgba(0, 245, 212, 0.9);
    }
    
    /* Expander styling - Dark Glassmorphism */
    .streamlit-expanderHeader {
        background: rgba(26, 26, 46, 0.95) !important;
        backdrop-filter: blur(15px);
        border-radius: 12px;
        padding: 1.2rem 1.5rem;
        font-weight: 600;
        color: white !important;
        border: 1px solid rgba(255, 107, 53, 0.3);
        transition: all 0.3s ease;
    }
    
    .streamlit-expanderHeader:hover {
        background: rgba(26, 26, 46, 1) !important;
        border-color: #FF6B35;
        box-shadow: 0 0 20px rgba(255, 107, 53, 0.3);
    }
    
    .streamlit-expanderContent {
        background: rgba(22, 33, 62, 0.9) !important;
        border-radius: 0 0 12px 12px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-top: none;
        color: rgba(255, 255, 255, 0.9) !important;
    }
    
    /* Footer - Dark Premium */
    .footer {
        text-align: center;
        padding: 3rem 2rem;
        color: rgba(255, 255, 255, 0.7);
        border-top: 2px solid rgba(255, 107, 53, 0.3);
        margin-top: 4rem;
        background: linear-gradient(180deg, rgba(26, 26, 46, 0.95) 0%, rgba(15, 15, 30, 1) 100%);
        border-radius: 20px 20px 0 0;
        position: relative;
        overflow: hidden;
    }
    
    .footer::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 2px;
        background: linear-gradient(90deg, #FF6B35, #6C63FF, #00F5D4, #FF6B35);
        background-size: 300% 100%;
        animation: shimmer 3s infinite linear;
    }
    
    .footer p {
        margin: 0.5rem 0;
        color: rgba(255, 255, 255, 0.8);
    }
    
    .footer a {
        color: #00F5D4;
        text-decoration: none;
        transition: all 0.3s ease;
    }
    
    .footer a:hover {
        color: #FF6B35;
        text-shadow: 0 0 10px rgba(255, 107, 53, 0.5);
    }
    
    /* Sidebar styling - Dark Premium */
    .css-1d391kg,
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, rgba(15, 15, 30, 0.98) 0%, rgba(26, 26, 46, 0.98) 100%) !important;
        border-right: 1px solid rgba(255, 107, 53, 0.2);
    }
    
    [data-testid="stSidebar"]::before {
        content: '';
        position: absolute;
        top: 0;
        right: 0;
        width: 2px;
        height: 100%;
        background: linear-gradient(180deg, #FF6B35, #6C63FF, #00F5D4);
    }
    
    [data-testid="stSidebar"] .stSelectbox label,
    [data-testid="stSidebar"] .stSlider label,
    [data-testid="stSidebar"] .stNumberInput label,
    [data-testid="stSidebar"] .stMultiSelect label {
        font-weight: 600;
        color: #00F5D4 !important;
        text-transform: uppercase;
        font-size: 0.85rem;
        letter-spacing: 1px;
    }
    
    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3 {
        color: white !important;
        text-shadow: 0 0 10px rgba(255, 107, 53, 0.5);
    }
    
    [data-testid="stSidebar"] p {
        color: rgba(255, 255, 255, 0.8) !important;
    }
    
    /* Tab styling - Neon Dark */
    .stTabs [data-baseweb="tab-list"] {
        gap: 12px;
        background: rgba(26, 26, 46, 0.7);
        padding: 8px;
        border-radius: 16px;
        backdrop-filter: blur(10px);
    }
    
    .stTabs [data-baseweb="tab"] {
        border-radius: 12px;
        padding: 14px 28px;
        background: rgba(255, 255, 255, 0.05);
        font-weight: 600;
        color: rgba(255, 255, 255, 0.7);
        border: 1px solid transparent;
        transition: all 0.3s ease;
    }
    
    .stTabs [data-baseweb="tab"]:hover {
        background: rgba(255, 107, 53, 0.1);
        color: white;
        border-color: rgba(255, 107, 53, 0.3);
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #FF6B35 0%, #6C63FF 100%) !important;
        color: white !important;
        box-shadow: 0 4px 20px rgba(255, 107, 53, 0.4);
        border-color: transparent;
    }
    
    /* Metrics (native Streamlit) - Neon Style */
    [data-testid="stMetricValue"] {
        font-size: 2.2rem;
        font-weight: 800;
        background: linear-gradient(135deg, #FF6B35, #00F5D4);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    
    [data-testid="stMetricLabel"] {
        color: rgba(255, 255, 255, 0.7) !important;
        font-weight: 500;
    }
    
    [data-testid="stMetricDelta"] {
        color: #00F5D4 !important;
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Spinner styling - Neon */
    .stSpinner > div {
        border-top-color: #00F5D4 !important;
        border-right-color: #FF6B35 !important;
        border-bottom-color: #6C63FF !important;
        border-left-color: transparent !important;
    }
    
    /* Checkbox styling - Neon Accent */
    .stCheckbox {
        padding: 0.5rem 0;
    }
    
    .stCheckbox label span {
        color: rgba(255, 255, 255, 0.9) !important;
    }
    
    .stCheckbox [data-baseweb="checkbox"] {
        border-color: #6C63FF !important;
    }
    
    .stCheckbox [data-baseweb="checkbox"]:checked {
        background: linear-gradient(135deg, #FF6B35, #6C63FF) !important;
        border-color: #FF6B35 !important;
    }
    
    /* Multiselect styling - Neon Tags */
    .stMultiSelect [data-baseweb="tag"] {
        background: linear-gradient(135deg, #FF6B35 0%, #6C63FF 100%) !important;
        color: white !important;
        border-radius: 8px;
        font-weight: 600;
        padding: 4px 12px;
        border: none;
        box-shadow: 0 2px 10px rgba(255, 107, 53, 0.3);
    }
    
    .stMultiSelect [data-baseweb="tag"]:hover {
        box-shadow: 0 4px 15px rgba(255, 107, 53, 0.5);
        transform: translateY(-2px);
    }
    
    .stMultiSelect > div > div {
        background: rgba(26, 26, 46, 0.9) !important;
        border: 2px solid rgba(108, 99, 255, 0.3) !important;
        border-radius: 12px;
    }
    
    .stMultiSelect > div > div:focus-within {
        border-color: #6C63FF !important;
        box-shadow: 0 0 20px rgba(108, 99, 255, 0.3);
    }
    
    /* Radio buttons - Neon */
    .stRadio > div {
        background: rgba(26, 26, 46, 0.5);
        padding: 1rem;
        border-radius: 12px;
        border: 1px solid rgba(255, 255, 255, 0.1);
    }
    
    .stRadio label {
        color: rgba(255, 255, 255, 0.9) !important;
        font-weight: 500;
    }
    
    .stRadio [data-baseweb="radio"] div:first-child {
        border-color: #6C63FF !important;
    }
    
    .stRadio [data-baseweb="radio"]:checked div:first-child {
        background: linear-gradient(135deg, #FF6B35, #6C63FF) !important;
    }
    
    /* Dataframe styling - Dark Neon */
    .stDataFrame {
        border-radius: 16px;
        overflow: hidden;
        border: 1px solid rgba(255, 107, 53, 0.2);
    }
    
    .stDataFrame [data-testid="stDataFrameResizable"] {
        background: rgba(26, 26, 46, 0.95) !important;
    }
    
    .stDataFrame th {
        background: linear-gradient(135deg, #FF6B35 0%, #6C63FF 100%) !important;
        color: white !important;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    .stDataFrame td {
        background: rgba(26, 26, 46, 0.9) !important;
        color: rgba(255, 255, 255, 0.9) !important;
        border-color: rgba(255, 255, 255, 0.1) !important;
    }
    
    .stDataFrame tr:hover td {
        background: rgba(255, 107, 53, 0.1) !important;
    }
    
    /* Divider - Neon Gradient */
    hr {
        border: none;
        height: 2px;
        background: linear-gradient(90deg, transparent, #FF6B35, #6C63FF, #00F5D4, transparent);
        margin: 2rem 0;
    }
    
    /* Scrollbar - Dark Neon */
    ::-webkit-scrollbar {
        width: 10px;
        height: 10px;
    }
    
    ::-webkit-scrollbar-track {
        background: rgba(15, 15, 30, 0.8);
        border-radius: 10px;
    }
    
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(180deg, #FF6B35, #6C63FF);
        border-radius: 10px;
        border: 2px solid rgba(15, 15, 30, 0.8);
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: linear-gradient(180deg, #FF8255, #8C83FF);
    }
    
    /* Text selection - Neon Accent */
    ::selection {
        background: rgba(0, 245, 212, 0.3);
        color: white;
    }
    
    /* Tooltip styling */
    [data-baseweb="tooltip"] {
        background: rgba(26, 26, 46, 0.98) !important;
        border: 1px solid rgba(255, 107, 53, 0.3);
        border-radius: 8px;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.5);
    }
    
    /* Responsive design - Dark Theme */
    @media (max-width: 768px) {
        .header-title {
            font-size: 2rem;
        }
        
        .header-subtitle {
            font-size: 1rem;
        }
        
        .metric-card {
            margin-bottom: 1rem;
            padding: 1.5rem 1rem;
        }
        
        .metric-value {
            font-size: 2rem;
        }
        
        .main {
            padding: 1rem;
        }
        
        .card {
            padding: 1.5rem;
        }
    }
    
    @media (max-width: 480px) {
        .header-title {
            font-size: 1.5rem;
        }
        
        .metric-value {
            font-size: 1.5rem;
        }
        
        .stButton>button {
            padding: 0.7rem 1.5rem;
            font-size: 0.95rem;
        }
    }
    
    /* Animation classes */
    @keyframes fadeIn {
        from {
            opacity: 0;
            transform: translateY(20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    .fade-in {
        animation: fadeIn 0.5s ease-out;
    }
    
    @keyframes slideIn {
        from {
            transform: translateX(-100%);
        }
        to {
            transform: translateX(0);
        }
    }
    
    .slide-in {
        animation: slideIn 0.4s ease-out;
    }
    
    @keyframes pulse {
        0%, 100% {
            box-shadow: 0 0 20px rgba(0, 245, 212, 0.4);
        }
        50% {
            box-shadow: 0 0 40px rgba(0, 245, 212, 0.8);
        }
    }
    
    .pulse {
        animation: pulse 2s infinite;
    }
    
    @keyframes float {
        0%, 100% {
            transform: translateY(0);
        }
        50% {
            transform: translateY(-10px);
        }
    }
    
    .float {
        animation: float 3s ease-in-out infinite;
    }
    
    /* Loading skeleton - Dark Neon */
    .skeleton {
        background: linear-gradient(90deg, rgba(26, 26, 46, 0.8) 25%, rgba(40, 40, 70, 0.8) 50%, rgba(26, 26, 46, 0.8) 75%);
        background-size: 200% 100%;
        animation: loading 1.5s infinite;
        border-radius: 8px;
    }
    
    @keyframes loading {
        0% {
            background-position: 200% 0;
        }
        100% {
            background-position: -200% 0;
        }
    }
    
    /* Glow effects for special elements */
    .glow-primary {
        box-shadow: 0 0 30px rgba(255, 107, 53, 0.5);
    }
    
    .glow-secondary {
        box-shadow: 0 0 30px rgba(108, 99, 255, 0.5);
    }
    
    .glow-accent {
        box-shadow: 0 0 30px rgba(0, 245, 212, 0.5);
    }
    
    /* Gradient text utility */
    .gradient-text {
        background: linear-gradient(135deg, #FF6B35, #6C63FF, #00F5D4);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    
    /* Glass card utility */
    .glass-card {
        background: rgba(26, 26, 46, 0.7);
        backdrop-filter: blur(20px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 16px;
    }
    
    /* Neon border utility */
    .neon-border {
        border: 2px solid transparent;
        background-image: linear-gradient(rgba(26, 26, 46, 1), rgba(26, 26, 46, 1)), 
                          linear-gradient(135deg, #FF6B35, #6C63FF, #00F5D4);
        background-origin: border-box;
        background-clip: padding-box, border-box;
    }
    </style>
    """


def load_custom_css() -> None:
    """
    Load custom CSS into the Streamlit application.
    
    This function should be called early in the main app function.
    """
    import streamlit as st
    st.markdown(get_custom_css(), unsafe_allow_html=True)
