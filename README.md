# OIBSIP
Hey everyone!! i am gonna save my all task codes here
# Voice Assistant (Python)

This project is a Python-based Voice Assistant developed as **Task 1** for the **OIBSIP (Oasis Infobyte Summer Internship Program)**. It handles basic voice commands, performs web searches, and retrieves system information using Natural Language Processing concepts.

## 🚀 Features
* **Voice Recognition:** Listens to user commands via the microphone.
* **Text-to-Speech:** Responds to the user audibly using `pyttsx3`.
* **Time & Date:** Accurately reports the current system time and date.
* **Web Searching:** Opens web browsers and fetches summaries from Wikipedia.
* **Modular Code:** Built using Object-Oriented Programming (OOP) principles for easy scalability to advanced features (like IoT control or API integration).

## 🛠️ Technologies & Libraries Used
* **Python 3.x**
* `SpeechRecognition` - To capture and convert voice to text.
* `pyttsx3` - Offline text-to-speech conversion.
* `wikipedia` - To fetch Wikipedia summaries.
* `datetime`, `webbrowser`, `sys` - Standard Python libraries for system tasks.

## ⚙️ Installation & Usage
1. Clone this repository to your local machine.
2. Install the required dependencies:
   ```bash
   pip install SpeechRecognition pyttsx3 wikipedia pyaudio






   # Advanced BMI Calculator (Python GUI)

This project is an Advanced BMI (Body Mass Index) Calculator developed as **Task 2** for the **OIBSIP (Oasis Infobyte Summer Internship Program)**. It goes beyond a simple command-line interface by providing a fully functional graphical application that tracks user health data over time.

The BMI is calculated using the standard formula: 
$BMI = \frac{weight}{height^2}$

## 🚀 Features
* **Graphical User Interface (GUI):** Built with `tkinter` for an intuitive and responsive user experience.
* **Input Validation:** Prevents application crashes by ensuring users enter valid numbers, and includes edge-case handling (e.g., catching if a user enters height in cm instead of meters).
* **BMI Categorization:** Automatically classifies the calculated BMI into standard health categories (Underweight, Normal, Overweight, Obese) with visual color coding.
* **Data Storage:** Saves historical user data (Date, Name, Weight, Height, BMI, Category) securely into a local CSV file (`bmi_history.csv`).
* **Trend Analysis & Visualization:** Utilizes `matplotlib` to plot historical BMI data for individual users, allowing them to visualize their health trends over time.

## 🛠️ Technologies & Libraries Used
* **Python 3.x**
* `tkinter` - For building the desktop GUI (Standard Python Library).
* `csv` & `os` - For local data storage and retrieval.
* `matplotlib` - For generating statistical data graphs.

## ⚙️ Installation & Usage
1. Clone this repository to your local machine.
2. Install the required data visualization library:
   ```bash
   pip install matplotlib





   # Advanced Weather App (Python GUI)

This project is an Advanced Graphical Weather Application developed as **Task 4** for the **OIBSIP (Oasis Infobyte Summer Internship Program)**. It fetches real-time weather data via an API and presents it in a user-friendly interface.

## 🚀 Features
* **Graphical User Interface (GUI):** Built with `tkinter` for an intuitive layout.
* **Live API Integration:** Connects to the OpenWeatherMap API to fetch accurate, real-time JSON data.
* **Unit Conversion:** Allows users to dynamically toggle between Celsius (Metric) and Fahrenheit (Imperial) before searching.
* **Detailed Metrics:** Displays Current Temperature, Weather Description (e.g., scattered clouds), Humidity percentage, and Wind Speed.
* **Robust Error Handling:** Safely catches network connection errors, missing API keys, and invalid city entries (e.g., 404 City Not Found) without crashing the application.

## 🛠️ Technologies & Libraries Used
* **Python 3.x**
* `tkinter` - For building the desktop GUI (Standard Python Library).
* `requests` - For handling HTTP GET requests to the weather API.

## ⚙️ Installation & Usage
1. Clone this repository to your local machine.
2. Install the `requests` library:
   ```bash
   pip install requests
