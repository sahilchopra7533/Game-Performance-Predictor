# game_app.py - ULTIMATE GAMING EDITION 🎮
import streamlit as st

# ✅ Must be the first Streamlit command
st.set_page_config(
    page_title="Game Performance Predictor", 
    layout="wide",
    page_icon="🎮",
    initial_sidebar_state="expanded"
)

import pandas as pd
import joblib
import numpy as np
import random
from datetime import datetime

# Load model
@st.cache_resource
def load_model():
    model = joblib.load("game_best_model.pkl")
    return model

model = load_model()

# ==================== CUSTOM CSS FOR GAMING THEME ====================
st.markdown("""
<style>
    /* Import gaming font */
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&display=swap');
    
    /* Main container styling */
    .stApp {
        background: linear-gradient(135deg, #0a0e1a 0%, #1a1f2e 50%, #0f1119 100%);
    }
    
    /* Headers with neon glow */
    h1, h2, h3, .stMarkdown {
        font-family: 'Orbitron', monospace;
    }
    
    .gaming-title {
        text-align: center;
        font-size: 3.5rem;
        font-weight: 900;
        background: linear-gradient(135deg, #00ff88, #00ccff, #ff00ff);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        text-shadow: 0 0 30px rgba(0,255,136,0.5);
        animation: glowPulse 2s ease-in-out infinite;
    }
    
    @keyframes glowPulse {
        0% { text-shadow: 0 0 20px rgba(0,255,136,0.3); }
        50% { text-shadow: 0 0 40px rgba(0,255,136,0.8); }
        100% { text-shadow: 0 0 20px rgba(0,255,136,0.3); }
    }
    
    /* Gaming card style */
    .gaming-card {
        background: rgba(20, 25, 40, 0.8);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(0, 255, 136, 0.3);
        border-radius: 15px;
        padding: 20px;
        margin: 10px 0;
        box-shadow: 0 0 20px rgba(0, 255, 136, 0.1);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    
    .gaming-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 0 30px rgba(0, 255, 136, 0.3);
    }
    
    /* Neon button */
    .stButton > button {
        font-family: 'Orbitron', monospace;
        font-size: 1.2rem;
        font-weight: bold;
        background: linear-gradient(135deg, #00ff88, #00ccff);
        color: #0a0e1a;
        border: none;
        border-radius: 50px;
        padding: 12px 40px;
        transition: all 0.3s ease;
        text-transform: uppercase;
        letter-spacing: 2px;
    }
    
    .stButton > button:hover {
        transform: scale(1.05);
        box-shadow: 0 0 30px rgba(0, 255, 136, 0.6);
        background: linear-gradient(135deg, #00ffaa, #00ddff);
    }
    
    /* Progress bar styling */
    .stProgress > div > div {
        background: linear-gradient(90deg, #00ff88, #00ccff);
        border-radius: 10px;
    }
    
    /* Sidebar gaming theme */
    .css-1d391kg, .css-12oz5g7 {
        background: rgba(10, 14, 26, 0.95);
        backdrop-filter: blur(10px);
    }
    
    /* Number input gaming style */
    .stNumberInput input, .stSelectbox select {
        background: rgba(20, 25, 40, 0.9);
        border: 1px solid #00ff88;
        color: #00ff88;
        font-family: 'Orbitron', monospace;
    }
    
    /* Rank badges */
    .rank-badge {
        display: inline-block;
        padding: 5px 15px;
        border-radius: 20px;
        font-family: 'Orbitron', monospace;
        font-weight: bold;
        text-align: center;
        margin: 5px;
    }
    
    .rank-iron { background: linear-gradient(135deg, #4a4a4a, #2a2a2a); color: #aaa; border: 1px solid #666; }
    .rank-bronze { background: linear-gradient(135deg, #cd7f32, #8b5a2b); color: #ffd700; }
    .rank-silver { background: linear-gradient(135deg, #c0c0c0, #808080); color: #fff; }
    .rank-gold { background: linear-gradient(135deg, #ffd700, #b8860b); color: #fff; text-shadow: 0 0 5px #ffd700; }
    .rank-platinum { background: linear-gradient(135deg, #00ffff, #008080); color: #fff; text-shadow: 0 0 5px #00ffff; }
    .rank-diamond { background: linear-gradient(135deg, #b9f2ff, #4a90e2); color: #000; text-shadow: 0 0 5px #fff; }
    .rank-challenger { background: linear-gradient(135deg, #ff00ff, #ff6600); color: #fff; text-shadow: 0 0 10px #ff00ff; animation: pulse 1s ease-in-out infinite; }
    
    @keyframes pulse {
        0%, 100% { transform: scale(1); }
        50% { transform: scale(1.05); }
    }
    
    /* Stats meter */
    .stat-meter {
        background: rgba(0,0,0,0.5);
        border-radius: 10px;
        padding: 5px;
        margin: 5px 0;
    }
    
    .stat-fill {
        background: linear-gradient(90deg, #00ff88, #00ccff);
        border-radius: 8px;
        padding: 5px;
        color: white;
        text-align: right;
        padding-right: 10px;
        font-size: 0.8rem;
    }
    
    /* Floating animation */
    @keyframes float {
        0%, 100% { transform: translateY(0px); }
        50% { transform: translateY(-10px); }
    }
</style>
""", unsafe_allow_html=True)

