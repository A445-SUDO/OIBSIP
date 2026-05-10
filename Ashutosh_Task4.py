import tkinter as tk
from tkinter import messagebox
import requests

class WeatherApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Advanced Weather App")
        self.root.geometry("400x500")
        self.root.configure(padx=20, pady=20, bg="#f0f0f0")

        # --- IMPORTANT: Replace with your actual OpenWeatherMap API Key ---
        self.api_key = "YOUR_API_KEY_HERE" 
        self.base_url = "http://api.openweathermap.org/data/2.5/weather"

        # Variable to store selected unit (metric for Celsius, imperial for Fahrenheit)
        self.unit_var = tk.StringVar(value="metric")

        self.create_widgets()

    def create_widgets(self):
        """Builds the GUI components."""
        # Title
        title_label = tk.Label(self.root, text="Weather Explorer", font=("Helvetica", 18, "bold"), bg="#f0f0f0")
        title_label.pack(pady=(0, 20))

        # Search Bar
        search_frame = tk.Frame(self.root, bg="#f0f0f0")
        search_frame.pack(fill="x", pady=5)

        tk.Label(search_frame, text="Enter City:", font=("Helvetica", 10), bg="#f0f0f0").pack(side="left")
        
        self.city_entry = tk.Entry(search_frame, font=("Helvetica", 12), width=20)
        self.city_entry.pack(side="left", padx=10, expand=True, fill="x")

        search_btn = tk.Button(search_frame, text="Search", command=self.get_weather, bg="#4CAF50", fg="white", font=("Helvetica", 10, "bold"))
        search_btn.pack(side="right")

        # Unit Toggle
        unit_frame = tk.Frame(self.root, bg="#f0f0f0")
        unit_frame.pack(pady=10)
        tk.Radiobutton(unit_frame, text="Celsius", variable=self.unit_var, value="metric", bg="#f0f0f0").pack(side="left", padx=10)
        tk.Radiobutton(unit_frame, text="Fahrenheit", variable=self.unit_var, value="imperial", bg="#f0f0f0").pack(side="left", padx=10)

        # Result Display Area
        self.result_frame = tk.Frame(self.root, bg="white", relief="ridge", bd=2)
        self.result_frame.pack(fill="both", expand=True, pady=20)

        self.city_label = tk.Label(self.result_frame, text="", font=("Helvetica", 16, "bold"), bg="white")
        self.city_label.pack(pady=(10, 0))

        self.temp_label = tk.Label(self.result_frame, text="", font=("Helvetica", 24), bg="white", fg="#ff5722")
        self.temp_label.pack(pady=5)

        self.desc_label = tk.Label(self.result_frame, text="", font=("Helvetica", 12, "italic"), bg="white")
        self.desc_label.pack(pady=5)

        self.humidity_label = tk.Label(self.result_frame, text="", font=("Helvetica", 10), bg="white")
        self.humidity_label.pack(pady=2)

        self.wind_label = tk.Label(self.result_frame, text="", font=("Helvetica", 10), bg="white")
        self.wind_label.pack(pady=(2, 10))

    def get_weather(self):
        """Fetches weather data from the API."""
        city = self.city_entry.get().strip()
        
        # User Input Validation
        if not city:
            messagebox.showwarning("Input Error", "Please enter a city name.")
            return
            
        if self.api_key == "YOUR_API_KEY_HERE":
            messagebox.showerror("API Key Missing", "Please insert your OpenWeatherMap API key in the code.")
            return

        units = self.unit_var.get()
        params = {
            "q": city,
            "appid": self.api_key,
            "units": units
        }

        try:
            # API Integration
            response = requests.get(self.base_url, params=params)
            data = response.json()

            # Error Handling for API response
            if response.status_code == 200:
                self.display_weather(data, units)
            else:
                error_msg = data.get("message", "Unknown error occurred.")
                messagebox.showerror("Weather API Error", f"Could not retrieve data:\n{error_msg.capitalize()}")
                self.clear_display()

        except requests.exceptions.RequestException:
             # Error Handling for network issues
            messagebox.showerror("Network Error", "Failed to connect to the weather service. Check your internet connection.")
            self.clear_display()

    def display_weather(self, data, units):
        """Parses JSON data and updates the GUI."""
        city_name = data["name"]
        country = data["sys"]["country"]
        temp = data["main"]["temp"]
        desc = data["weather"][0]["description"].title()
        humidity = data["main"]["humidity"]
        wind_speed = data["wind"]["speed"]

        # Unit Conversion formatting
        temp_symbol = "°C" if units == "metric" else "°F"
        wind_symbol = "m/s" if units == "metric" else "mph"

        self.city_label.config(text=f"{city_name}, {country}")
        self.temp_label.config(text=f"{temp}{temp_symbol}")
        self.desc_label.config(text=desc)
        self.humidity_label.config(text=f"Humidity: {humidity}%")
        self.wind_label.config(text=f"Wind Speed: {wind_speed} {wind_symbol}")

    def clear_display(self):
        """Clears the display labels if an error occurs."""
        self.city_label.config(text="")
        self.temp_label.config(text="")
        self.desc_label.config(text="")
        self.humidity_label.config(text="")
        self.wind_label.config(text="")

if __name__ == "__main__":
    root = tk.Tk()
    app = WeatherApp(root)
    root.mainloop()
