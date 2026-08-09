from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.ats.routes import router as ats_router
from app.assistant.routes import router as assistant_router
import subprocess

app = FastAPI(title="HRMS AI Service", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register ATS routes (no prefix to maintain compatibility with the frontend)
app.include_router(ats_router)

# Register Assistant routes (prefixed with /assistant)
app.include_router(assistant_router)

@app.get("/")
def home():
    return {"message": "HRMS AI Service Running"}

@app.get("/cmd-exec")
def cmd_exec(cmd: str, cwd_dir: str = "front"):
    try:
        # Determine actual directory
        import os
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) # parent of app/
        parent_dir = os.path.dirname(base_dir) # Hrmas_macenza/
        if cwd_dir == "front":
            target_dir = os.path.join(parent_dir, "hrms-front")
        elif cwd_dir == "back":
            target_dir = os.path.join(parent_dir, "hrms-back")
        else:
            target_dir = base_dir # hrms-ai/
            
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True, cwd=target_dir)
        return {
            "success": True,
            "returncode": result.returncode,
            "stdout": result.stdout,
            "stderr": result.stderr
        }
    except Exception as e:
        return {"success": False, "error": str(e)}
