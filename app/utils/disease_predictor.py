from pathlib import Path

from app.schemas.scan import DiseasePredictionResult


def predict_disease_from_image(image_path: str) -> DiseasePredictionResult:
    """
    Beginner-friendly placeholder prediction logic.
    Replace this with a trained ML model when ready.
    """
    filename = Path(image_path).name.lower()

    if "blight" in filename:
        return DiseasePredictionResult(
            disease_name="Early Blight",
            confidence=0.86,
            recommendations=[
                "Remove infected leaves immediately.",
                "Use copper-based fungicide once every 7 days.",
                "Avoid overhead watering in the evening.",
            ],
        )
    if "rust" in filename:
        return DiseasePredictionResult(
            disease_name="Leaf Rust",
            confidence=0.81,
            recommendations=[
                "Improve air circulation around plants.",
                "Apply recommended rust-control fungicide.",
                "Remove crop residue after harvest.",
            ],
        )

    return DiseasePredictionResult(
        disease_name="Healthy / Unknown",
        confidence=0.72,
        recommendations=[
            "Continue regular monitoring every 3-5 days.",
            "Maintain balanced fertilizer schedule.",
            "Capture clearer close-up leaf images for better predictions.",
        ],
    )
