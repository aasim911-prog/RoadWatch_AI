import cv2
import os
from ultralytics import YOLO
from utils import ALLOWED_CLASSES, count_detections

# Global model loader
model = None

def load_model():
    global model
    if model is None:
        # Load the model.
        model_path = os.path.join(os.path.dirname(__file__), "models", "yolov8n.pt")
        if os.path.exists(model_path):
            model = YOLO(model_path)
        else:
            model = YOLO("yolov8n.pt") # Fallback to auto-download

def process_image(input_path, output_path):
    load_model()
    
    # Run inference with filtering
    results = model(input_path, classes=ALLOWED_CLASSES, verbose=False)
    result = results[0]
    
    # Save the annotated image
    result.save(filename=output_path)
    
    # Count
    if result.boxes:
        summary = count_detections(result.boxes, range(len(result.boxes)))
    else:
        summary = {"Vehicles": 0, "Humans": 0, "Animals": 0, "details": {}}
    
    return summary

def process_video(input_path, output_path):
    load_model()
    
    cap = cv2.VideoCapture(input_path)
    if not cap.isOpened():
        raise ValueError("Could not open video file")
    
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps = cap.get(cv2.CAP_PROP_FPS)
    
    # Define codec and create VideoWriter with Fallback
    # Try H.264 (avc1) first for browser compatibility
    codec_name = 'avc1'
    fourcc = cv2.VideoWriter_fourcc(*codec_name)
    out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))
    
    if not out.isOpened():
        print(f"Warning: {codec_name} codec failed. Falling back to mp4v.")
        codec_name = 'mp4v'
        fourcc = cv2.VideoWriter_fourcc(*codec_name)
        out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))
    
    max_counts = {"Vehicles": 0, "Humans": 0, "Animals": 0}
    max_details = {}
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
            
        # Run inference on the frame
        results = model(frame, classes=ALLOWED_CLASSES, verbose=False)
        result = results[0]
        
        # Draw boxes
        annotated_frame = result.plot()
        
        # Update counts
        if result.boxes:
            current_summary = count_detections(result.boxes, range(len(result.boxes)))
            
            # Update main categories
            for key in ["Vehicles", "Humans", "Animals"]:
                max_counts[key] = max(max_counts[key], current_summary.get(key, 0))
            
            # Update details
            current_details = current_summary.get("details", {})
            for key, val in current_details.items():
                max_details[key] = max(max_details.get(key, 0), val)
            
        out.write(annotated_frame)
        
    cap.release()
    out.release()
    
    max_counts["details"] = max_details
    return max_counts
