Influence Triage: Autonomous Email Agent
​Influence Triage is an intelligent email management ecosystem designed to automate high-stakes communication filtering. By combining a robust Python backend with a reactive Streamlit dashboard, the agent autonomously scans Gmail inboxes and classifies messages based on a dynamic AI confidence threshold.
​👥 Development Team
​Backend Architecture & API Integration: Priyangshu Mukherjee
​Frontend Development & UI/UX: Tista Biswas
​🗺️ System Workflow (Node-Based Map)
​The architecture is designed as a modular data pipeline. Each "Node" represents a critical stage in the automation process.
​1. Trigger Node (User Interface)
​Action: User adjusts the AI Confidence Slider (e.g., to 0.85) and clicks 🚀 DEPLOY AGENT.
​Input: Transfers threshold parameters and execution signals to the logic layer.
​2. Authentication Node (Security Layer)
​Logic: The backend checks for a valid token.json.
​Process: If expired or missing, it triggers an OAuth 2.0 handshake using credentials.json to secure a fresh authorized session from Google.
​3. Extraction Node (Gmail API)
​Action: Establishes a connection to the Gmail v1 API.
​Filtering: Executes a targeted query for is:unread messages within the INBOX label.
​Output: Passes a structured JSON array of email snippets and metadata to the engine.
​4. Inference Node (The Triage Engine)
​Logic: An iterative processing loop evaluates each email snippet.
​Evaluation: The backend compares the internal AI score against the user-defined 0.85 threshold.
​Branching:
​High Confidence (>= 0.85): Flagged as ESCALATE / PRIORITY.
​Low Confidence (< 0.85): Flagged as IGNORE / STAY IN INBOX.
​5. Sync Node (UI Rendering)
​Action: Pipes live data updates back to the Streamlit dashboard.
​Visualization: Real-time rendering of the Live Activity Feed, incrementing the Emails Scanned metric, and updating the Optimization Score.
​🛠️ Tech Stack
​Language: Python 3.10+
​UI Framework: Streamlit (Reactive State Management)
​APIs: Google Gmail API, OAuth 2.0
​Data Structures: JSON & Pandas DataFrames
​📦 Installation & Setup
1. Clone & Environment:
git clone https://github.com/[your-username]/influence-triage.git
cd influence-triage
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
2. Authentication:
Place your credentials.json in the root folder and run the bridge to generate your session token:
python gmail_bridge.py
3. Launch Dashboard:
streamlit run app.py
🔒 Security & Git Compliance
​To prevent unauthorized access to the Google Cloud Project, the following sensitive files are explicitly excluded via .gitignore:
​credentials.json (OAuth Client Secrets)
​token.json (Authorized Session Keys)
​.env (Environment Variables)
​venv/ (Local Environment)
​📈 Roadmap
​[ ] Integration of real-time LLM scoring (Gemini 1.5 Pro).
​[ ] Automated "Draft Reply" generation for high-priority leads.
​[ ] Multi-label classification (Finance, Social, and Technical).