import csv
from pathlib import Path


MAX_FILE_BYTES = 10 * 1024 * 1024
MAX_ROWS = 5000


def read_csv_file(file_path, max_rows=MAX_ROWS):
    """Read a bounded CSV file and return its headers and rows."""
    path = Path(file_path)
    if not path.is_file():
        raise FileNotFoundError("CSV dosyası bulunamadı.")
    if path.stat().st_size > MAX_FILE_BYTES:
        raise ValueError("Dosya boyutu 10 MB sınırını aşıyor.")
    if not isinstance(max_rows, int) or not 1 <= max_rows <= MAX_ROWS:
        raise ValueError(f"Satır sınırı 1 ile {MAX_ROWS} arasında olmalıdır.")

    with path.open("r", encoding="utf-8-sig", newline="") as source:
        sample = source.read(4096)
        source.seek(0)
        try:
            dialect = csv.Sniffer().sniff(sample, delimiters=",;\\t|")
        except csv.Error:
            dialect = csv.excel
        reader = csv.reader(source, dialect)
        try:
            headers = next(reader)
        except StopIteration:
            return [], []
        if not headers:
            return [], []

        rows = []
        for row in reader:
            if len(rows) >= max_rows:
                break
            rows.append(row)
    return headers, rows


def run_app():
    import tkinter as tk
    from tkinter import filedialog, messagebox, ttk

    root = tk.Tk()
    root.title("CSV Okuyucu")
    root.geometry("760x520")

    toolbar = ttk.Frame(root, padding=12)
    toolbar.pack(fill="x")
    status = ttk.Label(toolbar, text="Bir CSV dosyası seçin.")
    status.pack(side="left", fill="x", expand=True)

    output = tk.Text(root, wrap="none", font=("Consolas", 10))
    output.pack(fill="both", expand=True, padx=12, pady=(0, 12))

    def choose_file():
        file_path = filedialog.askopenfilename(
            title="CSV dosyası seç",
            filetypes=[("CSV dosyaları", "*.csv"), ("Tüm dosyalar", "*.*")],
        )
        if not file_path:
            return
        try:
            headers, rows = read_csv_file(file_path)
        except (OSError, UnicodeError, csv.Error, ValueError) as exc:
            messagebox.showerror("CSV okunamadı", str(exc))
            return

        output.delete("1.0", tk.END)
        if not headers:
            output.insert(tk.END, "Dosyada okunabilir başlık veya satır bulunamadı.")
        else:
            output.insert(tk.END, " | ".join(headers) + "\n")
            output.insert(tk.END, "-" * min(120, max(20, len(" | ".join(headers)))) + "\n")
            for row in rows:
                output.insert(tk.END, " | ".join(row) + "\n")
        status.config(text=f"{Path(file_path).name} · {len(rows)} satır gösteriliyor (en fazla {MAX_ROWS}).")

    ttk.Button(toolbar, text="CSV Aç", command=choose_file).pack(side="right")
    root.mainloop()


if __name__ == "__main__":
    run_app()
