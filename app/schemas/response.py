from pydantic import BaseModel, Field

class ResponseModel(BaseModel):
    """Model representasi standar untuk respons API.
    
    Menyediakan struktur data yang konsisten untuk menyampaikan pesan status 
    dan hasil perhitungan waktu proses kepada klien.
    """
    pesan: str = Field(..., example="Permintaan berhasil diproses")
    waktu_proses: float = Field(..., example=2.01)

    class Config:
        schema_extra = {
            "example": {
                "pesan": "Permintaan berhasil diproses tanpa blocking",
                "waktu_proses": 2.0
            }
        }