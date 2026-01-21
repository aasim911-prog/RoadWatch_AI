import os
import shutil
import uuid
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import JSONResponse
import uvicorn
import detector

app = FastAPI(title="Road Object Detection API")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Directory setup
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(BASE_DIR)
UPLOADS_DIR = os.path.join(PROJECT_ROOT, "uploads")
OUTPUTS_DIR = os.path.join(PROJECT_ROOT, "outputs")

# Ensure directories exist
os.makedirs(os.path.join(UPLOADS_DIR, "images"), exist_ok=True)
os.makedirs(os.path.join(UPLOADS_DIR, "videos"), exist_ok=True)
os.makedirs(os.path.join(OUTPUTS_DIR, "images"), exist_ok=True)
os.makedirs(os.path.join(OUTPUTS_DIR, "videos"), exist_ok=True)

# Mount outputs directory to serve static files
app.mount("/outputs", StaticFiles(directory=OUTPUTS_DIR), name="outputs")

@app.post("/detect-image")
async def detect_image_endpoint(file: UploadFile = File(...)):
    try:
        # Generate unique filename
        file_ext = file.filename.split(".")[-1]
        unique_name = f"{uuid.uuid4()}.{file_ext}"
        
        input_path = os.path.join(UPLOADS_DIR, "images", unique_name)
        output_filename = f"detected_{unique_name}"
        output_path = os.path.join(OUTPUTS_DIR, "images", output_filename)
        
        # Save uploaded file
        with open(input_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
            
        # Process
        summary = detector.process_image(input_path, output_path)
        
        # Return URL relative to server root + summary
        output_url = f"http://localhost:8000/outputs/images/{output_filename}"
        
        return JSONResponse({
            "status": "success",
            "summary": summary,
            "output_url": output_url
        })
        
    except Exception as e:
        print(f"Error processing image: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/detect-video")
async def detect_video_endpoint(file: UploadFile = File(...)):
    try:
        # Generate unique filename
        file_ext = file.filename.split(".")[-1]
        unique_name = f"{uuid.uuid4()}.{file_ext}"
        
        input_path = os.path.join(UPLOADS_DIR, "videos", unique_name)
        output_filename = f"detected_{uuid.uuid4()}.mp4" # Force mp4 output
        output_path = os.path.join(OUTPUTS_DIR, "videos", output_filename)
        
        # Save uploaded file
        with open(input_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
            
        # Process
        summary = detector.process_video(input_path, output_path)
        
        # Return URL
        output_url = f"http://localhost:8000/outputs/videos/{output_filename}"
        
        return JSONResponse({
            "status": "success",
            "summary": summary,
            "output_url": output_url
        })
        
    except Exception as e:
        print(f"Error processing video: {e}")
        raise HTTPException(status_code=500, detail=str(e))

# Mount frontend directory to serve at root
FRONTEND_DIR = os.path.join(PROJECT_ROOT, "frontend")
app.mount("/", StaticFiles(directory=FRONTEND_DIR, html=True), name="frontend")

if __name__ == "__main__":
    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)
