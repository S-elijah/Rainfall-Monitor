# NIGEL Rainfall Monitor

A desktop Python application built with Tkinter to monitor and analyze 30 days of rainfall data.

## 📊 Features
- **30-Day Input**: Enter daily rainfall in mm for each day
- **Data Analysis**: Calculates total rainfall, average, and wet days
- **Month Classification**: Classifies the month based on total rainfall:
    - `Drought` : Total < 100 mm
    - `Normal` : 100 mm <= Total <= 300 mm  
    - `Wet` : Total > 300 mm
- **Wet Day Definition**: A day with rainfall > 30 mm
- **Helper Tools**:
    - `Fill Random` - Generate random test data between 0-50mm
    - `Clear All` - Reset all 30 input fields

## 📸 Screenshot
![NIGEL Rainfall Monitor GUI](screenshot.png)

## 🛠️ Requirements
- Python 3.8+
- Tkinter - Included with Python standard library
- No external dependencies

## 🚀 Getting Started

1. **Clone the repo**
   ```bash
   git clone https://github.com/S-elijah/Rainfall-Monitor.git
   cd Rainfall-Monitor