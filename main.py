import customtkinter as ctk
from tkinter import messagebox

def parse_float(text):
    t = text.strip().replace(",", ".")
    if t == "":
        raise ValueError("empty")
    return float(t)

def calculate_bmi():
    try:
        h = parse_float(height_entry.get())
        w = parse_float(weight_entry.get())
        if h > 3:
            h = h / 100.0
        if h <= 0 or w <= 0:
            raise ValueError("nonpositive")
        bmi = w / (h ** 2)
        bmi_val = round(bmi, 2)
        if bmi < 18.5:
            cat = "Underweight"
            color = "#3498db"
        elif bmi < 25:
            cat = "Normal"
            color = "#2ecc71"
        elif bmi < 30:
            cat = "Overweight"
            color = "#f1c40f"
        else:
            cat = "Obese"
            color = "#e74c3c"
        result_frame.configure(fg_color=color)
        result_label.configure(text=f"{bmi_val:.2f}  •  {cat}")
        tip_label.configure(text=health_tip(cat))
    except ValueError as e:
        if str(e) == "empty":
            messagebox.showerror("Input error", "Please enter height and weight.")
        elif str(e) == "nonpositive":
            messagebox.showerror("Input error", "Height and weight must be greater than zero.")
        else:
            messagebox.showerror("Input error", "Please enter valid numeric values (e.g. 1.70 or 170 for height).")

def health_tip(category):
    if category == "Underweight":
        return "Tip: Increase calorie intake and include protein-rich foods."
    if category == "Normal":
        return "Tip: Maintain a balanced diet and regular exercise."
    if category == "Overweight":
        return "Tip: Reduce calorie intake and increase physical activity."
    return "Tip: Consult a doctor or nutritionist for personalized advice."

ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("BMI Calculator")
app.geometry("520x520")
app.resizable(False, False)

title_label = ctk.CTkLabel(
    app,
    text="BMI Calculator",
    font=("Segoe UI", 32, "bold")
)
title_label.pack(pady=(16, 6))

card = ctk.CTkFrame(
    app,
    width=480,
    corner_radius=18
)
card.pack(pady=6)
card.pack_propagate(False)

row = ctk.CTkFrame(card, fg_color="transparent")
row.pack(padx=24, pady=16, fill="x")

height_lbl = ctk.CTkLabel(row, text="Height", font=("Segoe UI", 15))
height_lbl.pack(anchor="w", pady=(4, 3))
height_entry = ctk.CTkEntry(
    row,
    placeholder_text="e.g. 1.70 (m) or 170 (cm)",
    width=380,
    height=42,
    font=("Segoe UI", 14)
)
height_entry.pack()

weight_lbl = ctk.CTkLabel(row, text="Weight (kg)", font=("Segoe UI", 15))
weight_lbl.pack(anchor="w", pady=(14, 3))
weight_entry = ctk.CTkEntry(
    row,
    placeholder_text="e.g. 64.5",
    width=380,
    height=42,
    font=("Segoe UI", 14)
)
weight_entry.pack()

calc_btn = ctk.CTkButton(
    app,
    text="Calculate BMI",
    width=300,
    height=46,
    font=("Segoe UI", 16, "bold"),
    corner_radius=12,
    command=calculate_bmi
)
calc_btn.pack(pady=(14, 10))

result_frame = ctk.CTkFrame(
    app,
    width=480,
    height=90,
    corner_radius=14
)
result_frame.pack(pady=(4, 6))
result_frame.pack_propagate(False)

result_label = ctk.CTkLabel(
    result_frame,
    text="",
    font=("Segoe UI", 26, "bold")
)
result_label.pack(expand=True)

tip_label = ctk.CTkLabel(
    app,
    text="",
    font=("Segoe UI", 13),
    wraplength=440,
    justify="center"
)
tip_label.pack(pady=(4, 8))

footer = ctk.CTkLabel(
    app,
    text="Height in meters or centimeters • Decimal point or comma supported",
    font=("Segoe UI", 10)
)
footer.pack(side="bottom", pady=6)

app.mainloop()


app.mainloop()
