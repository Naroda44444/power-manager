import tkinter as tk
import os
from tkinter import messagebox

# Глобальна змінна для керування таймером
timer_running = None

def run_command(cmd_type):
    global timer_running
    
    # 1. Отримуємо час із поля введення
    try:
        seconds = int(entry_time.get())
    except ValueError:
        messagebox.showerror("Помилка", "Введіть число секунд!")
        return

    # 2. Логіка вибору команди
    if cmd_type == "shutdown":
        if messagebox.askyesno("Підтвердження", f"Вимкнути ПК через {seconds} сек?"):
            os.system(f"shutdown /s /t {seconds}")
            start_ui_countdown(seconds)
            
    elif cmd_type == "restart":
        os.system(f"shutdown /r /t {seconds}")
        start_ui_countdown(seconds)
        
    elif cmd_type == "cancel":
        os.system("shutdown /a")
        if timer_running:
            root.after_cancel(timer_running) # Зупиняємо графічний таймер
        label_countdown.config(text="Таймер зупинено", fg="white")
        messagebox.showinfo("Скасовано", "Всі команди скасовані")

def start_ui_countdown(time_left):
    """Оновлює текст на екрані кожну секунду"""
    global timer_running
    if time_left > 0:
        label_countdown.config(text=f"До дії залишилось: {time_left} сек", fg="#e74c3c")
        # Викликаємо цю ж функцію через 1000 мс (1 сек)
        timer_running = root.after(1000, start_ui_countdown, time_left - 1)
    else:
        label_countdown.config(text="Час вийшов!", fg="white")

def open_folder():
    """Відкриває папку проекту (де лежить цей скрипт)"""
    os.startfile(os.getcwd())

# --- Налаштування вікна ---
root = tk.Tk()
root.title("Ultra Power Manager Pro")
root.geometry("450x600")
root.config(bg="#1a1a1a")

# Заголовок
tk.Label(root, text="SYSTEM CONTROL", font=("Courier New", 20, "bold"), 
         bg="#1a1a1a", fg="#00ff00").pack(pady=20)

# Поле для введення часу
tk.Label(root, text="Введіть час у секундах:", bg="#1a1a1a", fg="white").pack()
entry_time = tk.Entry(root, font=("Arial", 14), justify="center", width=10)
entry_time.insert(0, "60") # Значення за замовчуванням
entry_time.pack(pady=10)

# Текст таймера
label_countdown = tk.Label(root, text="Таймер не запущено", font=("Arial", 12), 
                           bg="#1a1a1a", fg="gray")
label_countdown.pack(pady=10)

# Стиль кнопок
btn_style = {"width": 25, "height": 2, "font": ("Arial", 10, "bold")}

# Блок кнопок
tk.Button(root, text="Вимкнути ПК", bg="#c0392b", fg="white", 
          command=lambda: run_command("shutdown"), **btn_style).pack(pady=5)

tk.Button(root, text="Перезавантажити", bg="#d35400", fg="white", 
          command=lambda: run_command("restart"), **btn_style).pack(pady=5)

tk.Button(root, text="Відкрити папку проекту", bg="#2980b9", fg="white", 
          command=open_folder, **btn_style).pack(pady=5)

tk.Button(root, text="СКАСУВАТИ", bg="#27ae60", fg="white", 
          command=lambda: run_command("cancel"), **btn_style).pack(pady=20)

# Додамо цікаву системну інфу (бонус)
info_text = f"Користувач: {os.getlogin()}\nОС: {os.name}"
tk.Label(root, text=info_text, bg="#1a1a1a", fg="#555", font=("Arial", 8)).pack(side="bottom")

root.mainloop()