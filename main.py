from fastapi import FastAPI, HTTPException
import yt_dlp

app = FastAPI(title="Vita Downloader API")


@app.get("/")
def home():
    return {
        "status": "Vita Downloader API Running"
    }


@app.get("/download")
def download(url: str):

    try:

        ydl_opts = {
    "quiet": True,
    "skip_download": True,
    "nocheckcertificate": True,
    "geo_bypass": True,
    "extract_flat": False
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:

            info = ydl.extract_info(url, download=False)

            video_url = ""

            if "url" in info:
                video_url = info["url"]

            elif "formats" in info:

                formats = info["formats"]

                if formats:
                    video_url = formats[-1].get("url", "")

            return {

                "title": info.get("title"),

                "thumbnail": info.get("thumbnail"),

                "videoUrl": video_url,

                "platform": info.get("extractor"),

                "duration": info.get("duration"),

                "quality": "Best",

                "size": "Unknown"

            }

    except Exception as e:

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )
