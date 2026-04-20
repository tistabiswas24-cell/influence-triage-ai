import streamlit as st
import time
import pandas as pd
from gmail_bridge import fetch_latest_emails

# 1. Page setup
st.set_page_config(page_title="Influence Triage AI", page_icon="🛡️", layout="wide")

# Initialize Session State (so numbers stay on screen)
if 'emails_scanned' not in st.session_state:
    st.session_state.emails_scanned = 0
if 'optimization_score' not in st.session_state:
    st.session_state.optimization_score = 0.0

st.title("🛡️ Influence Triage: Autonomous Email Agent")
st.markdown("---")

# 2. Layout: Metrics
col1, col2, col3 = st.columns(3)
with col1:
    emails_stat = st.metric("Emails Scanned", st.session_state.emails_scanned)
with col2:
    score_stat = st.metric("Optimization Score", f"{st.session_state.optimization_score}")
with col3:
    status_placeholder = st.empty()
    if st.session_state.emails_scanned == 0:
        status_placeholder.info("Status: Ready")
    else:
        status_placeholder.success("Status: Mission Complete")

# 3. Sidebar Control Panel
st.sidebar.header("Agent Control Panel")
confidence_threshold = st.sidebar.slider("AI Confidence Threshold", 0.0, 1.0, 0.85)

# --- THE MAIN BUTTON LOGIC ---
if st.sidebar.button("🚀 DEPLOY AGENT", use_container_width=True):
    st.write("### 📺 Live Activity Feed")
    
    with st.spinner('Syncing with Gmail API...'):
        try:
            # Fetch real emails from your bridge
            emails = fetch_latest_emails()
            
            if emails:
                results = []
                for i, email in enumerate(emails, 1):
                    status_placeholder.warning(f"Status: Analyzing Email {i}...")
                    
                    with st.chat_message("assistant"):
                        st.write(f"🔍 **Analyzing Inbox Item #{i}...**")
                        # Show a snippet of the real email
                        st.text(f"Snippet: {email['snippet'][:100]}...")
                        time.sleep(1) # Simulating AI thinking
                        
                        # logic for action (Mock logic for now)
                        action = "ESCALATE" if i % 2 == 0 else "IGNORE"
                        results.append({"ID": i, "Snippet": email['snippet'][:50], "Action": action})
                        
                        st.success(f"Action Taken: **{action}** | Confidence: {confidence_threshold}")
                    
                    # Update metrics live in session state
                    st.session_state.emails_scanned = i
                    st.session_state.optimization_score = float(i) * 2.5 # Mock score
                    
                    emails_stat.metric("Emails Scanned", st.session_state.emails_scanned)
                    score_stat.metric("Optimization Score", st.session_state.optimization_score)

                status_placeholder.success("Status: Mission Complete")
                st.balloons()
                
                st.write("### 📊 Batch Summary")
                st.table(pd.DataFrame(results))
            else:
                st.warning("No unread emails found in your Gmail.")
                
        except Exception as e:
            st.error(f"Failed to connect to Gmail: {e}")    