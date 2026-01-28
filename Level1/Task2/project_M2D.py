import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt
import numpy as np

# Список добавленных функций: каждый элемент — кортеж (expr, color)
functions = []
MAX_FUNCTIONS = 5

# Возможные цвета
COLORS = ['blue', 'red', 'green', 'orange', 'purple', 'brown', 'pink', 'gray', 'olive', 'cyan']


def add_function():
    # TODO: Получить выражение из entry_func
    expr = entry_func.get().strip()

    # TODO: Проверить, что выражение не пустое
    # TODO: Проверить, что не превышен лимит MAX_FUNCTIONS
    # TODO: Получить выбранный цвет из color_var
    # TODO: Добавить кортеж (expr, color) в список functions
    # TODO: Обновить listbox и очистить поле ввода

    pass  # ← УДАЛИТЬ ЭТУ СТРОКУ И НАПИСАТЬ КОД


def remove_selected():
    # TODO: Получить индекс выделенного элемента в listbox
    # TODO: Если ничего не выделено — показать сообщение
    # TODO: Иначе — удалить элемент из списка functions по индексу
    # TODO: Обновить listbox

    pass  # ← УДАЛИТЬ ЭТУ СТРОКУ И НАПИСАТЬ КОД


def update_listbox():
    # TODO: Очистить содержимое listbox
    # TODO: Пройти по всем кортежам (expr, color) в functions
    # TODO: Для каждого добавить строку вида "выражение (цвет: цвет)" в listbox

    pass  # ← УДАЛИТЬ ЭТУ СТРОКУ И НАПИСАТЬ КОД


def plot_all():
    # TODO: Проверить, что в списке functions есть хотя бы одна функция
    # TODO: Получить и проверить диапазон X (x_min, x_max)
    # TODO: Получить и проверить диапазон Y (y_min, y_max), если задан
    # TODO: Получить заголовок, названия осей (с запасными значениями)

    # Генерация x
    x = np.linspace(x_min, x_max, 2000)

    safe_dict_base = {
        'sin': np.sin, 'cos': np.cos, 'tan': np.tan,
        'arcsin': np.arcsin, 'arccos': np.arccos, 'arctan': np.arctan,
        'sinh': np.sinh, 'cosh': np.cosh, 'tanh': np.tanh,
        'exp': np.exp, 'log': np.log, 'log10': np.log10,
        'sqrt': np.sqrt, 'abs': np.abs, 'pi': np.pi, 'e': np.e
    }

    plt.figure(figsize=(9, 6))
    any_plotted = False

    # TODO: Пройти по всем функциям в списке functions
    #       Для каждой:
    #         - создать safe_dict с 'x' = x
    #         - вычислить y через eval(expr, {"__builtins__": {}}, safe_dict)
    #         - обработать случай, когда y — скаляр
    #         - заменить inf/nan на np.nan
    #         - построить график: plt.plot(x, y, color=color, label=expr, ...)
    #         - установить any_plotted = True
    #       При ошибке — показать messagebox и продолжить

    # TODO: Если ни один график не построен — закрыть фигуру и выйти

    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.grid(True, alpha=0.3)
    plt.axhline(0, color='black', linewidth=0.5)
    plt.axvline(0, color='black', linewidth=0.5)

    # TODO: Если заданы y_min и y_max — установить plt.ylim(y_min, y_max)

    plt.legend()
    plt.tight_layout()
    plt.show()


def clear_all():
    # TODO: Очистить список functions
    # TODO: Обновить listbox

    pass  # ← УДАЛИТЬ ЭТУ СТРОКУ И НАПИСАТЬ КОД


# === GUI без ttk ===
root = tk.Tk()
root.title("Построение до 5 функций на одном графике")
root.geometry("700x720")

# Верх: ввод функции и цвет
top_frame = tk.Frame(root)
top_frame.pack(pady=10)

tk.Label(top_frame, text="Функция f(x):").grid(row=0, column=0, padx=5)
entry_func = tk.Entry(top_frame, width=30)
entry_func.grid(row=0, column=1, padx=5)
entry_func.insert(0, "x**2")

tk.Label(top_frame, text="Цвет:").grid(row=0, column=2, padx=5)

color_var = tk.StringVar(root)
color_var.set(COLORS[0])  # значение по умолчанию

color_menu = tk.OptionMenu(top_frame, color_var, *COLORS)
color_menu.config(width=8)
color_menu.grid(row=0, column=3, padx=5)

tk.Button(top_frame, text="Добавить", command=add_function, bg="#4CAF50", fg="white").grid(row=0, column=4, padx=5)
tk.Button(top_frame, text="Удалить", command=remove_selected, bg="#f44336", fg="white").grid(row=0, column=5, padx=5)

# Список функций
listbox = tk.Listbox(root, height=6, width=80)
listbox.pack(pady=10)

# Параметры графика
params_frame = tk.Frame(root)
params_frame.pack(pady=10)

# Диапазон X
tk.Label(params_frame, text="X от:").grid(row=0, column=0, padx=5, sticky='e')
entry_xmin = tk.Entry(params_frame, width=10)
entry_xmin.grid(row=0, column=1, padx=5)
entry_xmin.insert(0, "-10")

tk.Label(params_frame, text="до:").grid(row=0, column=2, padx=5, sticky='e')
entry_xmax = tk.Entry(params_frame, width=10)
entry_xmax.grid(row=0, column=3, padx=5)
entry_xmax.insert(0, "10")

# Диапазон Y
tk.Label(params_frame, text="Y от:").grid(row=1, column=0, padx=5, pady=5, sticky='e')
entry_ymin = tk.Entry(params_frame, width=10)
entry_ymin.grid(row=1, column=1, padx=5, pady=5)

tk.Label(params_frame, text="до:").grid(row=1, column=2, padx=5, pady=5, sticky='e')
entry_ymax = tk.Entry(params_frame, width=10)
entry_ymax.grid(row=1, column=3, padx=5, pady=5)

# Названия
tk.Label(params_frame, text="Заголовок:").grid(row=2, column=0, padx=5, pady=5, sticky='e')
entry_title = tk.Entry(params_frame, width=30)
entry_title.grid(row=2, column=1, columnspan=3, padx=5, pady=5, sticky='w')
entry_title.insert(0, "График функций")

tk.Label(params_frame, text="Ось X:").grid(row=3, column=0, padx=5, pady=5, sticky='e')
entry_xlabel = tk.Entry(params_frame, width=30)
entry_xlabel.grid(row=3, column=1, columnspan=3, padx=5, pady=5, sticky='w')
entry_xlabel.insert(0, "x")

tk.Label(params_frame, text="Ось Y:").grid(row=4, column=0, padx=5, pady=5, sticky='e')
entry_ylabel = tk.Entry(params_frame, width=30)
entry_ylabel.grid(row=4, column=1, columnspan=3, padx=5, pady=5, sticky='w')
entry_ylabel.insert(0, "f(x)")

# Кнопки действия
btn_frame = tk.Frame(root)
btn_frame.pack(pady=15)

tk.Button(btn_frame, text="Построить график", command=plot_all, bg="#2196F3", fg="white", font=("Arial", 11),
          width=18).pack(side=tk.LEFT, padx=10)
tk.Button(btn_frame, text="Очистить всё", command=clear_all, bg="#9E9E9E", fg="white", font=("Arial", 11),
          width=15).pack(side=tk.LEFT, padx=10)

# Горячая клавиша Enter для добавления
entry_func.bind("<Return>", lambda event: add_function())

root.mainloop()