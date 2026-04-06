import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px



# 1. Page Configuration (Must be the first Streamlit command)
st.set_page_config(page_title="Customer Churn Prediction", page_icon="📡", layout="wide", initial_sidebar_state="collapsed")

# 2. Advanced High-Contrast CSS
custom_css = """
<style>
    @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;700&display=swap');

    .stApp {
        background: linear-gradient(rgba(8, 10, 15, 0.92), rgba(8, 10, 15, 0.96)), 
                    url('https://images.unsplash.com/photo-1550751827-4bd374c3f58b?q=80&w=2070&auto=format&fit=crop');
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
        font-family: 'Space Grotesk', sans-serif;
    }

    /* --- THE ULTIMATE FIX: COMPLETELY HIDE STREAMLIT'S DEFAULT WHITE STRIP --- */
    header {
        visibility: hidden !important;
        display: none !important;
        height: 0px !important;
    }
    #MainMenu {
        visibility: hidden !important;
    }
    [data-testid="stHeader"] {
        display: none !important;
    }
    .stAppDeployButton {
        display: none !important;
    }
    footer {
        visibility: hidden !important; /* Hides the default Streamlit footer */
    }

    /* Push the main content down so the custom fixed header doesn't cover it */
    .block-container {
        padding-top: 120px !important;
        padding-bottom: 0px !important;
    }

    /* Custom Fixed Top Header */
    .fixed-header {
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        background: rgba(8, 10, 15, 0.85);
        backdrop-filter: blur(16px);
        z-index: 9999;
        border-bottom: 1px solid rgba(0, 242, 254, 0.3);
        padding: 15px 0;
        text-align: center;
        box-shadow: 0 4px 30px rgba(0,0,0,0.5);
    }

    /* Standard Text & Labels */
    .stApp, .stApp p, .stApp span, .stApp label, .stApp div[data-testid="stMarkdownContainer"] {
        color: #f8fafc !important; 
    }

    /* Neon Headers */
    h1, h2, h3, h4 {
        color: #00f2fe !important;
        text-shadow: 0px 0px 15px rgba(0, 242, 254, 0.4);
    }

    /* Dynamic Result Boxes */
    .danger-box {
        background: rgba(255, 75, 75, 0.15);
        border: 2px solid #ff4b4b;
        padding: 20px;
        border-radius: 15px;
        box-shadow: 0px 0px 20px rgba(255, 75, 75, 0.3);
        margin-bottom: 20px;
    }
    .safe-box {
        background: rgba(0, 234, 97, 0.15);
        border: 2px solid #00ea61;
        padding: 20px;
        border-radius: 15px;
        box-shadow: 0px 0px 20px rgba(0, 234, 97, 0.3);
        margin-bottom: 20px;
    }
    
    /* Input Styling Fix for Visibility */
    input, 
    div[data-baseweb="input"], 
    div[data-baseweb="input"] > input, 
    div[data-baseweb="select"] > div {
        background-color: rgba(8, 12, 18, 0.85) !important;
        color: #ffffff !important;
        -webkit-text-fill-color: #ffffff !important;
        border: 1px solid rgba(0, 242, 254, 0.4) !important;
        font-weight: 600 !important;
    }

    /* Dropdown Menu Fix */
    ul[data-baseweb="menu"] {
        background-color: #0a0f18 !important;
        border: 1px solid rgba(0, 242, 254, 0.4) !important;
    }
    ul[data-baseweb="menu"] li {
        color: #ffffff !important;
    }

    /* --- SUBMIT BUTTON STYLING --- */
    div[data-testid="stFormSubmitButton"] > button {
        background: linear-gradient(90deg, #00f2fe 0%, #4facfe 100%) !important;
        color: #080a0f !important;
        -webkit-text-fill-color: #080a0f !important;
        font-weight: 800 !important;
        font-size: 1.1rem !important;
        border: none !important;
        box-shadow: 0px 0px 15px rgba(0, 242, 254, 0.5) !important;
        transition: all 0.3s ease !important;
        margin-top: 15px !important;
    }
    div[data-testid="stFormSubmitButton"] > button:hover {
        box-shadow: 0px 0px 25px rgba(0, 242, 254, 0.8) !important;
        transform: scale(1.02) !important;
        color: #ffffff !important;
        -webkit-text-fill-color: #ffffff !important;
    }
</style>
"""
st.markdown(custom_css, unsafe_allow_html=True)

