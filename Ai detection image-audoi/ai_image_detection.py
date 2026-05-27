#!/usr/bin/env python3
"""
AI Image Detection Tool
Detects whether an image is AI-generated or real/human using
a Hugging Face transformer model (umm-maybe/AI-image-detector).

Requirements: transformers, torch, pillow, huggingface_hub
"""

import sys
import os
from PIL import Image
from transformers import pipeline

# Optional: Login to Hugging Face if you have a token
# Uncomment and add your token if the model requires authentication
# from huggingface_hub import login
# login(token="hf_your_token_here")

# Load the detector once (global for efficiency)
print("Loading AI image detection model...")
detector = pipeline("image-classification", model="umm-maybe/AI-image-detector")
print("Model loaded.\n")


def detect_ai_image(image_path):
    """
    Analyze an image and determine if it's AI-generated or real.

    Args:
        image_path: Path to the image file (.png, .jpg, .jpeg, etc.)

    Returns:
        dict: Contains verdict, ai_score, human_score, and raw results
    """
    image = Image.open(image_path).convert("RGB")
    results = detector(image)

    print(f"\n{'='*60}")
    print(f"File: {image_path}")
    print(f"{'='*60}")

    for r in results:
        print(f"  {r['label']}: {r['score']*100:.2f}%")

    # Determine scores based on label names
    ai_score = 0.0
    human_score = 0.0

    for r in results:
        label = r['label'].lower()
        if any(word in label for word in ['artificial', 'ai', 'fake', 'generated', 'synthetic']):
            ai_score = max(ai_score, r['score'])
        elif any(word in label for word in ['human', 'real', 'natural', 'authentic']):
            human_score = max(human_score, r['score'])

    # Verdict
    print(f"\n{'='*50}")
    if ai_score > human_score:
        print("🔴 VERDICT: AI-GENERATED IMAGE")
        verdict = "AI"
    else:
        print("🟢 VERDICT: REAL/HUMAN IMAGE")
        verdict = "HUMAN"
    print(f"{'='*50}")

    return {
        "verdict": verdict,
        "ai_score": ai_score,
        "human_score": human_score,
        "raw_results": results
    }


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python ai_image_detection.py <image_file>")
        print("Example: python ai_image_detection.py samples/photo.jpg")
        sys.exit(1)

    file_path = sys.argv[1]
    detect_ai_image(file_path)
