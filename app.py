from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
import subprocess
import uuid
import os

app = FastAPI()

@app.get("/")
def home():
    return {"status": "YouTube Clipper API is running!"}

@app.post("/trim")
def trim_video(payload: dict):
    youtube_url = payload.get("youtube_url")
    start_time = payload.get("start_time") # formát "MM:SS" alebo sekundy
    end_time = payload.get("end_time")     # formát "MM:SS" alebo sekundy

    if not youtube_url or not start_time or not end_time:
        raise HTTPException(status_code=400, detail="Missing required parameters.")

    output_filename = f"clip_{uuid.uuid4().hex[:8]}.mp4"
    output_path = os.path.join("/tmp", output_filename)

    # yt-dlp príkaz na orezanie priamo pri sťahovaní
    cmd = [
        "yt-dlp",
        "--download-sections", f"*{start_time}-{end_time}",
        "-f", "bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best",
        "--force-overwrites",
        "-o", output_path,
        youtube_url
    ]

    try:
        subprocess.run(cmd, check=True)
        return FileResponse(
            output_path, 
            media_type="video/mp4", 
            filename=output_filename
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
