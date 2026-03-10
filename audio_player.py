"""
Zoom Prank Bot - Audio playback to virtual microphone
Downloads YouTube audio with yt-dlp, plays to VB-Audio Virtual Cable
"""
import os
import subprocess
import threading
import time
import sounddevice as sd
import numpy as np
from pydub import AudioSegment
import re

# Config
AUDIO_CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "audio_cache")
os.makedirs(AUDIO_CACHE, exist_ok=True)

_audio_thread = None
_stop_playing = False


def extract_youtube_id(url: str) -> str | None:
    """Extract video ID from YouTube URL."""
    if not url or not url.strip():
        return None
    patterns = [
        r'(?:youtube\.com/watch\?v=|youtu\.be/|youtube\.com/embed/)([a-zA-Z0-9_-]{11})',
        r'([a-zA-Z0-9_-]{11})',
    ]
    for pattern in patterns:
        match = re.search(pattern, url.strip())
        if match:
            return match.group(1)
    return None


def download_youtube_audio(youtube_url: str) -> str | None:
    """
    Download audio from YouTube using yt-dlp.
    Returns path to the downloaded audio file, or None on failure.
    """
    video_id = extract_youtube_id(youtube_url)
    if not video_id:
        return None

    output_path = os.path.join(AUDIO_CACHE, f"{video_id}.mp3")

    if os.path.exists(output_path):
        return output_path

    try:
        cmd = [
            "yt-dlp",
            "-x",
            "--audio-format", "mp3",
            "--audio-quality", "0",
            "-o", output_path.replace(".mp3", ".%(ext)s"),
            "--no-playlist",
            youtube_url,
        ]
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
        if result.returncode != 0:
            return None
        # yt-dlp may output with different extension
        for ext in [".mp3", ".m4a", ".webm"]:
            p = output_path.replace(".mp3", ext)
            if os.path.exists(p):
                if ext != ".mp3":
                    # Convert to mp3 with pydub for consistency
                    audio = AudioSegment.from_file(p)
                    audio.export(output_path, format="mp3")
                    try:
                        os.remove(p)
                    except Exception:
                        pass
                return output_path
        return output_path if os.path.exists(output_path) else None
    except Exception:
        return None


def get_vb_cable_device() -> int | None:
    """
    Find the VB-Audio Virtual Cable input device index.
    CABLE Input = where we play audio (shows as speaker/output in our list).
    In sounddevice, output devices - we need the one named "CABLE Input" or similar.
    """
    devices = sd.query_devices()
    for i, dev in enumerate(devices):
        name = (dev.get("name") or "").upper()
        max_output = dev.get("max_output_channels", 0)
        if max_output > 0 and ("CABLE" in name or "VB-AUDIO" in name or "VB CABLE" in name):
            # Prefer "CABLE Input" - that's the virtual speaker we play TO
            if "INPUT" in name or "CABLE" in name:
                return i
    # Fallback: return first CABLE/VB device
    for i, dev in enumerate(devices):
        name = (dev.get("name") or "").upper()
        max_output = dev.get("max_output_channels", 0)
        if max_output > 0 and ("CABLE" in name or "VB-AUDIO" in name):
            return i
    return None


def _play_audio_worker(file_path: str, device_id: int | None):
    """Worker thread to play audio to the virtual cable."""
    global _stop_playing
    _stop_playing = False
    try:
        audio = AudioSegment.from_file(file_path)
        samples = np.array(audio.get_array_of_samples())
        if audio.channels == 2:
            samples = samples.reshape((-1, 2))
        samples = samples.astype(np.float32) / 32768.0
        sr = audio.frame_rate

        chunk_size = int(sr * 0.1)  # 100ms chunks
        pos = 0
        while pos < len(samples) and not _stop_playing:
            end = min(pos + chunk_size, len(samples))
            chunk = samples[pos:end]
            if len(chunk.shape) == 1:
                chunk = chunk.reshape(-1, 1)
            try:
                if device_id is not None:
                    sd.play(chunk, sr, device=device_id, blocking=True)
                else:
                    sd.play(chunk, sr, blocking=True)
            except Exception:
                sd.play(chunk, sr, blocking=True)
            pos = end
    except Exception:
        pass


def play_youtube_audio(youtube_url: str) -> tuple[bool, str]:
    """
    Download YouTube audio and play it to the virtual cable.
    Zoom should use CABLE Output as microphone to hear it.
    Returns (success, message).
    """
    global _audio_thread, _stop_playing

    file_path = download_youtube_audio(youtube_url)
    if not file_path or not os.path.exists(file_path):
        return False, "Could not download audio from the YouTube link. Check the URL and try again."

    device_id = get_vb_cable_device()
    if device_id is None:
        return False, (
            "VB-Audio Virtual Cable not found. "
            "Please install it from https://vb-audio.com/Cable/ and set Zoom to use 'CABLE Output' as microphone."
        )

    _stop_playing = False
    _audio_thread = threading.Thread(target=_play_audio_worker, args=(file_path, device_id))
    _audio_thread.daemon = True
    _audio_thread.start()
    return True, "Playing audio to virtual microphone. Make sure Zoom uses 'CABLE Output' as your mic."


def stop_audio():
    """Stop the currently playing audio."""
    global _stop_playing
    _stop_playing = True
    time.sleep(0.2)
