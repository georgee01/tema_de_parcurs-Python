from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

# Datele studentului: Lazăr George-Gabriel, echipa E11
X = len("George-Gabriel")   # 14
Y = len("Lazăr")            # 5
# X % 6 == 2  ->  linie rosie, marker stea albastra
CULOARE_LINIE = "red"
CULOARE_MARKER = "blue"
MARKER = "*"

CALE_CSV = Path(__file__).parent / "data.csv"


def citeste_date(cale=CALE_CSV):
    return pd.read_csv(cale)


def grafic_toate(df, ax):
    df[["Durata", "Puls", "MaxPuls", "Calorii"]].plot(ax=ax)
    ax.set_title("Toate valorile (Durata, Puls, MaxPuls, Calorii)")
    ax.set_xlabel("Index rand")
    ax.set_ylabel("Valoare")


def grafic_primele_x(df, ax):
    primele = df.head(X)
    primele[["Durata", "Puls", "Calorii"]].plot(ax=ax, marker="o")
    ax.set_title(f"Primele X = {X} valori (Durata, Puls, Calorii)")
    ax.set_xlabel("Index rand")
    ax.set_ylabel("Valoare")


def grafic_ultimele_y(df, ax):
    ultimele = df.tail(Y)
    stiluri = {"Durata": "-", "Puls": "--"}
    for coloana, stil in stiluri.items():
        ax.plot(ultimele.index, ultimele[coloana],
                color=CULOARE_LINIE, linestyle=stil,
                marker=MARKER, markersize=14,
                markerfacecolor=CULOARE_MARKER, markeredgecolor=CULOARE_MARKER,
                label=coloana)
    ax.set_title(f"Ultimele Y = {Y} valori (Durata, Puls)")
    ax.set_xlabel("Index rand")
    ax.set_ylabel("Valoare")
    ax.legend()


def main():
    df = citeste_date()
    fig, axe = plt.subplots(3, 1, figsize=(11, 12))
    grafic_toate(df, axe[0])
    grafic_primele_x(df, axe[1])
    grafic_ultimele_y(df, axe[2])
    fig.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
