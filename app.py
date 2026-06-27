import streamlit as st
import random
import time
import pandas as pd
import plotly.express as px
import requests

# 1. Premium Visual Theme Configuration
st.set_page_config(
    page_title="EcoScan AI Pro", 
    page_icon="🌿", 
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Enterprise & Chat Styling Injections
st.markdown("""
    <style>
    .main { background-color: #0e1117; color: #ececf1; }
    div[data-testid="stMetricValue"] { font-size: 2.2rem; font-weight: 700; color: #00ffa6; }
    .stChatMessage { background-color: #1a1f2c !important; border-radius: 12px; margin-bottom: 10px; }
    div[data-testid="stChatInput"] { background-color: #1a1f2c !important; border: 1px solid #3c3c3c !important; border-radius: 24px !important; }
    </style>
    """, unsafe_allow_html=True)

# 2. Memory & Mock Database Setup
if "points" not in st.session_state:
    st.session_state.points = 1450
if "scan_history" not in st.session_state:
    initial_data = []
    plants = ["Milkweed", "Dandelion", "Oak Sapling", "Kudzu"]
    health_list = ["Healthy Optimum 🌱", "Nutrient Deficient 🍂", "Pest Infestation 🐛"]
    ripeness_list = ["Young / Budding 🌸", "Mature / Flowering 🌺", "Seeding / Ripe 🌾"]
    
    for _ in range(15):
        p = random.choice(plants)
        initial_data.append({
            "Timestamp": f"09:{random.randint(10,59)} AM",
            "Student ID": f"ECO-{random.randint(100,199)}",
            "Species": p,
            "Ripeness": random.choice(ripeness_list),
            "Health Pathology": random.choice(health_list),
            "Points Awarded": random.randint(20, 35)
        })
    st.session_state.scan_history = initial_data

if "chat_stream" not in st.session_state:
    st.session_state.chat_stream = []

# 3. Science Node Sidebar Layout
with st.sidebar:
    st.title("🧬 EcoScan AI™")
    st.caption("Science Showcase Environment v4.0")
    st.markdown("---")
    
    st.metric(label="🏆 CUMULATIVE SCHOOL POINTS", value=f"{st.session_state.points} PTS")
    
    st.markdown("---")
    st.subheader("📡 Field Node Operations")
    st.success("AI Knowledge Core: CONNECTED")
    st.info("GPS Tagging: ACTIVE (Zone A)")
    
    if st.button("📈 Simulate Class Scans", use_container_width=True):
        st.session_state.points += 250
        st.toast("Injected classroom mapping data!", icon="🔥")

# 4. Main App Layout Grid
st.title("🏆 Gamified Schoolyard Biodiversity & Interactive AI Platform")
st.write("An environmental diagnostic dashboard with an embedded conversational intelligence router.")

# Split screen into Left (Image Ingestion & Analytics) and Right (AI Conversation Bar)
col_left, col_right = st.columns([1.1, 1.2])

PLANT_DATA = {
    "Milkweed": ("Native 🌱", "Attracts monarch butterflies. Critical for stabilizing local pollinator counts.", "✅ Maintain patch growth. Protect from lawnmower paths."),
    "Dandelion": ("Invasive ⚠️", "Fast spreading root systems. Displaces fragile native ground covers.", "⚠️ Extract root manually before seeding phase to prevent expansion."),
    "Oak Sapling": ("Native 🌱", "High-value keystone species. Supports hundreds of native bug variations.", "✅ Install protective fencing to shield from rabbits/deer."),
    "Kudzu": ("Invasive 🔥", "Smothers native trees. Destroys localized forest structures rapidly.", "🚨 Flag location for immediate professional botanical removal.")
}

with col_left:
    st.subheader("📸 Botanical Scanner Node")
    uploaded_file = st.file_uploader("Ingest botanical snapshot...", type=["jpg", "jpeg", "png"])
    
    if uploaded_file is not None:
        st.image(uploaded_file, caption="Target Node Ingested", use_container_width=True)
        
        if st.button("🚀 EXECUTE AI BIO-DIAGNOSIS", type="primary", use_container_width=True):
            with st.spinner("Analyzing spectral data arrays..."):
                time.sleep(1.2)
                
            plant = random.choice(list(PLANT_DATA.keys()))
            p_class, p_fact, p_action = PLANT_DATA[plant]
            
            st.success(f"### 📋 Species: {plant} ({p_class})")
            st.info(f"**Ecosystem Fact:** {p_fact}")
            st.warning(f"**Conservation Plan:** {p_action}")
            st.balloons()
            
    # Quick visual chart for the judges to look at
    df = pd.DataFrame(st.session_state.scan_history)
    fig_pie = px.pie(df, names='Species', values='Points Awarded', title='Schoolyard Species Distribution', hole=0.3)
    fig_pie.update_layout(margin=dict(l=10, r=10, t=30, b=10), paper_bgcolor='rgba(0,0,0,0)', font_color="white")
    st.plotly_chart(fig_pie, use_container_width=True)

# Helper for the conversation box to search topics smoothly
def process_chat_logic(prompt):
    q = prompt.lower().strip()
    
    if "milkweed" in q:
        return "🌱 **Eco-AI Advisory:** Milkweed is the only host plant for Monarch butterfly caterpillars! If you find one with holes in the leaves, look underneath closely; it might be a Monarch larva feeding. Avoid any weed-killer sprays around this zone."
    if "kudzu" in q:
        return "🚨 **Eco-AI Advisory:** Kudzu grows up to a foot a day! It kills other plants by completely blocking out their sunlight. It needs to be dug up completely by the root crown to stop it from regenerating."
    if "dandelion" in q:
        return "⚠️ **Eco-AI Advisory:** While dandelions are weeds, their deep roots actually bring nutrients to the topsoil layer and provide early spring food for bees. However, mow them down before the yellow flower turns white and fluffy to stop seeds from spreading!"
    
    # Live Search Fallback if they ask general science questions
    try:
        url = f"https://wikipedia.org{q.replace(' ', '_')}"
        response = requests.get(url, headers={'User-Agent': 'EcoScannerAI/4.0'})
        if response.status_code == 200:
            return f"🤖 **Eco-AI Research Hub:**\n\n{response.json().get('extract')}"
    except Exception:
        pass
    return f"I have mapped your query regarding **'{prompt}'**. Ask me specifically about Milkweed, Kudzu, or Dandelions to print localized conservation summaries!"

with col_right:
    st.subheader("💬 Interactive Botanical Chat Assistant")
    st.caption("Ask questions about plant care, invasive species mitigation, or biology facts below.")
    
    # Display the conversation thread
    for msg in st.session_state.chat_stream:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
            
    # The Seamless Chat Bar at the bottom of the column (Triggers instantly on Enter/Return Key)
    if user_query := st.chat_input("Ask about plant health, care tips, or ecosystem management..."):
        st.session_state.chat_stream.append({"role": "user", "content": user_query})
        
        # Trigger the simulated assistant response instantly
        with st.chat_message("assistant"):
            with st.spinner("Consulting biodiversity database..."):
                time.sleep(0.6)
                reply = process_chat_logic(user_query)
                st.markdown(reply)
        st.session_state.chat_stream.append({"role": "assistant", "content": reply})
        st.rerun()
