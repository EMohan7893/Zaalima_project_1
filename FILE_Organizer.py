import os
import shutil
import tkinter as tk
from tkinter import filedialog, messagebox
from tkinter import ttk
from collections import defaultdict
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from PIL import Image, ImageTk
FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".pptx", ".xlsx"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov"],
    "Music": [".mp3", ".wav", ".aac"],
    "Archives": [".zip", ".rar", ".tar", ".gz"],
    "Scripts": [".py", ".js", ".java", ".c", ".cpp", ".html", ".css"]
}

class FileOrganizerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("📂 File Organizer Automation ")
        self.root.geometry("800x600")
        self.root.configure(bg="#387f26")

        self.folder_path = tk.StringVar()
        self.organized_data = defaultdict(int)

        self.setup_ui()
    def setup_ui(self):
        title_label = tk.Label(self.root, text="📁 File Organizer Automation", font=("Arial", 22, "bold"), bg="#20232a", fg="#61dafb")
        title_label.pack(pady=15)

        # Folder selection
        frame = tk.Frame(self.root, bg="#a4c937")
        frame.pack(pady=10)

        path_entry = tk.Entry(frame, textvariable=self.folder_path, width=50, font=("Arial", 12))
        path_entry.grid(row=0, column=0, padx=10)

        browse_btn = tk.Button(frame, text="Browse Folder", command=self.browse_folder, bg="#61dafb", fg="black", font=("Arial", 10, "bold"))
        browse_btn.grid(row=0, column=1, padx=10)

        organize_btn = tk.Button(self.root, text="Organize Files", command=self.organize_files, bg="#21ba45", fg="white", font=("Arial", 14, "bold"), width=20)
        organize_btn.pack(pady=15)

        # Status box
        self.status_text = tk.Text(self.root, height=10, width=80, bg="#282c34", fg="#abb2bf", font=("Consolas", 10))
        self.status_text.pack(pady=10)
        self.status_text.insert(tk.END, "Status: Waiting to start...\n")

        # Graph area
        self.graph_frame = tk.Frame(self.root, bg="#20272a")
        self.graph_frame.pack(fill=tk.BOTH, expand=True)

    #  Folder Browser 
    def browse_folder(self):
        folder = filedialog.askdirectory()
        if folder:
            self.folder_path.set(folder)

    # File Organization 
    def organize_files(self):
        folder = self.folder_path.get()
        if not folder:
            messagebox.showwarning("No Folder", "Please select a folder to organize.")
            return

        self.status_text.delete("1.0", tk.END)
        self.status_text.insert(tk.END, f"Organizing files in: {folder}\n\n")

        file_count = 0
        for filename in os.listdir(folder):
            file_path = os.path.join(folder, filename)
            if os.path.isfile(file_path):
                ext = os.path.splitext(filename)[1].lower()
                moved = False
                for category, extensions in FILE_TYPES.items():
                    if ext in extensions:
                        category_folder = os.path.join(folder, category)
                        os.makedirs(category_folder, exist_ok=True)
                        shutil.move(file_path, os.path.join(category_folder, filename))
                        self.organized_data[category] += 1
                        self.status_text.insert(tk.END, f"Moved: {filename} → {category}\n", "info")
                        file_count += 1
                        moved = True
                        break

                if not moved:
                    other_folder = os.path.join(folder, "Others")
                    os.makedirs(other_folder, exist_ok=True)
                    shutil.move(file_path, os.path.join(other_folder, filename))
                    self.organized_data["Others"] += 1
                    self.status_text.insert(tk.END, f"Moved: {filename} → Others\n", "info")
                    file_count += 1

        self.status_text.insert(tk.END, f"\n✅ Total files organized: {file_count}\n")
        self.show_graph()

    # Graph Visualization 
    def show_graph(self):
        for widget in self.graph_frame.winfo_children():
            widget.destroy()

        if not self.organized_data:
            return

        categories = list(self.organized_data.keys())
        counts = list(self.organized_data.values())

        fig, ax = plt.subplots(figsize=(6, 4), facecolor="#20232a")
        ax.bar(categories, counts, color=["#61dafb", "#21ba45", "#f39c12", "#e74c3c", "#9b59b6", "#1abc9c", "#95a5a6"])
        ax.set_title("📊 File Organization Summary", color="white", fontsize=14)
        ax.set_xlabel("Category", color="white")
        ax.set_ylabel("Files Count", color="white")
        ax.tick_params(colors="white")

        fig.patch.set_facecolor("#20232a")

        canvas = FigureCanvasTkAgg(fig, master=self.graph_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

if __name__ == "__main__":
    root = tk.Tk()
    app = FileOrganizerApp(root)
    root.mainloop()
