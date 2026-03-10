"""
Zoom Prank Bot - Flask Web Application
"""
import os
from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from werkzeug.utils import secure_filename

from config import UPLOAD_FOLDER, PROFILE_IMAGES
from zoom_bot import bot_instance
from audio_player import play_youtube_audio, stop_audio

app = Flask(__name__)
CORS(app)
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024 * 1024  # 16MB max upload
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["PROFILE_IMAGES"] = PROFILE_IMAGES

ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "gif", "webp"}


def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/status", methods=["GET"])
def api_status():
    return jsonify({"connected": bot_instance.is_connected()})


@app.route("/api/join", methods=["POST"])
def api_join():
    data = request.form or request.get_json(force=True, silent=True) or {}
    zoom_link = data.get("zoom_link", "").strip()
    display_name = data.get("display_name", "Guest").strip() or "Guest"
    
    profile_path = None
    if "profile_image" in request.files:
        f = request.files["profile_image"]
        if f and f.filename and allowed_file(f.filename):
            filename = secure_filename(f.filename)
            filepath = os.path.join(PROFILE_IMAGES, f"profile_{filename}")
            f.save(filepath)
            profile_path = filepath
    elif data.get("profile_path"):
        p = data.get("profile_path")
        if p:
            profile_path = p if os.path.isabs(p) else os.path.join(PROFILE_IMAGES, os.path.basename(p))
    
    success, message = bot_instance.join_meeting(zoom_link, display_name, profile_path)
    return jsonify({"success": success, "message": message})


@app.route("/api/leave", methods=["POST"])
def api_leave():
    success, message = bot_instance.leave_meeting()
    return jsonify({"success": success, "message": message})


@app.route("/api/play-sound", methods=["POST"])
def api_play_sound():
    data = request.get_json(force=True, silent=True) or request.form or {}
    youtube_link = data.get("youtube_link", "").strip()
    if not youtube_link:
        return jsonify({"success": False, "message": "Please provide a YouTube link."})
    success, message = play_youtube_audio(youtube_link)
    return jsonify({"success": success, "message": message})


@app.route("/api/stop-sound", methods=["POST"])
def api_stop_sound():
    stop_audio()
    return jsonify({"success": True, "message": "Stopped audio."})


if __name__ == "__main__":
    from config import HOST, PORT
    print(f"\n  Zoom Prank Bot - Open in browser: http://{HOST}:{PORT}\n")
    app.run(host=HOST, port=PORT, debug=False, threaded=True)
