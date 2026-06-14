"""
Tools untuk coding agent:
- generate_pdf  : buat file PDF dari judul + konten
- list_pdf_files: lihat PDF yang sudah dibuat
- read_text_file: baca isi file teks
"""

import os
from pathlib import Path

from agents import function_tool
from fpdf import FPDF

OUTPUT_DIR = Path("./output")
OUTPUT_DIR.mkdir(exist_ok=True)


@function_tool
def generate_pdf(filename: str, title: str, content: str) -> str:
    """
    Buat file PDF dengan judul dan isi teks.

    Args:
        filename: Nama file PDF (tanpa ekstensi, contoh: 'laporan')
        title:    Judul yang muncul di bagian atas PDF
        content:  Isi konten PDF dalam bentuk teks biasa

    Returns:
        Path file PDF yang sudah dibuat
    """
    if not filename.endswith(".pdf"):
        filename = filename + ".pdf"

    output_path = OUTPUT_DIR / filename

    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()

    # Judul
    pdf.set_font("Helvetica", style="B", size=18)
    pdf.set_fill_color(41, 128, 185)
    pdf.set_text_color(255, 255, 255)
    pdf.cell(0, 14, title, new_x="LMARGIN", new_y="NEXT", align="C", fill=True)
    pdf.ln(6)

    # Konten
    pdf.set_font("Helvetica", size=11)
    pdf.set_text_color(30, 30, 30)
    pdf.multi_cell(0, 7, content)

    pdf.output(str(output_path))
    return f"PDF berhasil dibuat: {output_path.resolve()}"


@function_tool
def list_pdf_files() -> str:
    """
    Tampilkan daftar file PDF yang sudah ada di folder output.

    Returns:
        Daftar nama file PDF, atau pesan jika belum ada.
    """
    files = list(OUTPUT_DIR.glob("*.pdf"))
    if not files:
        return "Belum ada file PDF di folder output."
    return "File PDF yang tersedia:\n" + "\n".join(f"  - {f.name}" for f in files)


@function_tool
def write_python_file(filename: str, code: str) -> str:
    """
    Tulis kode Python ke sebuah file .py di folder output.

    Args:
        filename: Nama file (tanpa ekstensi, contoh: 'hello_world')
        code:     Kode Python yang ingin disimpan

    Returns:
        Path file yang sudah dibuat
    """
    if not filename.endswith(".py"):
        filename = filename + ".py"

    output_path = OUTPUT_DIR / filename
    output_path.write_text(code, encoding="utf-8")
    return f"File Python berhasil dibuat: {output_path.resolve()}"
