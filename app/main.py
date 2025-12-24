from fastapi import FastAPI
from app.api.routes import router
from app.core.config import APP_NAME, APP_VERSION

app = FastAPI(
    title=APP_NAME,
    version=APP_VERSION,
    description="Sistem API yang dirancang untuk performa tinggi dan skalabilitas cloud.",
    docs_url="/docs",
    redoc_url="/redoc"
)

app.include_router(router)

@app.get("/")
async def root():
    """Menampilkan pesan selamat datang sederhana.
    
    Titik masuk utama ini digunakan untuk memastikan layanan berjalan 
    dengan normal di lingkungan cloud.

    Returns:
        dict: Berisi pesan status kesiapan aplikasi.
    """
    return {
        "pesan": "Aplikasi FastAPI siap menangani banyak request secara asynchronous"
    }