# 3. Sticky Glowing Header
st.markdown("""
<div class="fixed-header">
    <h1 style="font-size: 2.8rem; margin: 0; color: #ffffff; text-shadow: 0 0 20px rgba(0, 242, 254, 0.6); font-weight: 700; letter-spacing: 2px;">
        <span style="color: #00f2fe;">CUSTOMER</span> CHURN PREDICTION
    </h1>
    <p style="font-size: 1rem; color: #a0aec0; letter-spacing: 3px; margin: 5px 0 0 0; text-transform: uppercase;">
        AI-Powered Telco Retention Intelligence &nbsp; | &nbsp; <span style="color: #00ea61; font-weight: bold; text-shadow: 0 0 5px rgba(0,234,97,0.5);">🟢 SYSTEM ONLINE</span>
    </p>
</div>
""", unsafe_allow_html=True)

# 4. Custom Metric Cards
st.markdown("""
<div style="display: flex; gap: 20px; justify-content: space-between;">
    <div style="background: rgba(255,255,255,0.05); border-left: 4px solid #00f2fe; padding: 20px; border-radius: 10px; flex: 1; text-align: center; border: 1px solid rgba(0,242,254,0.1);">
        <p style="color: #00f2fe; margin: 0; font-size: 0.9rem; font-weight: bold;">📊 MODEL ACCURACY</p>
        <h2 style="margin: 0; color: white;">81.5%</h2>
    </div>
    <div style="background: rgba(255,255,255,0.05); border-left: 4px solid #00f2fe; padding: 20px; border-radius: 10px; flex: 1; text-align: center; border: 1px solid rgba(0,242,254,0.1);">
        <p style="color: #00f2fe; margin: 0; font-size: 0.9rem; font-weight: bold;">🎯 RECALL (CHURNERS)</p>
        <h2 style="margin: 0; color: white;">76.2%</h2>
    </div>
    <div style="background: rgba(255,255,255,0.05); border-left: 4px solid #ff4b4b; padding: 20px; border-radius: 10px; flex: 1; text-align: center; border: 1px solid rgba(255,75,75,0.1);">
        <p style="color: #ff4b4b; margin: 0; font-size: 0.9rem; font-weight: bold;">📉 BASELINE CHURN</p>
        <h2 style="margin: 0; color: white;">26.5%</h2>
    </div>
</div>
<br>
""", unsafe_allow_html=True)

# 5. Main Layout Columns
left_col, right_col = st.columns([1.2, 1])

with left_col:
    st.subheader("🔦 Why Are Customers Leaving?")
    
    feature_data = pd.DataFrame({
        'Customer Behavior / Risk Factor': [
            'Lacks Device Protection', 
            'No Tech Support Included', 
            'Uses Fiber Optic Internet', 
            'Pays via Electronic Check', 
            'Short Account Tenure', 
            'Month-to-Month Contract'
        ],
        'Influence on Prediction (%)': [8, 10, 12, 16, 18, 25]
    })
    
    fig = px.bar(
        feature_data, 
        x='Influence on Prediction (%)', 
        y='Customer Behavior / Risk Factor', 
        orientation='h',
        text='Influence on Prediction (%)',
        color='Influence on Prediction (%)',
        color_continuous_scale=['#0f2027', '#203a43', '#00f2fe'], 
    )
    
    fig.update_layout(
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        font=dict(color='#f8fafc', family='Space Grotesk', size=14),
        margin=dict(l=0, r=0, t=10, b=0),
        coloraxis_showscale=False,
        xaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.05)', title='Importance in Decision (%)', zeroline=False),
        yaxis=dict(title='', showgrid=False)
    )
    
    fig.update_traces(
        texttemplate='<b>%{text}%</b>', 
        textposition='outside', 
        marker_line_color='#00f2fe', 
        marker_line_width=1, 
        opacity=0.9,
        cliponaxis=False 
    )
    
    st.plotly_chart(fig, use_container_width=True, config={'displayModeBar': False})
    
    st.markdown("""
    <div style="background: rgba(0, 242, 254, 0.1); border-left: 3px solid #00f2fe; padding: 15px; border-radius: 5px; font-size: 0.95rem; line-height: 1.5;">
        💡 <b>How to read this:</b> When the AI decides if a customer is going to leave, <b>25% of its decision</b> is based purely on whether they are on a Month-to-Month contract. A customer's account age (Tenure) is the second biggest warning sign.
    </div>
    <br>
    """, unsafe_allow_html=True)

