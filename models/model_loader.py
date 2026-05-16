import logging
from models.facenet_model import FaceNetModel
from utils.gpu_utils import get_device

logger = logging.getLogger("ModelLoader")

def load_model(config):
    """Factory function to load the specified model."""
    model_name = config.get("models", {}).get("selected_model", "facenet").lower()
    device_type = config.get("models", {}).get("device", "auto")
    
    device = get_device(device_type)
    
    if model_name == "facenet":
        return FaceNetModel(device=device)

    # Optional models (require extra deps). Import lazily so Facenet works without deepface.
    if model_name == "arcface":
        try:
            from models.arcface_model import ArcFaceModel
            return ArcFaceModel(device=device)
        except ModuleNotFoundError as e:
            logger.error(f"ArcFace requires extra dependencies: {e}. Falling back to Facenet.")
            return FaceNetModel(device=device)

    if model_name == "deepface":
        try:
            from models.deepface_model import DeepFaceModel
            return DeepFaceModel(device=device)
        except ModuleNotFoundError as e:
            logger.error(f"DeepFace requires extra dependencies: {e}. Falling back to Facenet.")
            return FaceNetModel(device=device)

    logger.error(f"Unsupported model selected: {model_name}. Defaulting to FaceNet.")
    return FaceNetModel(device=device)
