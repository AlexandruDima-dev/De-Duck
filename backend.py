import tkinter as tk
from tkinter import filedialog
import threading
import sys
import time
import traceback
from openai import OpenAI

def run_file_and_ai_explain():
    """
    Single function to:
    1. Select a Python file
    2. Run it and capture errors
    3. Send errors to AI for explanation
    4. Show a loading spinner while AI responds
    """
    LIGHT_GREEN = "\033[92m"
    YELLOW = "\033[93m"
    ORANGE = "\033[38;5;208m"
    RESET = "\033[0m"
    spinner = ["|", "/", "-", "\\"]

    # ---------------- File selection ----------------
    root = tk.Tk()
    root.withdraw()
    file_path = filedialog.askopenfilename(
        title="Select a Python file to run",
        filetypes=[("Python files", "*.py")]
    )
    if not file_path:
        print("No file selected")
        return

    error_msg = None
    print(f"{YELLOW}Running file...{RESET}")

    # ---------------- Run Python script ----------------
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            code = f.read()
        exec_globals = {}
        exec(code, exec_globals)
    except Exception:
        error_msg = traceback.format_exc()

    if error_msg:
        print(f"{YELLOW}Error found:{RESET}\n{error_msg}")
    else:
        print(f"{LIGHT_GREEN}No errors found! ✅{RESET}")

    # ---------------- AI explanation ----------------
    def ai_task():
        if not error_msg:
            print(f"{LIGHT_GREEN}No error to explain. ✅{RESET}")
            return

        api_key = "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"  # <-- Replace with your key
        prompt = f"Hello, please explain in simple terms what this Python error means:\n{error_msg}"

        client = OpenAI(base_url="https://openrouter.ai/api/v1", api_key=api_key)
        completion = client.chat.completions.create(
            model="nvidia/nemotron-nano-9b-v2:free",
            messages=[{"role": "user", "content": prompt}]
        )
        ai_response = completion.choices[0].message.content
        print(f"\n{YELLOW}AI Explanation:{RESET}\n{ai_response}")

    # ---------------- Spinner while AI responds ----------------
    stop_event = threading.Event()
    def spinner_task():
        i = 0
        print(f"{YELLOW}AI is processing...{RESET}", end="", flush=True)
        while not stop_event.is_set():
            sys.stdout.write(f"\r{YELLOW}AI is processing:{RESET} {ORANGE}{spinner[i % len(spinner)]}{RESET}")
            sys.stdout.flush()
            i += 1
            time.sleep(0.1)
        print(f"\r{YELLOW}AI done!{RESET}   ")

    spinner_thread = threading.Thread(target=spinner_task)
    spinner_thread.start()

    ai_thread = threading.Thread(target=ai_task)
    ai_thread.start()

    ai_thread.join()
    stop_event.set()
    spinner_thread.join()







