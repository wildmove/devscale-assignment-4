"""
Assignment 4 — Simple Coding Agent
====================================
Fitur:
  - OpenAI Agent SDK (openai-agents)
  - Memory persistent dengan SQLAlchemy + SQLite
  - Tools: generate_pdf, list_pdf_files, write_python_file
  - Loop percakapan multi-turn dengan history yang diingat
"""

import uuid
from dataclasses import dataclass

from agents import Agent, RunContextWrapper, Runner, function_tool
from dotenv import load_dotenv

from app.llm_models import model
from app.memory import clear_history, get_history, save_message
from app.tools import generate_pdf, list_pdf_files, write_python_file

load_dotenv()


# ── Context ──────────────────────────────────────────────────────────────────

@dataclass
class AgentContext:
    session_id: str


# ── Memory tool (bisa dipanggil agent untuk recall history) ──────────────────

@function_tool
def recall_conversation(wrapper: RunContextWrapper[AgentContext]) -> str:
    """
    Ambil ringkasan riwayat percakapan sesi ini dari database.
    Berguna ketika user bertanya 'apa yang sudah kita bahas?'
    """
    history = get_history(wrapper.context.session_id)
    if not history:
        return "Belum ada riwayat percakapan."
    lines = [f"[{m['role'].upper()}]: {m['content']}" for m in history]
    return "\n".join(lines)


# ── Agent ─────────────────────────────────────────────────────────────────────

coding_agent = Agent(
    name="CodingAgent",
    instructions=(
        "Kamu adalah coding assistant yang ramah dan handal. "
        "Kamu bisa membantu user membuat file PDF berisi laporan, catatan, atau konten apapun, "
        "serta menulis kode Python ke file. "
        "Gunakan tool yang tersedia sesuai permintaan. "
        "Kalau user minta lihat daftar PDF yang sudah dibuat, gunakan list_pdf_files. "
        "Selalu jawab dalam bahasa yang sama dengan pertanyaan user."
    ),
    model=model,
    tools=[generate_pdf, list_pdf_files, write_python_file, recall_conversation],
)


# ── Helper: bangun input dengan history ──────────────────────────────────────

def build_input_with_history(session_id: str, user_message: str) -> str:
    """
    Gabungkan history singkat + pesan user terbaru jadi satu prompt string.
    Ini cara paling simpel untuk inject memory ke agent tanpa custom runner.
    """
    history = get_history(session_id, limit=10)
    if not history:
        return user_message

    history_text = "\n".join(
        f"{m['role'].capitalize()}: {m['content']}" for m in history
    )
    return (
        f"Berikut riwayat percakapan kita sebelumnya:\n"
        f"{history_text}\n\n"
        f"User: {user_message}"
    )


# ── Main loop ─────────────────────────────────────────────────────────────────

def main():
    session_id = str(uuid.uuid4())
    print("=" * 55)
    print("   Assignment 4 — Simple Coding Agent")
    print("=" * 55)
    print(f"Session ID : {session_id}")
    print("Ketik 'exit' untuk keluar, 'clear' untuk reset memory.\n")

    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nBye!")
            break

        if not user_input:
            continue

        if user_input.lower() == "exit":
            print("Sampai jumpa!")
            break

        if user_input.lower() == "clear":
            deleted = clear_history(session_id)
            print(f"[Memory dihapus: {deleted} pesan]\n")
            continue

        # Simpan pesan user ke memory
        save_message(session_id, "user", user_input)

        # Buat input yang menyertakan history
        full_input = build_input_with_history(session_id, user_input)

        # Jalankan agent
        context = AgentContext(session_id=session_id)
        result = Runner.run_sync(
            coding_agent,
            input=full_input,
            context=context,
            max_turns=10,
        )

        response = result.final_output

        # Simpan respons agent ke memory
        save_message(session_id, "assistant", response)

        print(f"\nAgent: {response}\n")


if __name__ == "__main__":
    main()
