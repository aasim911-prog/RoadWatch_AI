# Road Object Detection Full-Stack App

A full-stack web application for detecting road objects (Vehicles, Humans, Animals) in images and videos, powered by YOLOv8 and FastAPI.

## Features
- **Image Detection**: Upload an image to detect objects and see counts.
- **Video Detection**: Upload a video to process frames and count max concurrent objects.
- **Specific Classes**: Detects Cars, Buses, Trucks, Motorcycles, Persons, Dogs, Horses, and Sheep.
- **Modern UI**: Clean drag-and-drop interface.

## Project Structure
This project follows a strict structure:
- `backend/`: FastAPI server and YOLOv8 logic.
- `frontend/`: HTML/CSS/JS client.
- `uploads/`: Stores uploaded raw files.
- `outputs/`: Stores processed annotated files.

## Prerequisites
- Python 3.9+
- pip

## Installation

1. **Backend Setup**
   Navigate to the `backend` directory:
   ```bash
   cd backend
   ```
   
   Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
   *Note: This will install `ultralytics`, `fastapi`, `uvicorn`, `opencv-python`, and others.*

2. **Frontend Setup**
   No installation required. Just open `frontend/index.html` in your browser.

## Running the Application

1. **Start the Backend Server**
   From the `backend` directory:
   ```bash
   python app.py
   ```
   The server will start at `http://localhost:8000`.

2. **Launch the Frontend**
   Open `frontend/index.html` in your web browser.

3. **Usage**
   - Drag and drop an image or video file into the respective box.
   - Wait for processing.
   - View the annotated result and the count summary below it.

## Limitations
- **Video Processing Speed**: Processing is done on CPU (unless GPU is available/configured) frame-by-frame, so long videos may take time.
- **Model**: Uses `yolov8n.pt` (nano) for speed, which may be less accurate than larger models.
- **No Tracking**: Object counts in videos represent the maximum number of objects seen in a single frame, not total unique objects across the video.

## Future Improvements
- Add object tracking (SORT/DeepSORT) to count unique objects in videos.
- Add GPU support for faster inference.
- Implement progress bars for video processing.
