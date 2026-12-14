import tkinter as tk
from tkinter import ttk

from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk
from matplotlib.figure import Figure

from grafice import citeste_date, grafic_toate, grafic_primele_x, grafic_ultimele_y


def adauga_tab(notebook, titlu, functie_grafic, df):
    cadru = ttk.Frame(notebook)
    notebook.add(cadru, text=titlu)

    fig = Figure(figsize=(10, 6))
    ax = fig.add_subplot(111)
    functie_grafic(df, ax)
    fig.tight_layout()

    canvas = FigureCanvasTkAgg(fig, master=cadru)
    canvas.draw()
    NavigationToolbar2Tk(canvas, cadru)
    canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)


def main():
    df = citeste_date()

    fereastra = tk.Tk()
    fereastra.title("Tema de parcurs - Problema 2 - Lazar George-Gabriel (E11)")
    fereastra.geometry("1100x750")

    notebook = ttk.Notebook(fereastra)
    notebook.pack(fill=tk.BOTH, expand=True)

    adauga_tab(notebook, "Toate valorile", grafic_toate, df)
    adauga_tab(notebook, "Primele X valori", grafic_primele_x, df)
    adauga_tab(notebook, "Ultimele Y valori", grafic_ultimele_y, df)

    fereastra.mainloop()


if __name__ == "__main__":
    main()
