import tkinter as tk
from tkinter import ttk, messagebox

# Function to perform conversion
def convert():
    try:
        temp = float(temp_entry.get())
        from_unit = from_combo.get()
        to_unit = to_combo.get()

        # Convert source temperature to Celsius
        if from_unit == "Celsius":
            celsius = temp
        elif from_unit == "Fahrenheit":
            celsius = (temp - 32) * 5 / 9
        elif from_unit == "Kelvin":
            celsius = temp - 273.15

        # Convert Celsius to target temperature
        if to_unit == "Celsius":
            result = celsius
            unit = "°C"
        elif to_unit == "Fahrenheit":
            result = (celsius * 9 / 5) + 32
            unit = "°F"
        elif to_unit == "Kelvin":
            result = celsius + 273.15
            unit = "K"

        result_label.config(text=f"Converted Temperature: {result:.2f} {unit}")

    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number!")

# Create window
root = tk.Tk()
root.title("Temperature Converter")
root.geometry("350x300")

# Heading
heading = tk.Label(root, text="Temperature Converter", font=("Arial", 16, "bold"))
heading.pack(pady=10)

# Temperature input
tk.Label(root, text="Enter Temperature:").pack()
temp_entry = tk.Entry(root)
temp_entry.pack(pady=5)

# From unit
tk.Label(root, text="From:").pack()
from_combo = ttk.Combobox(root,
                          values=["Celsius", "Fahrenheit", "Kelvin"],
                          state="readonly")
from_combo.pack(pady=5)
from_combo.current(0)

# To unit
tk.Label(root, text="To:").pack()
to_combo = ttk.Combobox(root,
                        values=["Celsius", "Fahrenheit", "Kelvin"],
                        state="readonly")
to_combo.pack(pady=5)
to_combo.current(1)

# Convert button
convert_button = tk.Button(root, text="Convert", command=convert)
convert_button.pack(pady=15)

# Result
result_label = tk.Label(root, text="", font=("Arial", 12))
result_label.pack()

# Run application
root.mainloop()