# ==================== HELPER FUNCTIONS ====================
def calculate_rank(win_probability):
    """Calculate rank based on win probability"""
    if win_probability >= 0.95:
        return "CHALLENGER", "rank-challenger", "👑"
    elif win_probability >= 0.85:
        return "DIAMOND", "rank-diamond", "💎"
    elif win_probability >= 0.75:
        return "PLATINUM", "rank-platinum", "⚡"
    elif win_probability >= 0.65:
        return "GOLD", "rank-gold", "🌟"
    elif win_probability >= 0.55:
        return "SILVER", "rank-silver", "🥈"
    elif win_probability >= 0.45:
        return "BRONZE", "rank-bronze", "🥉"
    else:
        return "IRON", "rank-iron", "🪨"

def get_stat_status(value, ideal_range, is_higher_better=True):
    """Get status emoji based on stat comparison"""
    if is_higher_better:
        if value >= ideal_range[1]:
            return "🟢 EXCELLENT"
        elif value >= ideal_range[0]:
            return "🟡 GOOD"
        else:
            return "🔴 NEEDS WORK"
    else:
        if value <= ideal_range[0]:
            return "🟢 EXCELLENT"
        elif value <= ideal_range[1]:
            return "🟡 GOOD"
        else:
            return "🔴 NEEDS WORK"

