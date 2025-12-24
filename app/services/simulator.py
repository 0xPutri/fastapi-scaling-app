import asyncio
import time

async def proses_berat(durasi: int) -> float:
    """Mensimulasikan beban kerja yang memakan waktu.
    
    Fungsi ini menggunakan jeda asinkron untuk meniru proses komputasi 
    atau I/O tanpa menghentikan eksekusi tugas lainnya.

    Args:
        durasi (int): Jumlah waktu dalam detik untuk simulasi.

    Returns:
        float: Total waktu yang dihabiskan dalam hitungan detik.
    """
    mulai = time.time()
    await asyncio.sleep(durasi)
    selesai = time.time()

    return round(selesai - mulai, 2)