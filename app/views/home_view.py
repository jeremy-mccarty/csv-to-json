import tkinter as tk
import csv
import json

from tkinter import ttk, filedialog


class HomeView(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent, padding=20)

        # Configure main grid
        self.rowconfigure(4, weight=1)
        self.rowconfigure(6, weight=1)
        self.columnconfigure(0, weight=1)
        self.columnconfigure(1, weight=1)

        # Shared padding vars
        short_padding = (0, 10)
        tall_padding = (0, 20)
        left_padding = (10, 0)

        # ---------------- Title ----------------
        ttk.Label(
            self,
            text="CSV → JSON Converter",
            font=("Segoe UI", 20),
            anchor="w",
            wraplength=600,  # Wrap if window narrows
        ).grid(row=0, column=0, columnspan=2, sticky="ew", pady=short_padding)

        # ---------------- CSV Path ----------------
        self.csv_path = tk.StringVar()
        ttk.Button(self, text="Select CSV File", command=self.select_csv).grid(
            row=1, column=0, sticky="w", pady=(tall_padding)
        )
        ttk.Label(self, textvariable=self.csv_path).grid(
            row=1, column=1, sticky="e", padx=(left_padding), pady=(tall_padding)
        )

        # ---------------- JSON Path ----------------
        self.json_path = tk.StringVar()
        ttk.Button(self, text="Select Output JSON File", command=self.select_json).grid(
            row=2, column=0, sticky="w", pady=(tall_padding)
        )
        ttk.Label(self, textvariable=self.json_path).grid(
            row=2, column=1, sticky="e", padx=(left_padding), pady=(tall_padding)
        )

        # ---------------- Convert Button ----------------
        ttk.Button(
            self, text="Convert CSV → JSON", command=self.convert_csv_to_json
        ).grid(row=3, column=0, columnspan=2, sticky="ew", pady=(tall_padding))

        # ---------------- Side-by-Side Scrollable Text Areas ----------------
        result_frame = ttk.Frame(self)
        result_frame.grid(
            row=4, column=0, columnspan=2, sticky="nsew", pady=(tall_padding)
        )
        result_frame.columnconfigure(0, weight=1)
        result_frame.columnconfigure(1, weight=1)
        result_frame.rowconfigure(0, weight=1)

        # CSV Frame
        csv_frame = ttk.Frame(result_frame)
        csv_frame.grid(row=0, column=0, sticky="nsew", padx=(0, 5))
        csv_frame.rowconfigure(1, weight=1)
        csv_frame.columnconfigure(0, weight=1)

        # CSV Frame Label and Text Area
        self.fields = tk.StringVar()
        self.fields.set("File Contents:")
        ttk.Label(csv_frame, textvariable=self.fields).grid(row=0, column=0, sticky="w")
        self.csv_text_area = tk.Text(csv_frame, wrap="word", state="disabled")
        self.csv_text_area.grid(row=1, column=0, sticky="nsew")

        # CSV Scrollbar
        csv_scrollbar = ttk.Scrollbar(
            csv_frame, orient="vertical", command=self.csv_text_area.yview
        )
        csv_scrollbar.grid(row=1, column=1, sticky="ns")
        self.csv_text_area.config(yscrollcommand=csv_scrollbar.set)

        # JSON Frame
        json_frame = ttk.Frame(result_frame)
        json_frame.grid(row=0, column=1, sticky="nsew", padx=(5, 0))
        json_frame.rowconfigure(1, weight=1)
        json_frame.columnconfigure(0, weight=1)

        # JSON Frame Label and Text Area
        ttk.Label(json_frame, text="Result Preview:").grid(row=0, column=0, sticky="w")
        self.json_text_area = tk.Text(json_frame, wrap="word", state="disabled")
        self.json_text_area.grid(row=1, column=0, sticky="nsew")

        # JSON Scrollbar
        json_scrollbar = ttk.Scrollbar(
            json_frame, orient="vertical", command=self.json_text_area.yview
        )
        json_scrollbar.grid(row=1, column=1, sticky="ns")
        self.json_text_area.config(yscrollcommand=json_scrollbar.set)

        # ---------------- Output log ----------------
        self.rowconfigure(6, weight=1)
        ttk.Label(self, text="Output Log:").grid(row=5, column=0, sticky="w")
        self.log_text_area = tk.Text(self, wrap="word", state="disabled")
        self.log_text_area.grid(row=6, column=0, columnspan=2, sticky="nsew")

    def select_csv(self):
        file_path = filedialog.askopenfilename(
            title="Select a CSV file", filetypes=[("CSV files", "*.csv")]
        )

        if not file_path:
            self.log("Invalid filepath")
            return
        try:
            with open(file_path, "r", newline="", encoding="utf-8") as csv_file:

                # Read in the fields of the CSV to show in the header
                fields = csv_file.readline()
                fields = fields[:-1]

                # Then reread the file and process it
                contents = csv_file.read()
                csv_file.seek(0)
                reader = csv.DictReader(csv_file)
                data = list(reader)
        except Exception as e:
            self.log(f"Error reading file: {e}")
            return

        # Show the original csv
        self.csv_path.set(file_path)
        self.fields.set(f"File Contents: {fields}")
        self.log(f"Opened {file_path}")

        self.csv_text_area.configure(state="normal")
        self.csv_text_area.delete("1.0", tk.END)
        self.csv_text_area.insert(tk.END, contents)
        self.csv_text_area.configure(state="disabled")

        # Preview the new .json
        self.json_text_area.configure(state="normal")
        preview_json = json.dumps(data, indent=4)
        self.json_text_area.delete("1.0", tk.END)
        self.json_text_area.insert(tk.END, preview_json)
        self.json_text_area.configure(state="disabled")

    def select_json(self):
        file_path = filedialog.asksaveasfilename(
            title="Save JSON as", filetypes=[("JSON files", "*.json")]
        )

        if not file_path:
            self.log("JSON file selection canceled")
            return

        self.json_path.set(file_path)
        self.log(f"Selected output JSON: {file_path}")

    def convert_csv_to_json(self):
        csv_path = self.csv_path.get()
        json_path = self.json_path.get()
        if not csv_path or not json_path:
            self.log("Conversion failed: CSV or JSON path missing")
            return
        try:
            with open(csv_path, newline="", encoding="utf-8") as csvfile:
                reader = csv.DictReader(csvfile)
                data = list(reader)
            with open(json_path, "w", encoding="utf-8") as jsonfile:
                json.dump(data, jsonfile, indent=4)
                self.log(f"Converted {csv_path} → {json_path} successfully")
        except Exception as e:
            self.log(f"Error converting CSV → JSON: {e}")

    def log(self, message):
        self.log_text_area.configure(state="normal")
        self.log_text_area.insert(tk.END, message + "\n")
        self.log_text_area.see(tk.END)
        self.log_text_area.configure(state="disabled")
