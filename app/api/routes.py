from fastapi import APIRouter
from app.services.simulator import proses_berat
from app.schemas.response import ResponseModel

router = APIRouter()

@router.get("/simulasi", response_model=ResponseModel, summary="Simulasi beban server secara asynchronus")
async def simulasi_scaling(durasi: int = 2):
    """Menjalankan simulasi pemrosesan beban kerja.
    
    Endpoint ini memanggil fungsi asinkron untuk mensimulasikan tugas berat 
    tanpa menghambat (blocking) aliran request lainnya.

    Args:
        durasi (int): Lama waktu simulasi dalam satuan detik.

    Returns:
        dict: Informasi keberhasilan proses dan durasi waktu yang dihabiskan.
    """
    waktu = await proses_berat(durasi)

    return {
        "pesan": "Permintaan berhasil diproses tanpa blocking",
        "waktu_proses": waktu
    }