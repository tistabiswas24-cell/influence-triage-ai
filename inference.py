import os
import json
import google.generativeai as genai
from env import EmailEnv
from dotenv import load_dotenv

# 1. Load the Gemini Key
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# 2. Initialize the Free Model
model = genai.GenerativeModel('gemini-2.5-flash')

def run():
    env = EmailEnv()
    obs = env.reset()
    done = False
    total_reward = 0

    print("--- Starting Gemini Email Triage Agent ---")

    while not done:
        prompt = f"""
        Analyze this email and return ONLY a JSON object.
        JSON keys: "category" (spam/normal/urgent), "priority" (low/medium/high), "action" (ignore/reply/escalate).
        
        Email: {obs.email}
        """
        
        # Call Gemini
        response = model.generate_content(prompt)
        
        try:
            # Clean up Gemini's response (removes ```json formatting if present)
            raw_text = response.text.replace('```json', '').replace('```', '').strip()
            action_data = json.loads(raw_text)
            
            # Step the environment
            obs, reward, done, _ = env.step(action_data)
            total_reward += reward
            print(f"Action: {action_data['action']} | Reward: {reward}")
            
        except Exception as e:
            print(f"Error parsing Gemini response: {e}")
            break

    print(f"--- Final Score: {total_reward} ---")

if __name__ == "__main__":
    run()