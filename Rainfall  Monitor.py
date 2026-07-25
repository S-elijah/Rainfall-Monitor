import tkinter as tk
from tkinter import ttk, messagebox
import random

class RainfallMonitorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("NIGEL Rainfall Monitor")
        self.root.geometry("600x700")
        self.root.resizable(False, False)
        
        # making the data of the days constant
        self.DAYS = 30
        self.MAX_RAINFALL = 60
        self.WET_THRESHOLD = 30
        
        # Store entries and data
        self.entries = []
        self.daily_rainfall = []
        
        self.setup_ui()
    
    def setup_ui(self):
        # For the title of the page.
        title_label = tk.Label(
            self.root, 
            text="\n \t NIGEL Rainfall Monitor ",
            font=("Arial", 16, "bold"),
            pady=10
        )
        title_label.pack()
        
        # For the key instructions for the entering data.
        instructions = tk.Label(
            self.root,
            text="\t Enter rainfall data for 30 days (0-60 mm per day):",
            font=("Arial", 10),
            pady=5
        )
        instructions.pack()
        
        # for creating the main frame with scrollbar for entries
        main_frame = tk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # Canvas and scrollbar for scrolling
        canvas = tk.Canvas(main_frame)
        scrollbar = ttk.Scrollbar(main_frame, orient="vertical", command=canvas.yview)
        self.scrollable_frame = ttk.Frame(canvas)
        
        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Create entry fields for each day
        for day in range(1, self.DAYS + 1):
            frame = tk.Frame(self.scrollable_frame)
            frame.pack(fill=tk.X, pady=2)
            
            label = tk.Label(frame, text=f"Day {day}:", width=8, anchor="w")
            label.pack(side=tk.LEFT, padx=5)
            
            entry = tk.Entry(frame, width=10)
            entry.pack(side=tk.LEFT, padx=5)
            entry.insert(0, f"{random.uniform(0, self.MAX_RAINFALL):.1f}")  # Pre-fill with random values
            
            unit_label = tk.Label(frame, text="mm", width=4)
            unit_label.pack(side=tk.LEFT)
            
            self.entries.append(entry)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Button frame
        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=20)
        
        # the analyse button
        analyse_btn = tk.Button(
            button_frame,
            text="Analyze Data",
            command=self.analyse_data,
            bg="#4CAF50",
            fg="white",
            font=("Arial", 12, "bold"),
            padx=20,
            pady=10
        )
        analyse_btn.pack(side=tk.LEFT, padx=5)
        
        # Random fill button
        random_btn = tk.Button(
            button_frame,
            text="Fill Random",
            command=self.fill_random,
            bg="#2196F3",
            fg="white",
            font=("Arial", 12),
            padx=20,
            pady=10
        )
        random_btn.pack(side=tk.LEFT, padx=5)
        
        # Clear button
        clear_btn = tk.Button(
            button_frame,
            text="Clear All",
            command=self.clear_entries,
            bg="#f44336",
            fg="white",
            font=("Arial", 12),
            padx=20,
            pady=10
        )
        clear_btn.pack(side=tk.LEFT, padx=5)
        
        # Results frame
        self.results_frame = tk.LabelFrame(
            self.root,
            text="Analysis Results",
            font=("Arial", 12, "bold"),
            padx=10,
            pady=10
        )
        self.results_frame.pack(fill=tk.X, padx=20, pady=10)
        
        # Results labels
        self.total_label = tk.Label(
            self.results_frame,
            text="Total rainfall: -- mm",
            font=("Arial", 11),
            anchor="w"
        )
        self.total_label.pack(fill=tk.X, pady=2)
        
        self.average_label = tk.Label(
            self.results_frame,
            text="Average rainfall: -- mm",
            font=("Arial", 11),
            anchor="w"
        )
        self.average_label.pack(fill=tk.X, pady=2)
        
        self.wet_days_label = tk.Label(
            self.results_frame,
            text="Wet days (>30 mm): --",
            font=("Arial", 11),
            anchor="w"
        )
        self.wet_days_label.pack(fill=tk.X, pady=2)
        
        self.classification_label = tk.Label(
            self.results_frame,
            text="Month classification: --",
            font=("Arial", 12, "bold"),
            anchor="w",
            fg="blue"
        )
        self.classification_label.pack(fill=tk.X, pady=5)
    
    def validate_input(self, value, day_num):
        """Validate that input is a number between 0 and MAX_RAINFALL"""
        try:
            rainfall = float(value)
            if rainfall < 0 or rainfall > self.MAX_RAINFALL:
                messagebox.showerror(
                    "Invalid Input",
                    f"Day {day_num}: Rainfall must be between 0 and {self.MAX_RAINFALL} mm"
                )
                return None
            return rainfall
        except ValueError:
            messagebox.showerror(
                "Invalid Input",
                f"Day {day_num}: Please enter a valid number"
            )
            return None
    
    def analyse_data(self):
        """Process all entries and display analysis"""
        self.daily_rainfall = []
        total = 0.0
        wet_days = 0
        
        # Collects and validating the input by the human.
        for i, entry in enumerate(self.entries):
            value = entry.get().strip()
            rainfall = self.validate_input(value, i + 1)
            
            if rainfall is None:
                return  # Stop if validation fails
            
            self.daily_rainfall.append(rainfall)
            total += rainfall
            if rainfall > self.WET_THRESHOLD:
                wet_days += 1
        
        # Calculating the average
        average = total / self.DAYS
        
        # This is for updateing the reults 
        self.total_label.config(text=f"Total rainfall: {total:.2f} mm")
        self.average_label.config(text=f"Average rainfall: {average:.2f} mm")
        self.wet_days_label.config(text=f"Wet days (>30 mm): {wet_days}")
        
        # Classifies the month
        if total <= 300:
            classification = "Dry"
            color = "orange"
        elif total < 600:
            classification = "Normal"
            color = "green"
        else:
            classification = "Flood-risk"
            color = "red"
        
        self.classification_label.config(
            text=f"Month classification: {classification}",
            fg=color
        )
        
        # Show success message
        messagebox.showinfo(
            "Analysis Complete",
            f"Data analyzed successfully!\n\n"
            f"Total: {total:.2f} mm\n"
            f"Average: {average:.2f} mm\n"
            f"Wet days: {wet_days}\n"
            f"Classification: {classification}"
        )
    
    def fill_random(self):
        """Fill all entries with random values"""
        for entry in self.entries:
            entry.delete(0, tk.END)
            entry.insert(0, f"{random.uniform(0, self.MAX_RAINFALL):.1f}")
    
    def clear_entries(self):
        """Clear all entry fields"""
        for entry in self.entries:
            entry.delete(0, tk.END)

def main():
    root = tk.Tk()
    app = RainfallMonitorApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()