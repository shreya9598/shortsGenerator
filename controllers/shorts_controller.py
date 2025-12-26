from fastapi import APIRouter, BackgroundTasks, HTTPException
from models.schemas import VideoRequest, JobResponse
from services.file_service import FileService
from services.video_service import VideoService
import uuid

router = APIRouter()

# Instantiate Services (Singleton pattern)
file_service = FileService()
video_service = VideoService()

# --- Helper Function for Background Processing ---
def process_video_job(url: str, timestamps: list, job_id: str):
    """
    This runs in the background after the API responds.
    """
    print(f"[{job_id}] Starting background processing...")
    try:
        # 1. Download
        source_path = file_service.download_file(url, f"source_{job_id}.mp4")
        
        # 2. Process Loops
        for time in timestamps:
            output_name = f"short_{job_id}_{time.replace(':','-')}.mp4"
            video_service.process_short(source_path, time, output_name)
            
        # 3. Cleanup
        # file_service.cleanup(source_path)
        print(f"[{job_id}] Job Finished Successfully.")
        
    except Exception as e:
        print(f"[{job_id}] Job Failed: {e}")

# --- API Endpoint ---
@router.post("/api/v1/generate-shorts", response_model=JobResponse)
async def create_shorts(request: VideoRequest, background_tasks: BackgroundTasks):
    """
    Equivalent to Spring's @PostMapping
    Receives JSON, starts a background job, and returns 200 OK immediately.
    """
    if not request.url.endswith(".mp4"):
         raise HTTPException(status_code=400, detail="URL must end with .mp4")

    # Generate a Job ID (UUID)
    job_id = str(uuid.uuid4())[:8]

    # Add the heavy lifting to the background queue
    background_tasks.add_task(process_video_job, request.url, request.timestamps, job_id)

    return JobResponse(
        message="Video processing started in background.",
        job_id=job_id,
        status="PROCESSING"
    )