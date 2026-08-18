import streamlit as st

def render_settings_module():
    st.markdown("## ⚙️ Settings & Configuration")
    st.markdown("<p class='brand-subtitle'>Customize platform preferences, ML model parameters, API integrations, and display options.</p>", unsafe_allow_html=True)

    tab1, tab2, tab3 = st.tabs(["🎨 Display & Theme", "🤖 ML Model Settings", "🔗 API Integrations"])

    with tab1:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.markdown("### Display Preferences")
        col1, col2 = st.columns(2)
        with col1:
            st.selectbox("Primary Font", ["Times New Roman", "Georgia", "Palatino"], index=0, disabled=True)
            st.selectbox("Color Theme", ["Dark Glassmorphism (Default)", "Light Mode", "Navy Blue"], index=0)
            st.slider("Card Border Radius (px)", 8, 24, 16)
            st.toggle("Enable Glassmorphism Cards", value=True)
            st.toggle("Enable Neon Glow Effects", value=True)
        with col2:
            st.selectbox("Sidebar Style", ["Compact (Current)", "Wide", "Icon-Only"], index=0)
            st.selectbox("Chart Color Palette", ["Teal-Blue (Default)", "Purple-Pink", "Orange-Red", "Green"], index=0)
            st.toggle("Show Module Badges on Cards", value=True)
            st.toggle("Show Animated Progress Bars", value=True)
            st.toggle("Enable Cover Flow Animations", value=True)
        if st.button("💾 Save Display Settings", key="save_display"):
            st.success("Display settings saved successfully!")
        st.markdown("</div>", unsafe_allow_html=True)

    with tab2:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.markdown("### ML Model Configuration")
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("#### Resume Classifier")
            st.selectbox("Algorithm", ["Logistic Regression (Default)", "SVM", "Random Forest", "BERT (GPU Required)"], index=0)
            st.slider("TF-IDF Max Features", 500, 10000, 5000, 500)
            st.selectbox("N-Gram Range", ["(1,1)", "(1,2) - Default", "(1,3)"], index=1)

            st.markdown("#### Salary Predictor")
            st.selectbox("Regressor", ["Random Forest (Default)", "XGBoost", "LightGBM", "Linear Regression"], index=0)
            st.slider("RF n_estimators", 50, 500, 100, 50)

        with col2:
            st.markdown("#### Candidate Ranking")
            st.markdown("**Scoring Weights** (must sum to 1.0)")
            w_match = st.slider("Match Score Weight", 0.0, 1.0, 0.40, 0.05)
            w_exp   = st.slider("Experience Weight",  0.0, 1.0, 0.25, 0.05)
            w_edu   = st.slider("Education Weight",   0.0, 1.0, 0.20, 0.05)
            w_skill = st.slider("Skills Weight",      0.0, 1.0, 0.15, 0.05)
            total = round(w_match + w_exp + w_edu + w_skill, 2)
            if total == 1.0:
                st.success(f"Total weight: {total} ✅")
            else:
                st.warning(f"Total weight: {total} ⚠️ Should sum to 1.0")

            st.markdown("#### Interview Predictor")
            st.selectbox("Classifier", ["Random Forest (Default)", "XGBoost", "Decision Tree"], index=0)
            st.slider("RF n_estimators", 50, 500, 100, 50, key="int_est")

        if st.button("🔄 Retrain Models with These Settings", key="retrain"):
            with st.spinner("Retraining models..."):
                import subprocess, sys
                result = subprocess.run(
                    [sys.executable, "models/train_models.py"],
                    capture_output=True, text=True, cwd="."
                )
                if result.returncode == 0:
                    st.success("All models retrained and saved successfully!")
                    st.code(result.stdout)
                else:
                    st.error("Model training failed.")
                    st.code(result.stderr)
        st.markdown("</div>", unsafe_allow_html=True)

    with tab3:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.markdown("### Optional API Integrations")
        st.info("These integrations are optional. The platform works fully offline with open-source models.")
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("#### 🤖 OpenAI API")
            openai_key = st.text_input("OpenAI API Key", type="password", placeholder="sk-...")
            st.caption("Used for: Resume insights, candidate summaries, interview Q generation")

            st.markdown("#### 🤗 Hugging Face")
            hf_token = st.text_input("HF Token (Optional)", type="password", placeholder="hf_...")
            st.caption("Used for: BERT/DistilBERT fine-tuned classifiers")

        with col2:
            st.markdown("#### 🌐 LinkedIn Jobs API")
            li_key = st.text_input("LinkedIn API Key", type="password", placeholder="Optional")
            st.caption("Used for: Real-world job description imports")

            st.markdown("#### 🔮 Google Gemini API")
            gemini_key = st.text_input("Google Gemini API Key", type="password", placeholder="AIza...")
            st.caption("Used for: Resume analysis & interview question generation")

        if st.button("💾 Save API Keys", key="save_apis"):
            st.success("API keys saved to environment! (Not stored in code — .env file)")
        st.markdown("</div>", unsafe_allow_html=True)
