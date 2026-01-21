from collections import defaultdict

# COCO Classes mapping for YOLOv8
# 0: person
# 1: bicycle
# 2: car
# 3: motorcycle
# 5: bus
# 7: truck
# 16: dog
# 17: horse
# 18: sheep

ALLOWED_CLASSES = [0, 2, 3, 5, 7, 16, 17, 18]

CLASS_NAMES_MAP = {
    0: "person",
    2: "car",
    3: "motorcycle",
    5: "bus",
    7: "truck",
    16: "dog",
    17: "horse",
    18: "sheep"
}

CATEGORY_MAP = {
    "person": "Humans",
    "car": "Vehicles",
    "motorcycle": "Vehicles",
    "bus": "Vehicles",
    "truck": "Vehicles",
    "dog": "Animals",
    "horse": "Animals",
    "sheep": "Animals"
}

def filter_detections(boxes):
    """
    Filter YOLOv8 boxes to keep only allowed classes.
    """
    filtered_indices = []
    if boxes is None:
        return filtered_indices
        
    for i, cls in enumerate(boxes.cls):
        if int(cls) in ALLOWED_CLASSES:
            filtered_indices.append(i)
    return filtered_indices

def count_detections(boxes, filtered_indices):
    """
    Count the number of detected objects per broad category (Vehicles, Humans, Animals).
    """
    summary = {
        "Vehicles": 0,
        "Humans": 0,
        "Animals": 0
    }
    
    # If filtered_indices is None or empty, return empty details
    if not filtered_indices:
        summary["details"] = {}
        return summary
        
    details = defaultdict(int)
    for i in filtered_indices:
        cls_id = int(boxes.cls[i])
        cls_name = CLASS_NAMES_MAP.get(cls_id)
        if cls_name:
            category = CATEGORY_MAP.get(cls_name)
            if category:
                summary[category] += 1
                details[cls_name] += 1
    
    summary["details"] = dict(details)
    return summary
