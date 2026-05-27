#!/usr/bin/env python3
"""
AI Audio Detection Tool
Detects whether an audio file is AI-generated or human-recorded using
audio signal analysis (MFCC, ZCR, RMS, Spectral Contrast).

Requirements: librosa, numpy
"""

import librosa
import numpy as np


def detect_ai_audio(file_path):
    """
    Analyze an audio file and return a suspicion score for AI generation.

    Args:
        file_path: Path to the audio file (.wav, .ogg, .mp3, etc.)

    Returns:
        dict: Contains score, verdict, reasons, and raw feature values
    """
    # Load audio (mono, 16kHz)
    y, sr = librosa.load(file_path, sr=16000)
    duration = len(y) / sr

    # Extract features
    mfcc = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=13)
    zcr = librosa.feature.zero_crossing_rate(y)[0]
    rms = librosa.feature.rms(y=y)[0]
    spec_contrast = librosa.feature.spectral_contrast(y=y, sr=sr)

    # Variance metrics
    mfcc_var = np.var(mfcc)
    mfcc_mean_var = np.var(np.mean(mfcc, axis=1))
    zcr_var = np.var(zcr)
    rms_var = np.var(rms)
    spec_contrast_var = np.var(spec_contrast)

    # Print raw features
    print(f"\n{'='*60}")
    print(f"File: {file_path}")
    print(f"Duration: {duration:.2f}s")
    print(f"MFCC Variance: {mfcc_var:.2f}")
    print(f"MFCC Mean Var: {mfcc_mean_var:.2f}")
    print(f"ZCR Variance: {zcr_var:.6f}")
    print(f"RMS Variance: {rms_var:.6f}")
    print(f"Spectral Contrast Var: {spec_contrast_var:.2f}")

    # Scoring system
    score = 0
    reasons = []

    if mfcc_var < 3000:
        score += 35
        reasons.append(f"Low MFCC variance ({mfcc_var:.0f}) - synthetic smoothness")
    elif mfcc_var < 8000:
        score += 15
        reasons.append(f"Moderate MFCC variance ({mfcc_var:.0f})")

    if mfcc_mean_var < 1000:
        score += 35
        reasons.append(f"Very low MFCC mean variance ({mfcc_mean_var:.0f}) - flat pitch")
    elif mfcc_mean_var < 5000:
        score += 15
        reasons.append(f"Low MFCC mean variance ({mfcc_mean_var:.0f})")

    if zcr_var > 0.008:
        score += 15
        reasons.append(f"High ZCR variance ({zcr_var:.6f}) - unnatural transitions")

    if rms_var > 0.008:
        score += 15
        reasons.append(f"High RMS variance ({rms_var:.6f}) - inconsistent energy")

    print(f"\nSuspicion Score: {score}/100")
    for i, r in enumerate(reasons, 1):
        print(f"  {i}. {r}")

    # Verdict
    print(f"\n{'='*50}")
    if score >= 60:
        verdict = "LIKELY AI-GENERATED"
    elif score >= 30:
        verdict = "PROBABLY AI-GENERATED"
    elif score >= 15:
        verdict = "UNCERTAIN"
    else:
        verdict = "LIKELY REAL HUMAN"
    print(f"VERDICT: {verdict}")
    print(f"{'='*50}")

    return {
        "score": score,
        "verdict": verdict,
        "reasons": reasons,
        "features": {
            "mfcc_var": mfcc_var,
            "mfcc_mean_var": mfcc_mean_var,
            "zcr_var": zcr_var,
            "rms_var": rms_var,
            "spec_contrast_var": spec_contrast_var,
            "duration": duration
        }
    }


if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print("Usage: python ai_audio_detection.py <audio_file>")
        print("Example: python ai_audio_detection.py samples/voice.wav")
        sys.exit(1)

    file_path = sys.argv[1]
    detect_ai_audio(file_path)
