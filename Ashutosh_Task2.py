import tkinter as tk
from tkinter import messagebox, ttk
import csv
import datetime
import os
import matplotlib.pyplot as plt

# File to store historical data
DATA_FILE = "bmi_history.csv"

class BMICalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Advanced BMI Calculator")
        self.root.geometry("400x500")
        self.root.configure(padx=20, pady=20)

        # Initialize CSV file if it doesn't exist
        self.init_db()

        self.create_widgets()

    def init_db(self):
        """Creates the CSV file with headers if it doesn't exist."""
        if not os.path.exists(DATA_FILE):
            with open(DATA_FILE, mode='w', newline='') as file:
                writer = csv.writer(file)
                writer.writerow(["Date", "Name", "Weight (kg)", "Height (m)", "BMI", "Category"])

    def create_widgets(self):
        """Builds the GUI components."""
        # Title
        title_label = tk.Label(self.root, text="BMI Calculator", font=("Helvetica", 18, "bold"))
        title_label.pack(pady=(0, 20))

        # Inputs
        self.name_var = tk.StringVar()
        self.weight_var = tk.StringVar()
        self.height_var = tk.StringVar()

        self.create_input_row("User Name:", self.name_var)
        self.create_input_row("Weight (kg):", self.weight_var)
        self.create_input_row("Height (m):", self.height_var)

        # Calculate Button
        calc_btn = tk.Button(self.root, text="Calculate BMI", command=self.calculate_bmi, bg="#4CAF50", fg="white", font=("Helvetica", 12, "bold"))
        calc_btn.pack(fill="x", pady=15)

        # Result Display
        self.result_label = tk.Label(self.root, text="", font=("Helvetica", 12), justify="center")
        self.result_label.pack(pady=10)

        # Separator
        ttk.Separator(self.root, orient='horizontal').pack(fill='x', pady=15)

        # History and Trends Buttons
        history_btn = tk.Button(self.root, text="View History", command=self.view_history, width=15)
        history_btn.pack(pady=5)

        trend_btn = tk.Button(self.root, text="View BMI Trend", command=self.view_trend, width=15)
        trend_btn.pack(pady=5)

    def create_input_row(self, label_text, variable):
        """Helper method to create labeled input fields."""
        frame = tk.Frame(self.root)
        frame.pack(fill="x", pady=5)
        label = tk.Label(frame, text=label_text, width=12, anchor="w")
        label.pack(side="left")
        entry = tk.Entry(frame, textvariable=variable)
        entry.pack(side="right", expand=True, fill="x")

    def validate_inputs(self):
        """Validates user inputs to prevent errors."""
        name = self.name_var.get().strip()
        if not name:
            messagebox.showerror("Input Error", "Please enter a name.")
            return None, None, None

        try:
            weight = float(self.weight_var.get())
            height = float(self.height_var.get())
            if weight <= 0 or height <= 0:
                raise ValueError
            
            # Simple sanity check for height (if user enters cm instead of m)
            if height > 3:
                messagebox.showwarning("Height Warning", "Height should be in meters. Assuming you meant cm, converting to meters.")
                height = height / 100
                self.height_var.set(str(height))

            return name, weight, height
        except ValueError:
            messagebox.showerror("Input Error", "Weight and Height must be positive numbers.")
            return None, None, None

    def get_bmi_category(self, bmi):
        """Classifies the BMI into health categories."""
        if bmi < 18.5:
            return "Underweight", "blue"
        elif 18.5 <= bmi < 24.9:
            return "Normal weight", "green"
        elif 25 <= bmi < 29.9:
            return "Overweight", "orange"
        else:
            return "Obese", "red"

    def calculate_bmi(self):
        """Calculates BMI, displays it, and saves to history."""
        name, weight, height = self.validate_inputs()
        if name is None:
            return

        # Calculate BMI
        bmi = round(weight / (height ** 2), 2)
        category, color = self.get_bmi_category(bmi)

        # Update GUI
        result_text = f"BMI: {bmi}\nCategory: {category}"
        self.result_label.config(text=result_text, fg=color)

        # Save Data
        date_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(DATA_FILE, mode='a', newline='') as file:
            writer = csv.writer(file)
            writer.writerow([date_str, name, weight, height, bmi, category])
            
        messagebox.showinfo("Success", f"Data saved successfully for {name}.")

    def view_history(self):
        """Displays historical data in a new window."""
        history_win = tk.Toplevel(self.root)
        history_win.title("BMI History")
        history_win.geometry("600x300")

        tree = ttk.Treeview(history_win, columns=("Date", "Name", "Weight", "Height", "BMI", "Category"), show="headings")
        tree.heading("Date", text="Date")
        tree.heading("Name", text="Name")
        tree.heading("Weight", text="Weight (kg)")
        tree.heading("Height", text="Height (m)")
        tree.heading("BMI", text="BMI")
        tree.heading("Category", text="Category")
        
        # Adjust column widths
        for col in tree["columns"]:
            tree.column(col, width=90, anchor="center")

        tree.pack(expand=True, fill="both")

        # Load data
        try:
            with open(DATA_FILE, mode='r') as file:
                reader = csv.reader(file)
                next(reader) # Skip header
                for row in reader:
                    tree.insert("", tk.END, values=row)
        except FileNotFoundError:
            messagebox.showinfo("Info", "No historical data found.")

    def view_trend(self):
        """Generates a BMI trend graph for the current user."""
        name = self.name_var.get().strip()
        if not name:
            messagebox.showwarning("Warning", "Please enter a Name to view their specific trend.")
            return

        dates = []
        bmis = []

        try:
            with open(DATA_FILE, mode='r') as file:
                reader = csv.reader(file)
                next(reader) # Skip header
                for row in reader:
                    if row[1].lower() == name.lower():
                        # Extract just the date part (YYYY-MM-DD) for cleaner X-axis
                        dates.append(row[0].split(" ")[0]) 
                        bmis.append(float(row[4]))
        except FileNotFoundError:
            pass

        if len(bmis) < 2:
            messagebox.showinfo("Info", f"Not enough data points to plot a trend for '{name}'. Need at least 2 records.")
            return

        # Plotting
        plt.figure(figsize=(8, 5))
        plt.plot(dates, bmis, marker='o', linestyle='-', color='b')
        plt.title(f"BMI Trend for {name}")
        plt.xlabel("Date")
        plt.ylabel("BMI")
        plt.axhline(y=18.5, color='r', linestyle='--', alpha=0.5, label='Underweight Boundary')
        plt.axhline(y=25, color='orange', linestyle='--', alpha=0.5, label='Overweight Boundary')
        plt.legend()
        plt.grid(True)
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()

if __name__ == "__main__":
    root = tk.Tk()
    app = BMICalculatorApp(root)
    root.mainloop()