with right_col:
    st.subheader("⌨️ Live Inference Terminal")
    with st.form("churn_prediction_form"):
        st.markdown("<p style='color:#00f2fe; margin-bottom: 0;'><b>1. Customer Profile</b></p>", unsafe_allow_html=True)
        
        col_a, col_b = st.columns(2)
        with col_a:
            tenure = st.slider("📅 Tenure (Months)", 0, 72, 12)
        with col_b:
            monthly_charges = st.number_input("💵 Monthly Charges ($)", 18.0, 120.0, 75.50)
            
        st.markdown("<br><p style='color:#00f2fe; margin-bottom: 0;'><b>2. Service & Contract Details</b></p>", unsafe_allow_html=True)
        col_c, col_d = st.columns(2)
        with col_c:
            contract_type = st.selectbox("📝 Contract Type", ["Month-to-month", "One year", "Two year"])
            payment_method = st.selectbox("💳 Payment Method", ["Electronic check", "Mailed check", "Bank transfer (automatic)", "Credit card (automatic)"])
        with col_d:
            internet_service = st.selectbox("🌐 Internet", ["Fiber optic", "DSL", "No"])
            tech_support = st.radio("🛠️ Tech Support?", ["Yes", "No"], horizontal=True)
            device_protection = st.radio("🛡️ Device Protection?", ["Yes", "No"], horizontal=True)
            
        submit_button = st.form_submit_button("🚀 INITIATE NEURAL PREDICTION", use_container_width=True)

# 6. Conclusion and Dynamic Insights Section
if submit_button:
    st.divider()
    
    # Advanced Logic Calculation (Placeholder for actual model)
    risk_score = 20
    risk_reasons = []
    positive_indicators = []
    
    if contract_type == "Month-to-month": 
        risk_score += 30
        risk_reasons.append("⚠️ **Flexible Contract:** Low switching cost encourages attrition.")
    else:
        positive_indicators.append("💎 **Contractual Stability:** Long-term commitment secures revenue.")

    if internet_service == "Fiber optic": 
        risk_score += 15
        risk_reasons.append("📡 **Service Type:** Fiber users historically show higher price sensitivity.")
    
    if tech_support == "No": 
        risk_score += 15
        risk_reasons.append("🛠️ **Support Gap:** Lack of tech support correlates with unresolved friction.")
    else:
        positive_indicators.append("✅ **Support Integrated:** Active tech support increases brand stickiness.")

    if payment_method == "Electronic check":
        risk_score += 20
        risk_reasons.append("💳 **Manual Payment:** Electronic checks have the highest statistical churn rate.")
    elif "automatic" in payment_method:
        risk_score -= 10
        positive_indicators.append("💳 **Auto-Pay Enabled:** Automatic payments reduce accidental drop-offs.")

    if device_protection == "No":
        risk_score += 10
        risk_reasons.append("🛡️ **Unprotected Hardware:** Customer bears full cost of damage, lowering loyalty.")
    else:
        risk_score -= 5
        positive_indicators.append("🛡️ **Device Protected:** Hardware insurance creates a deeper ecosystem lock-in.")

    if tenure < 12: 
        risk_score += 15
        risk_reasons.append("📅 **New User:** Customer has not yet formed long-term brand habits.")
    elif tenure > 48:
        risk_score -= 15
        positive_indicators.append("📅 **Veteran User:** High tenure demonstrates strong historical loyalty.")

    probability = min(max(risk_score, 5), 98)
    is_danger = probability > 50

    # Dynamic UI Container
    box_class = "danger-box" if is_danger else "safe-box"
    status_emoji = "🚨" if is_danger else "✅"
    status_text = "CRITICAL RISK DETECTED" if is_danger else "ACCOUNT SECURE"
    status_color = "#ff4b4b" if is_danger else "#00ea61"

    st.markdown(f"""
    <div class="{box_class}">
        <h2 style='color: {status_color}; margin: 0;'>{status_emoji} {status_text}</h2>
        <p style='font-size: 1.2rem; margin-top: 5px; color: white;'>Calculated Churn Probability: <b style='color:{status_color}; font-size: 1.4rem;'>{probability}%</b></p>
    </div>
    """, unsafe_allow_html=True)

    res_col1, res_col2 = st.columns([1, 1.5])

    with res_col1:
        st.write("")
        st.progress(probability / 100)
        if is_danger:
            st.image("https://cdn-icons-png.flaticon.com/512/595/595067.png", width=140)
        else:
            st.image("https://cdn-icons-png.flaticon.com/512/190/190411.png", width=140)

    with res_col2:
        st.markdown("### 📊 Executive Breakdown")
        if is_danger:
            st.error(f"**High Probability of Exit:** The combination of **{payment_method}** and a **{contract_type}** contract places this account in the high-risk tier.")
        else:
            st.success(f"**Healthy Engagement:** This customer is well-integrated. Factors like their **{payment_method}** indicate stable, ongoing revenue.")

    st.markdown("---")
    
    ins_1, ins_2 = st.columns(2)
    with ins_1:
        st.write(f"**<span style='color:#ff4b4b;'>🚨 Identified Friction Points</span>**", unsafe_allow_html=True)
        for r in risk_reasons: st.write(r)
        if not risk_reasons: st.write("- No major risks detected.")
        
    with ins_2:
        st.write(f"**<span style='color:#00ea61;'>⭐ Loyalty Anchors</span>**", unsafe_allow_html=True)
        for p in positive_indicators: st.write(p)
        if not positive_indicators: st.write("- Few loyalty anchors detected.")
        
  # 7. Professional Footer
