
import os
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

APP_TITLE = "CAD 一括DXF変換ツール"
EXTENSIONS = (".dwg", ".jww", ".jwc", ".sfc", ".p21", ".p2z")

class CADConverter:
    def __init__(self, root):
        self.root = root
        self.root.title(APP_TITLE)
        self.root.geometry("650x450")
        self.folder = ""

        tk.Label(
            root, text=APP_TITLE,
            font=("Meiryo", 18, "bold")
        ).pack(pady=18)

        tk.Button(
            root, text="変換元フォルダを選択",
            command=self.select_folder,
            width=30, height=2
        ).pack(pady=8)

        self.path_label = tk.Label(
            root, text="フォルダ未選択",
            wraplength=600
        )
        self.path_label.pack(pady=5)

        tk.Label(
            root, text="変換対象ファイル"
        ).pack(pady=8)

        self.listbox = tk.Listbox(root, width=85, height=10)
        self.listbox.pack(padx=15)

        self.status = tk.Label(
            root, text="フォルダを選択してください",
            fg="blue"
        )
        self.status.pack(pady=12)

        tk.Button(
            root, text="DXF一括変換",
            command=self.convert,
            width=30, height=2,
            bg="#2563eb", fg="white"
        ).pack(pady=8)

    def select_folder(self):
        folder = filedialog.askdirectory()
        if not folder:
            return

        self.folder = folder
        self.path_label.config(text=folder)
        self.listbox.delete(0, tk.END)

        self.files = []
        for name in os.listdir(folder):
            path = os.path.join(folder, name)
            if os.path.isfile(path) and name.lower().endswith(EXTENSIONS):
                self.files.append(path)
                self.listbox.insert(tk.END, name)

        self.status.config(
            text=f"{len(self.files)} 件のCADファイルを検出しました"
        )

    def convert(self):
        if not self.folder:
            messagebox.showwarning("確認", "フォルダを選択してください")
            return

        if not self.files:
            messagebox.showinfo("確認", "変換対象ファイルがありません")
            return

        messagebox.showinfo(
            "変換エンジン未設定",
            "CAD変換エンジンを次の段階で組み込みます。\n"
            "現在はまだDXF変換を実行しません。"
        )

if __name__ == "__main__":
    root = tk.Tk()
    app = CADConverter(root)
    root.mainloop()
