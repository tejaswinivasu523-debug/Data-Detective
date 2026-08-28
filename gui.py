import os
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from tkinter.scrolledtext import ScrolledText

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

BG = "#FFF8F3"
CARD = "#FFFFFF"
PINK = "#F7C8D8"
LAVENDER = "#DDD2F7"
MINT = "#CDEFE3"
BLUE = "#CFE8FF"
PEACH = "#FFDCC8"
TEXT = "#493F55"
MUTED = "#776C80"


class DataDetectiveApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Data Detective - Advanced GUI")
        self.root.geometry("1250x800")
        self.root.minsize(1050, 680)
        self.root.configure(bg=BG)

        self.data = None
        self.original_data = None
        self.file_path = ""
        self.figure = None
        self.canvas = None
        self.save_chart_button = None

        self.setup_styles()
        self.build_ui()

        sample = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "data.csv"
        )
        if os.path.exists(sample):
            self.load_csv(sample)

    def setup_styles(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass

        style.configure(
            "TButton", font=("Segoe UI", 10, "bold"),
            padding=(12, 8), background=LAVENDER,
            foreground=TEXT, borderwidth=0
        )
        style.map("TButton", background=[("active", PINK)])

        style.configure(
            "Accent.TButton", font=("Segoe UI", 10, "bold"),
            padding=(14, 9), background=MINT,
            foreground=TEXT, borderwidth=0
        )
        style.map("Accent.TButton", background=[("active", BLUE)])

        style.configure(
            "TCombobox", padding=7,
            fieldbackground="white", background="white",
            foreground=TEXT
        )

    def build_ui(self):
        header = tk.Frame(self.root, bg=LAVENDER, height=90)
        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(
            header, text="🔎 DATA DETECTIVE",
            font=("Segoe UI", 25, "bold"),
            bg=LAVENDER, fg=TEXT
        ).pack(side="left", padx=25, pady=10)

        tk.Label(
            header, text="Advanced Data Analysis Studio",
            font=("Segoe UI", 11),
            bg=LAVENDER, fg=MUTED
        ).pack(side="left", pady=17)

        ttk.Button(
            header, text="📂 Load CSV",
            command=self.choose_file,
            style="Accent.TButton"
        ).pack(side="right", padx=20, pady=22)

        self.status = tk.StringVar(value="Ready - Load a CSV to begin")
        tk.Label(
            self.root, textvariable=self.status,
            font=("Segoe UI", 10, "bold"),
            bg=BG, fg=MUTED, anchor="w"
        ).pack(fill="x", padx=25, pady=(8, 4))

        main = tk.Frame(self.root, bg=BG)
        main.pack(fill="both", expand=True, padx=20, pady=10)

        controls = tk.Frame(
            main, bg=CARD, width=330,
            highlightthickness=1,
            highlightbackground="#E8DDE8"
        )
        controls.pack(side="left", fill="y", padx=(0, 12))
        controls.pack_propagate(False)

        tk.Label(
            controls, text="Choose an operation",
            font=("Segoe UI", 14, "bold"),
            bg=CARD, fg=TEXT
        ).pack(anchor="w", padx=18, pady=(18, 10))

        self.operation = tk.StringVar(value="Overview")
        operations = [
            "Overview", "Column Statistics",
            "Top / Lowest Records", "Filter Data",
            "Group By Analysis", "Data Cleaning",
            "Bar Chart", "Line Chart",
            "Histogram", "Scatter Plot"
        ]

        self.operation_box = ttk.Combobox(
            controls, textvariable=self.operation,
            values=operations, state="readonly", width=29
        )
        self.operation_box.pack(padx=18, fill="x")
        self.operation_box.bind(
            "<<ComboboxSelected>>", self.refresh_controls
        )

        self.options_frame = tk.Frame(controls, bg=CARD)
        self.options_frame.pack(fill="x", padx=18, pady=15)

        ttk.Button(
            controls, text="▶️ Run Operation",
            command=self.run_operation,
            style="Accent.TButton"
        ).pack(fill="x", padx=18, pady=(4, 8))

        ttk.Button(
            controls, text="↻ Refresh Dataset",
            command=self.refresh_dataset
        ).pack(fill="x", padx=18, pady=4)

        ttk.Button(
            controls, text="💾 Export Current Data",
            command=self.export_data
        ).pack(fill="x", padx=18, pady=4)

        ttk.Button(
            controls, text="🧹 Reset Changes",
            command=self.reset_data
        ).pack(fill="x", padx=18, pady=4)

        content = tk.Frame(main, bg=BG)
        content.pack(side="left", fill="both", expand=True)

        summary = tk.Frame(content, bg=BG)
        summary.pack(fill="x", pady=(0, 10))

        self.cards = {}
        for title, value, color in [
            ("Rows", "—", PINK),
            ("Columns", "—", LAVENDER),
            ("Numeric", "—", MINT),
            ("Missing Cells", "—", PEACH)
        ]:
            card = tk.Frame(summary, bg=color, height=75)
            card.pack(side="left", fill="x", expand=True, padx=4)
            card.pack_propagate(False)

            tk.Label(
                card, text=title, font=("Segoe UI", 9, "bold"),
                bg=color, fg=MUTED
            ).pack(anchor="w", padx=14, pady=(10, 0))

            value_label = tk.Label(
                card, text=value, font=("Segoe UI", 18, "bold"),
                bg=color, fg=TEXT
            )
            value_label.pack(anchor="w", padx=14)
            self.cards[title] = value_label

        self.output_card = tk.Frame(
            content, bg=CARD,
            highlightthickness=1,
            highlightbackground="#E8DDE8"
        )
        self.output_card.pack(fill="both", expand=True)

        self.output = ScrolledText(
            self.output_card, wrap="none",
            font=("Consolas", 10),
            bg="#FFFCFA", fg=TEXT,
            insertbackground=TEXT,
            relief="flat", padx=12, pady=12
        )
        self.output.pack(fill="both", expand=True, padx=8, pady=8)

        self.refresh_controls()

    # ---------------- Data ----------------

    def choose_file(self):
        path = filedialog.askopenfilename(
            title="Choose a CSV file",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")]
        )
        if path:
            self.load_csv(path)

    def load_csv(self, path):
        try:
            df = pd.read_csv(path)
            if df.empty:
                raise ValueError("The CSV file is empty.")

            self.data = df.copy()
            self.original_data = df.copy()
            self.file_path = path

            self.status.set(
                f"Loaded - {os.path.basename(path)} - "
                f"{len(df):,} rows x {len(df.columns)} columns"
            )
            self.update_cards()
            self.refresh_controls()
            self.show_overview()

        except Exception as error:
            messagebox.showerror("Could Not Load CSV", str(error))

    def refresh_dataset(self):
        if not self.file_path:
            messagebox.showinfo("Refresh", "Load a CSV first.")
            return
        self.load_csv(self.file_path)

    def reset_data(self):
        if self.original_data is None:
            return
        self.data = self.original_data.copy()
        self.update_cards()
        self.show_overview()
        self.status.set("Original dataset restored.")

    def numeric_columns(self):
        if self.data is None:
            return []
        return self.data.select_dtypes(include=np.number).columns.tolist()

    def all_columns(self):
        if self.data is None:
            return []
        return self.data.columns.tolist()

    def text_columns(self):
        if self.data is None:
            return []
        return self.data.select_dtypes(include="object").columns.tolist()

    # ---------------- Dynamic controls ----------------

    def clear_options(self):
        for widget in self.options_frame.winfo_children():
            widget.destroy()

    def add_label(self, text):
        tk.Label(
            self.options_frame, text=text,
            bg=CARD, fg=MUTED,
            font=("Segoe UI", 9, "bold")
        ).pack(anchor="w", pady=(4, 3))

    def make_combo(self, values, default=None):
        values = list(values)
        selected = default if default in values else (
            values[0] if values else ""
        )
        variable = tk.StringVar(value=selected)

        box = ttk.Combobox(
            self.options_frame, textvariable=variable,
            values=values, state="readonly", width=29
        )
        box.pack(fill="x", pady=(0, 7))
        return variable

    def refresh_controls(self, event=None):
        self.clear_options()
        if self.data is None:
            return

        operation = self.operation.get()
        cols = self.all_columns()
        nums = self.numeric_columns()

        if operation == "Column Statistics":
            self.add_label("Numeric column")
            self.stat_column = self.make_combo(nums)

        elif operation == "Top / Lowest Records":
            self.add_label("Numeric column")
            self.rank_column = self.make_combo(nums)
            self.add_label("Number of records")
            self.rank_count = tk.StringVar(value="5")
            tk.Entry(
                self.options_frame, textvariable=self.rank_count,
                font=("Segoe UI", 10), relief="solid", bd=1
            ).pack(fill="x", pady=(0, 7))

        elif operation == "Filter Data":
            self.add_label("Column")
            self.filter_column = self.make_combo(cols)
            self.add_label("Condition")
            self.filter_condition = self.make_combo(
                [">", ">=", "<", "<=", "==", "contains"]
            )
            self.add_label("Value")
            self.filter_value = tk.StringVar()
            tk.Entry(
                self.options_frame, textvariable=self.filter_value,
                font=("Segoe UI", 10), relief="solid", bd=1
            ).pack(fill="x", pady=(0, 7))

        elif operation == "Group By Analysis":
            self.add_label("Category column")
            self.group_column = self.make_combo(cols)
            self.add_label("Numeric column")
            self.group_value = self.make_combo(nums)

        elif operation == "Data Cleaning":
            self.add_label("Cleaning action")
            self.clean_action = self.make_combo([
                "Show missing values",
                "Remove text spaces",
                "Fill missing values with 0",
                "Drop rows with missing values"
            ])

        elif operation in (
            "Bar Chart", "Line Chart",
            "Histogram", "Scatter Plot"
        ):
            self.add_label("X-axis column")
            self.chart_x = self.make_combo(cols)

            self.add_label("Y-axis column")
            self.chart_y = self.make_combo(
                nums, nums[0] if nums else None
            )

            self.add_label("Chart display")
            self.chart_display = self.make_combo([
                "Show inside GUI",
                "Show and allow Save"
            ])

    # ---------------- Operations ----------------

    def run_operation(self):
        if self.data is None:
            messagebox.showinfo("No Data", "Please load a CSV first.")
            return

        try:
            op = self.operation.get()

            if op == "Overview":
                self.show_overview()
            elif op == "Column Statistics":
                self.show_statistics()
            elif op == "Top / Lowest Records":
                self.show_ranking()
            elif op == "Filter Data":
                self.filter_data()
            elif op == "Group By Analysis":
                self.group_analysis()
            elif op == "Data Cleaning":
                self.clean_data()
            else:
                self.make_chart(op)

        except Exception as error:
            messagebox.showerror("Operation Error", str(error))

    def update_cards(self):
        if self.data is None:
            return

        self.cards["Rows"].config(text=f"{len(self.data):,}")
        self.cards["Columns"].config(
            text=f"{len(self.data.columns):,}"
        )
        self.cards["Numeric"].config(
            text=f"{len(self.numeric_columns()):,}"
        )
        self.cards["Missing Cells"].config(
            text=f"{int(self.data.isnull().sum().sum()):,}"
        )

    def show_overview(self):
        self.remove_chart()

        text = (
            "DATASET OVERVIEW\n"
            + "=" * 75 + "\n\n"
            f"File: {os.path.basename(self.file_path)}\n"
            f"Rows: {len(self.data):,}\n"
            f"Columns: {len(self.data.columns):,}\n"
            f"Numeric columns: {len(self.numeric_columns()):,}\n"
            f"Missing cells: "
            f"{int(self.data.isnull().sum().sum()):,}\n\n"
            "COLUMN NAMES\n"
            + "-" * 75 + "\n"
            + ", ".join(map(str, self.data.columns))
            + "\n\nFIRST 10 ROWS\n"
            + "-" * 75 + "\n"
            + self.data.head(10).to_string(index=False)
        )
        self.set_output(text)

    def show_statistics(self):
        column = self.stat_column.get()
        series = self.data[column].dropna()

        text = (
            f"STATISTICS - {column}\n"
            + "=" * 60 + "\n\n"
            f"Count   : {series.count():,}\n"
            f"Mean    : {series.mean():.2f}\n"
            f"Median  : {series.median():.2f}\n"
            f"Minimum : {series.min():.2f}\n"
            f"Maximum : {series.max():.2f}\n"
            f"Std Dev : {series.std():.2f}\n"
        )
        self.set_output(text)

    def show_ranking(self):
        column = self.rank_column.get()

        try:
            count = max(1, int(self.rank_count.get()))
        except ValueError:
            raise ValueError("Number of records must be a whole number.")

        count = min(count, len(self.data))
        highest = self.data.nlargest(count, column)
        lowest = self.data.nsmallest(count, column)

        text = (
            f"TOP {count} RECORDS BY {column}\n"
            + "=" * 75 + "\n"
            + highest.to_string(index=False)
            + "\n\n"
            f"LOWEST {count} RECORDS BY {column}\n"
            + "=" * 75 + "\n"
            + lowest.to_string(index=False)
        )
        self.set_output(text)

    def filter_data(self):
        column = self.filter_column.get()
        condition = self.filter_condition.get()
        raw = self.filter_value.get().strip()

        if not raw:
            raise ValueError("Please enter a filter value.")

        series = self.data[column]

        if condition == "contains":
            result = self.data[
                series.astype(str).str.contains(
                    raw, case=False, na=False
                )
            ]
        else:
            numeric = pd.to_numeric(series, errors="coerce")

            try:
                value = float(raw)

                if condition == ">":
                    mask = numeric > value
                elif condition == ">=":
                    mask = numeric >= value
                elif condition == "<":
                    mask = numeric < value
                elif condition == "<=":
                    mask = numeric <= value
                else:
                    mask = numeric == value

                result = self.data[mask]

            except ValueError:
                if condition != "==":
                    raise ValueError(
                        "Enter a number or use 'contains' for text."
                    )

                result = self.data[
                    series.astype(str).str.lower() == raw.lower()
                ]

        self.set_output(
            "FILTER RESULT\n"
            + "=" * 75 + "\n"
            f"Condition: {column} {condition} {raw}\n"
            f"Matching records: {len(result):,}\n\n"
            + result.head(100).to_string(index=False)
        )

    def group_analysis(self):
        category = self.group_column.get()
        value = self.group_value.get()

        grouped = self.data.groupby(category)[value].agg(
            ["count", "mean", "min", "max"]
        ).round(2)

        self.set_output(
            "GROUP BY ANALYSIS\n"
            + "=" * 75 + "\n"
            f"Category: {category}\n"
            f"Numeric column: {value}\n\n"
            + grouped.to_string()
        )

    def clean_data(self):
        action = self.clean_action.get()

        if action == "Show missing values":
            missing = self.data.isnull().sum()
            missing = missing[missing > 0]

            text = (
                "No missing values found."
                if missing.empty
                else "MISSING VALUES\n"
                + "=" * 50 + "\n"
                + missing.to_string()
            )
            self.set_output(text)

        elif action == "Remove text spaces":
            changed = 0

            for column in self.text_columns():
                before = self.data[column].astype("string").copy()
                self.data[column] = before.str.strip()
                changed += int(
                    (before != self.data[column]).sum()
                )

            self.update_cards()
            self.set_output(
                "CLEANING COMPLETE\n\n"
                f"Removed extra spaces from {changed:,} cells."
            )

        elif action == "Fill missing values with 0":
            missing = int(
                self.data.isnull().sum().sum()
            )
            self.data = self.data.fillna(0)
            self.update_cards()
            self.set_output(
                "CLEANING COMPLETE\n\n"
                f"Filled {missing:,} missing cells with 0."
            )

        elif action == "Drop rows with missing values":
            before = len(self.data)
            self.data = self.data.dropna()
            removed = before - len(self.data)
            self.update_cards()
            self.set_output(
                "CLEANING COMPLETE\n\n"
                f"Removed {removed:,} incomplete rows.\n"
                f"Remaining rows: {len(self.data):,}"
            )

    # ---------------- Charts ----------------

    def make_chart(self, chart_type):
        """
        Charts are displayed INSIDE the GUI.
        Nothing is automatically saved to File Explorer.
        """

        x_col = self.chart_x.get()
        y_col = self.chart_y.get()

        if not x_col:
            raise ValueError("Please select an X-axis column.")

        if not y_col:
            raise ValueError("Please select a Y-axis column.")

        self.remove_chart()
        self.output.pack_forget()

        fig, ax = plt.subplots(figsize=(9, 5))
        fig.patch.set_facecolor("#FFFCFA")
        ax.set_facecolor("#FFFCFA")

        if chart_type == "Bar Chart":
            clean = self.data[[x_col, y_col]].dropna()

            if not pd.api.types.is_numeric_dtype(clean[y_col]):
                raise ValueError(
                    "Y-axis must be numeric for a bar chart."
                )

            grouped = (
                clean.groupby(x_col)[y_col]
                .mean()
                .sort_values(ascending=False)
                .head(20)
            )

            ax.bar(
                grouped.index.astype(str),
                grouped.values
            )
            ax.set_title(
                f"{y_col} by {x_col}",
                fontsize=14,
                fontweight="bold"
            )
            ax.set_xlabel(x_col)
            ax.set_ylabel(f"Average {y_col}")
            ax.tick_params(axis="x", rotation=35)

        elif chart_type == "Line Chart":
            clean = self.data[[x_col, y_col]].dropna()

            if not pd.api.types.is_numeric_dtype(clean[y_col]):
                raise ValueError(
                    "Y-axis must be numeric for a line chart."
                )

            clean = clean.head(100)

            ax.plot(
                clean[x_col].astype(str),
                clean[y_col],
                marker="o"
            )
            ax.set_title(
                f"{y_col} vs {x_col}",
                fontsize=14,
                fontweight="bold"
            )
            ax.set_xlabel(x_col)
            ax.set_ylabel(y_col)
            ax.tick_params(axis="x", rotation=35)

        elif chart_type == "Histogram":
            if not pd.api.types.is_numeric_dtype(
                self.data[y_col]
            ):
                raise ValueError(
                    "Y-axis must be numeric for a histogram."
                )

            ax.hist(
                self.data[y_col].dropna(),
                bins=12
            )
            ax.set_title(
                f"Distribution of {y_col}",
                fontsize=14,
                fontweight="bold"
            )
            ax.set_xlabel(y_col)
            ax.set_ylabel("Frequency")

        elif chart_type == "Scatter Plot":
            if not pd.api.types.is_numeric_dtype(
                self.data[x_col]
            ):
                raise ValueError(
                    "X-axis must be numeric for a scatter plot."
                )

            if not pd.api.types.is_numeric_dtype(
                self.data[y_col]
            ):
                raise ValueError(
                    "Y-axis must be numeric for a scatter plot."
                )

            clean = self.data[[x_col, y_col]].dropna()

            ax.scatter(
                clean[x_col],
                clean[y_col],
                alpha=0.7
            )
            ax.set_title(
                f"{y_col} vs {x_col}",
                fontsize=14,
                fontweight="bold"
            )
            ax.set_xlabel(x_col)
            ax.set_ylabel(y_col)

        ax.grid(alpha=0.15)
        fig.tight_layout()

        self.figure = fig

        self.canvas = FigureCanvasTkAgg(
            fig,
            master=self.output_card
        )
        self.canvas.draw()

        self.canvas.get_tk_widget().pack(
            fill="both",
            expand=True,
            padx=8,
            pady=8
        )

        self.status.set(
            f"{chart_type} displayed inside the GUI"
        )

        if self.chart_display.get() == "Show and allow Save":
            self.save_chart_button = ttk.Button(
                self.output_card,
                text="💾 Save This Chart",
                command=self.save_current_chart,
                style="Accent.TButton"
            )
            self.save_chart_button.pack(
                side="bottom",
                pady=6
            )

    def remove_chart(self):
        if self.canvas is not None:
            self.canvas.get_tk_widget().destroy()
            self.canvas = None

        if self.figure is not None:
            plt.close(self.figure)
            self.figure = None

        if self.save_chart_button is not None:
            self.save_chart_button.destroy()
            self.save_chart_button = None

    def set_output(self, text):
        self.remove_chart()

        self.output.pack(
            fill="both",
            expand=True,
            padx=8,
            pady=8
        )
        self.output.delete("1.0", "end")
        self.output.insert("1.0", text)

    # ---------------- Export ----------------

    def export_data(self):
        if self.data is None:
            messagebox.showinfo(
                "Export", "Please load a CSV first."
            )
            return

        path = filedialog.asksaveasfilename(
            title="Export current dataset",
            defaultextension=".csv",
            initialfile="cleaned_data.csv",
            filetypes=[("CSV files", "*.csv")]
        )

        if path:
            try:
                self.data.to_csv(path, index=False)
                self.status.set(
                    f"Exported - {os.path.basename(path)}"
                )
                messagebox.showinfo(
                    "Export Complete",
                    "Dataset exported successfully."
                )
            except Exception as error:
                messagebox.showerror(
                    "Export Error", str(error)
                )


def main():
    root = tk.Tk()
    DataDetectiveApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()