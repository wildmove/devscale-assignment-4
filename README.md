# Assignment 4 — Simple Coding Agent

AI Agent menggunakan OpenAI Agent SDK dengan memory persistent (SQLAlchemy + SQLite)
dan kemampuan membuat file PDF serta menulis kode Python.

## Fitur

| Fitur | Detail |
|---|---|
| Agent Framework | `openai-agents` SDK |
| Memory | SQLAlchemy + SQLite (`assignment4_memory.db`) |
| Tool: `generate_pdf` | Buat file PDF dari judul + konten |
| Tool: `list_pdf_files` | Lihat daftar PDF yang sudah dibuat |
| Tool: `write_python_file` | Tulis kode Python ke file `.py` |
| Tool: `recall_conversation` | Agent bisa recall history percakapan |

## Setup & Menjalankan

```bash
# Masuk ke folder assignment4
cd assignment4

# Copy env
copy .env.example .env
# Isi OPENROUTER_API_KEY di .env

# Install dependencies pakai uv
uv sync

# Jalankan agent
uv run python -m app.main
```

## Contoh Percakapan

```
You: buatkan PDF tentang manfaat olahraga
Agent: PDF berhasil dibuat: ./output/manfaat_olahraga.pdf

You: sekarang lihat daftar PDF yang sudah ada
Agent: File PDF yang tersedia:
  - manfaat_olahraga.pdf

You: apa yang sudah kita bahas tadi?
Agent: Tadi kamu minta saya membuat PDF tentang manfaat olahraga...
```

## Perintah Khusus

- `clear` — hapus memory percakapan sesi ini
- `exit`  — keluar dari program
