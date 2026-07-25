from fastapi import FastAPI

app = FastAPI(title="Vita Downloader API")


@app.get("/")
def home():
    return {
        "status": "Vita Downloader API Running"
    }


@app.get("/download")
def download(url: str):
    return {
        "title": "Sample Video",
        "thumbnail": "https://via.placeholder.com/600",
        "videoUrl": url,
        "platform": "Unknown",
        "duration": "00:00",
        "quality": "720p",
        "size": "0MB"
    }
