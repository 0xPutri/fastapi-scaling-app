# FastAPI Scaling App

Aplikasi web sederhana menggunakan FastAPI yang dirancang untuk menangani banyak permintaan pengguna secara bersamaan dengan asynchronous programming.

## Fitur

- Endpoint simulasi beban server
- FastAPI asynchronous
- Mendukung concurrent request
- Siap untuk scaling

## Endpoint

- `/` : Halaman utama
- `/simulasi?durasi=2` : Simulasi proses berat secara asynchronous

## Menjalankan Aplikasi

```bash
uvicorn app.main:app --workers 4
```

## Pengujian

Pengujian dilakukan menggunakan Apache Benchmark:

```bash
ab -n 50 -c 10 http://localhost:8000/simulasi?durasi=2
```

Hasil pengujian menunjukkan seluruh request berhasil diproses tanpa kegagalan.

## Catatan

Project ini dibuat untuk memenuhi tugas *Working with Clouds* pada mata kuliah Komputasi Awan dan Terdistribusi.