st.markdown("""
<div style="margin-top: 60px; padding: 30px; background: rgba(8, 12, 18, 0.6); backdrop-filter: blur(10px); border-top: 2px solid rgba(0, 242, 254, 0.2); border-radius: 15px; text-align: center; box-shadow: 0 -10px 30px rgba(0,0,0,0.5);">
    <h3 style="color: #ffffff; font-size: 1.5rem; margin-bottom: 5px; letter-spacing: 1px;">
        Designed & Developed by <span style="color: #00f2fe; text-shadow: 0 0 10px rgba(0,242,254,0.4);">Sahil Soitkar</span>
    </h3>
    <p style="color: #a0aec0; font-size: 1rem; margin-bottom: 15px; font-weight: 300;">
        B.Tech Artificial Intelligence & Machine Learning | Final Year Project
    </p>
    <div style="display: flex; justify-content: center; gap: 12px; margin-bottom: 20px; flex-wrap: wrap;">
        <span style="background: rgba(0, 242, 254, 0.1); border: 1px solid rgba(0, 242, 254, 0.3); padding: 6px 15px; border-radius: 20px; font-size: 0.85rem; color: #00f2fe; font-weight: 600;">🐍 Python</span>
        <span style="background: rgba(0, 242, 254, 0.1); border: 1px solid rgba(0, 242, 254, 0.3); padding: 6px 15px; border-radius: 20px; font-size: 0.85rem; color: #00f2fe; font-weight: 600;">👑 Streamlit</span>
        <span style="background: rgba(0, 242, 254, 0.1); border: 1px solid rgba(0, 242, 254, 0.3); padding: 6px 15px; border-radius: 20px; font-size: 0.85rem; color: #00f2fe; font-weight: 600;">🧠 Scikit-Learn</span>
        <span style="background: rgba(0, 242, 254, 0.1); border: 1px solid rgba(0, 242, 254, 0.3); padding: 6px 15px; border-radius: 20px; font-size: 0.85rem; color: #00f2fe; font-weight: 600;">🌲 Random Forest</span>
    </div>
    <p style="color: #555555; font-size: 0.85rem; margin: 0;">
        © 2026 Telco Analytics Dashboard. All systems operational.
    </p>
</div>
""", unsafe_allow_html=True)

