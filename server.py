from openenv.core.env_server import create_fastapi_app
from env import EmailEnv # This is the class
from models import Action, Observation

# IMPORTANT: We pass 'EmailEnv' (the class), NOT 'EmailEnv()'
app = create_fastapi_app(EmailEnv, Action, Observation)

if __name__ == "__main__":
    import uvicorn
    # Port 7860 for Hugging Face compatibility
    uvicorn.run(app, host="0.0.0.0", port=7860)
  