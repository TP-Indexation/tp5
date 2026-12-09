"""TP5 - Partie A : Saturation de TF dans BM25."""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def tf_sat(tf, k1=1.2, b=0.75, dl=None, avgdl=None):
    """Composante TF saturée de BM25.

    Si dl et avgdl ne sont pas fournis, on suppose |D| = avgdl (donc K_D = k1).
    """
    if dl is None or avgdl is None:
        K = k1
    else:
        K = k1 * (1 - b + b * dl / avgdl)
    if tf == 0:
        return 0.0
    return tf * (k1 + 1) / (tf + K)


def question_a2():
    """A2 : Tableau de saturation pour k1 = 1.2."""
    k1 = 1.2
    borne = k1 + 1
    tfs = [1, 2, 3, 5, 10, 20, 50]

    print("=== A2 : Tableau TF_sat (k1 = 1.2, borne = 2.2) ===")
    print(f"{'tf':>4} | {'TF_sat':>10} | {'Gain':>10} | {'% borne':>10}")
    print("-" * 43)

    prev = None
    for tf in tfs:
        val = tf_sat(tf, k1=k1)
        gain = f"{val - prev:+.4f}" if prev is not None else "—"
        pct = 100.0 * val / borne
        print(f"{tf:>4} | {val:>10.4f} | {gain:>10} | {pct:>9.2f}%")
        prev = val
    print()


def question_a3(save_path="tf_sat_courbes.png"):
    """A3 : Courbes TF_sat(tf) pour plusieurs k1 et vérification limite k1 -> 0."""
    tf_vals = np.linspace(0, 30, 301)
    k1_values = [0.5, 1.2, 2.0, 10.0]

    fig, ax = plt.subplots(figsize=(8, 5))
    colors = plt.rcParams["axes.prop_cycle"].by_key()["color"]

    for color, k1 in zip(colors, k1_values):
        y = [tf_sat(float(t), k1=k1) for t in tf_vals]
        ax.plot(tf_vals, y, color=color, linewidth=2, label=f"k1 = {k1} (borne = {k1 + 1:.1f})")
        ax.axhline(k1 + 1, color=color, linestyle="--", linewidth=1, alpha=0.7)

    ax.plot(tf_vals, tf_vals, color="black", linestyle=":", linewidth=1.8, label="TF brut (y = tf)")
    ax.set_xlim(0, 30)
    ax.set_ylim(0, 14)
    ax.set_xlabel("tf (fréquence brute du terme)")
    ax.set_ylabel("TF_sat(tf)")
    ax.set_title("Saturation de TF dans BM25 selon k1 (avec bornes k1 + 1)")
    ax.grid(True, linestyle=":", alpha=0.5)
    ax.legend(loc="upper left", fontsize=9)
    fig.tight_layout()
    fig.savefig(save_path, dpi=150)
    plt.close(fig)

    print(f"=== A3 : Graphique enregistré dans {save_path} ===")
    print("Vérification quand k1 -> 0 (k1 = 0.01) :")
    for tf in [1, 2, 5, 10, 50]:
        print(f"  tf = {tf:>2} -> TF_sat = {tf_sat(tf, k1=0.01):.6f}")
    print()


def question_a4():
    """A4 : Vérification numérique de tf = K_D * p / (1 - p) pour k1 = 1.2."""
    k1 = 1.2
    K_D = k1  # car |D| = avgdl
    borne = k1 + 1

    print("=== A4 : Vérification de la fraction p de la borne (k1 = 1.2) ===")
    for p in [0.5, 0.9]:
        tf = K_D * p / (1 - p)
        val = tf_sat(tf, k1=k1)
        print(f"  p = {p:.1f} -> tf = {tf:>5.2f}, TF_sat = {val:.4f}, TF_sat / borne = {val / borne:.4f}")
    print()


def question_a5():
    """A5 : Effet de la longueur |D| (court vs long) pour tf = 3, k1 = 1.2, b = 0.75."""
    k1, b, avgdl, tf = 1.2, 0.75, 100, 3
    borne = k1 + 1

    print("=== A5 : Document court vs document long (tf = 3, k1 = 1.2, b = 0.75, avgdl = 100) ===")
    for label, dl in [("Document court", 50), ("Document long ", 200)]:
        K_D = k1 * (1 - b + b * dl / avgdl)
        val = tf_sat(tf, k1=k1, b=b, dl=dl, avgdl=avgdl)
        print(f"  {label} (|D| = {dl:>3}) : K_D = {K_D:.4f}, TF_sat = {val:.4f} ({100 * val / borne:.2f}% de la borne)")
    print()


def main():
    question_a2()
    question_a3()
    question_a4()
    question_a5()


if __name__ == "__main__":
    main()