# ==================== SIDEBAR ====================
with st.sidebar:
    st.markdown("""
    <div style='text-align: center; padding: 10px;'>
        <h2 style='color: #00ff88;'>🎮 GAMER STATS</h2>
        <div style='font-size: 3rem;'>⚔️</div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Character selection (new feature!)
    st.markdown("### 🎭 SELECT YOUR MAIN")
    character = st.selectbox(
        "",
        options=["🗡️ Assassin", "🛡️ Tank", "🔮 Mage", "🏹 Marksman", "💊 Support"],
        label_visibility="collapsed"
    )
    
    character_bonus = {
        "🗡️ Assassin": {"apm_bonus": 20, "reaction_bonus": -15},
        "🛡️ Tank": {"apm_bonus": -10, "team_bonus": 1},
        "🔮 Mage": {"apm_bonus": 15, "reaction_bonus": -5},
        "🏹 Marksman": {"aim_bonus": 10, "reaction_bonus": -10},
        "💊 Support": {"team_bonus": 2, "map_bonus": 1}
    }
    
    st.markdown(f"**Active Bonus:** +{character_bonus[character].get('apm_bonus', 0) if character_bonus[character].get('apm_bonus', 0) > 0 else ''}{character_bonus[character].get('apm_bonus', 0)} APM" if character_bonus[character].get('apm_bonus') else "")
    
    st.markdown("---")
    st.markdown("### 📊 STATS EXPLANATION")
    st.info("""
    - **Reaction Time**: Lower = Better (Pro: 150ms)
    - **APM**: Higher = Better (Pro: 250+)
    - **Aim Accuracy**: Higher = Better
    - **Team Coordination**: Higher = Better
    - **Map Knowledge**: Higher = Better
    - **Ping**: Lower = Better (Under 50ms ideal)
    """)
    
    st.markdown("---")
    st.markdown("### 🏆 LEADERBOARD")
    st.markdown("""
    - 👑 Challenger: 95%+ win rate
    - 💎 Diamond: 85-94%
    - ⚡ Platinum: 75-84%
    - 🌟 Gold: 65-74%
    - 🥈 Silver: 55-64%
    """)

# ==================== MAIN CONTENT ====================
st.markdown('<div class="gaming-title">⚡ GAME PERFORMANCE PREDICTOR ⚡</div>', unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #888;'>Powered by Machine Learning | Analyze your stats and predict victory!</p>", unsafe_allow_html=True)

st.markdown("---")

# Create three columns for better layout
col_left, col_mid, col_right = st.columns([1, 1.5, 1])

with col_left:
    st.markdown('<div class="gaming-card">', unsafe_allow_html=True)
    st.markdown("### ⚔️ COMBAT STATS")
    
    reaction_time = st.number_input("🎯 Reaction Time (ms)", min_value=100, max_value=600, value=250, step=5)
    apm = st.number_input("⚡ APM (Actions Per Minute)", min_value=20, max_value=300, value=120, step=5)
    aim_accuracy = st.slider("🎪 Aim Accuracy (%)", min_value=0, max_value=100, value=45, step=5)
    equipment_quality = st.selectbox("💻 Equipment Quality", 
                                     options=[0, 1, 2],
                                     format_func=lambda x: ["💀 Basic", "⚙️ Mid-Tier", "🚀 Pro-Gear"][x])
    st.markdown('</div>', unsafe_allow_html=True)

with col_mid:
    st.markdown('<div class="gaming-card">', unsafe_allow_html=True)
    st.markdown("### 🧠 STRATEGY & EXPERIENCE")
    
    hours_played = st.number_input("📚 Total Hours Played", min_value=0, max_value=5000, value=200, step=50)
    ping = st.number_input("🌐 Ping (ms)", min_value=0, max_value=300, value=50, step=5)
    team_coordination = st.slider("🎤 Team Coordination (1-10)", min_value=1, max_value=10, value=5, step=1)
    map_knowledge = st.slider("🗺️ Map Knowledge (1-10)", min_value=1, max_value=10, value=5, step=1)
    st.markdown('</div>', unsafe_allow_html=True)

with col_right:
    st.markdown('<div class="gaming-card">', unsafe_allow_html=True)
    st.markdown("### 📈 STATS VISUALIZATION")
    
    # Apply character bonuses for display
    display_apm = apm + character_bonus.get(character, {}).get('apm_bonus', 0)
    display_reaction = reaction_time + character_bonus.get(character, {}).get('reaction_bonus', 0)
    display_team = min(10, team_coordination + character_bonus.get(character, {}).get('team_bonus', 0))
    display_map = min(10, map_knowledge + character_bonus.get(character, {}).get('map_bonus', 0))
    
    # Visual meters
    st.markdown(f"""
    <div class="stat-meter">
        <small>⚡ APM</small>
        <div class="stat-fill" style="width: {min(100, display_apm/300*100)}%;">{display_apm}</div>
    </div>
    <div class="stat-meter">
        <small>🎯 Reaction</small>
        <div class="stat-fill" style="width: {min(100, (600-display_reaction)/500*100)}%;">{display_reaction}ms</div>
    </div>
    <div class="stat-meter">
        <small>🎪 Aim</small>
        <div class="stat-fill" style="width: {aim_accuracy}%;">{aim_accuracy}%</div>
    </div>
    <div class="stat-meter">
        <small>🎤 Team</small>
        <div class="stat-fill" style="width: {display_team*10}%;">{display_team}/10</div>
    </div>
    <div class="stat-meter">
        <small>🗺️ Map</small>
        <div class="stat-fill" style="width: {display_map*10}%;">{display_map}/10</div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

# Apply character bonuses to input data
final_apm = apm + character_bonus.get(character, {}).get('apm_bonus', 0)
final_reaction = max(100, reaction_time + character_bonus.get(character, {}).get('reaction_bonus', 0))
final_team = min(10, team_coordination + character_bonus.get(character, {}).get('team_bonus', 0))
final_map = min(10, map_knowledge + character_bonus.get(character, {}).get('map_bonus', 0))

# Create input dataframe with bonuses applied
input_data = pd.DataFrame([{
    'reaction_time': final_reaction,
    'apm': final_apm,
    'hours_played': hours_played,
    'ping': ping,
    'team_coordination': final_team,
    'aim_accuracy': aim_accuracy,
    'map_knowledge': final_map,
    'equipment_quality': equipment_quality
}])

# ==================== PREDICTION BUTTON ====================
st.markdown("---")
col_button1, col_button2, col_button3 = st.columns([1, 2, 1])
with col_button2:
    predict_button = st.button("🎮 PREDICT MY VICTORY! 🎮", use_container_width=True)

# ==================== RESULTS SECTION ====================
if predict_button:
    # Make prediction
    prediction = model.predict(input_data)[0]
    proba = model.predict_proba(input_data)[0][1]
    
    # Calculate rank
    rank_name, rank_class, rank_icon = calculate_rank(proba)
    
    # Display results with gaming flair
    st.markdown("---")
    
    if prediction == 1:
        # VICTORY ANIMATION
        st.balloons()
        st.markdown(f"""
        <div style='text-align: center; padding: 40px; border-radius: 20px; background: linear-gradient(135deg, #00b09b, #96c93d); animation: float 3s ease-in-out infinite;'>
            <div style='font-size: 6rem;'>🏆</div>
            <h1 style='color: white; font-size: 3rem;'>VICTORY!</h1>
            <div class='rank-badge {rank_class}' style='font-size: 1.5rem; padding: 10px 30px;'>
                {rank_icon} {rank_name} RANK {rank_icon}
            </div>
            <h2 style='color: white;'>Win Probability: {proba*100:.1f}%</h2>
            <p style='color: white;'>You're a natural! Ready for ranked matches?</p>
        </div>
        """, unsafe_allow_html=True)
    else:
        # DEFEAT ANIMATION
        st.snow()
        st.markdown(f"""
        <div style='text-align: center; padding: 40px; border-radius: 20px; background: linear-gradient(135deg, #f12711, #f5af19);'>
            <div style='font-size: 6rem;'>💀</div>
            <h1 style='color: white; font-size: 3rem;'>DEFEAT</h1>
            <div class='rank-badge {rank_class}' style='font-size: 1.5rem; padding: 10px 30px;'>
                {rank_icon} {rank_name} RANK {rank_icon}
            </div>
            <h2 style='color: white;'>Win Probability: {proba*100:.1f}%</h2>
            <p style='color: white;'>Time to hit the practice range!</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Detailed stats breakdown
    with st.expander("📊 VIEW DETAILED STATS ANALYSIS", expanded=True):
        col_stats1, col_stats2 = st.columns(2)
        
        with col_stats1:
            st.markdown("#### ⚡ MECHANICAL SKILLS")
            
            rt_status = get_stat_status(reaction_time, (150, 200), is_higher_better=False)
            st.markdown(f"- **Reaction Time:** {reaction_time}ms → {rt_status}")
            
            apm_status = get_stat_status(apm, (120, 200), is_higher_better=True)
            st.markdown(f"- **APM:** {apm} → {apm_status}")
            
            aim_status = get_stat_status(aim_accuracy, (50, 70), is_higher_better=True)
            st.markdown(f"- **Aim Accuracy:** {aim_accuracy}% → {aim_status}")
            
            equip_status = ["Basic", "Mid", "Pro"][equipment_quality]
            st.markdown(f"- **Equipment:** {equip_status} Tier")
        
        with col_stats2:
            st.markdown("#### 🧠 STRATEGIC SKILLS")
            
            team_status = get_stat_status(team_coordination, (7, 10), is_higher_better=True)
            st.markdown(f"- **Team Coordination:** {team_coordination}/10 → {team_status}")
            
            map_status = get_stat_status(map_knowledge, (7, 10), is_higher_better=True)
            st.markdown(f"- **Map Knowledge:** {map_knowledge}/10 → {map_status}")
            
            ping_status = get_stat_status(ping, (0, 50), is_higher_better=False)
            st.markdown(f"- **Ping:** {ping}ms → {ping_status}")
            
            exp_status = "Veteran" if hours_played > 1000 else "Experienced" if hours_played > 200 else "Newbie"
            st.markdown(f"- **Experience:** {exp_status} ({hours_played} hrs)")
    
    # Personalized improvement tips
    with st.expander("🎯 IMPROVEMENT TIPS", expanded=True):
        st.markdown("#### Here's how to level up:")
        
        tips_found = False
        if reaction_time > 200:
            st.warning("⚡ **Slow Reaction Time** → Try aim trainers like Aim Lab or KovaaK's for 15 min daily")
            tips_found = True
        if apm < 100:
            st.warning("🎮 **Low APM** → Focus on camera control and hotkey efficiency")
            tips_found = True
        if aim_accuracy < 50:
            st.warning("🎯 **Poor Aim** → Practice deathmatch modes and crosshair placement")
            tips_found = True
        if team_coordination < 6:
            st.warning("🎤 **Team Coordination** → Use voice comms and learn callouts")
            tips_found = True
        if map_knowledge < 6:
            st.warning("🗺️ **Map Knowledge** → Watch pro POVs and explore maps in custom games")
            tips_found = True
        if ping > 80:
            st.warning("🌐 **High Ping** → Use ethernet cable or switch to closer server")
            tips_found = True
        if equipment_quality < 2:
            st.warning("💻 **Gear Upgrade** → Consider a 144Hz monitor and gaming mouse for better response")
            tips_found = True
            
        if not tips_found:
            st.success("🌟 **You're doing great!** Focus on macro gameplay and team strategies to reach Challenger!")
    
    # Share button simulation
    st.markdown("---")
    st.markdown(f"""
    <div style='text-align: center; padding: 10px;'>
        <small>📊 Prediction generated at {datetime.now().strftime('%H:%M:%S')} | 🎮 Character: {character}</small>
    </div>
    """, unsafe_allow_html=True)

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; font-size: 0.8rem;'>
    <p>🎮 Game Performance Predictor v2.0 | Powered by Machine Learning | Climb the ranks! 🎮</p>
</div>
""", unsafe_allow_html=True)