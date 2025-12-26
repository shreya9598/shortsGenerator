import uvicorn
from fastapi import FastAPI
from config.app_config import AppConfig
from controllers.shorts_controller import router as shorts_router

# 1. Initialize App
app = FastAPI(title="Shorts Generator API")

# 2. Setup Config (Create folders on startup)
@app.on_event("startup")
def startup_event():
    AppConfig.setup_directories()

# 3. Register Controller (Like adding @Controller to Component Scan)
app.include_router(shorts_router)

# 4. Run Server
if __name__ == "__main__":
    # Runs on localhost:8000
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)