"""Reproduz os experimentos e a Figura 1/Tabela 1 do artigo."""
import argparse
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from src.modelo import N, T, simular

REPETICOES = 30
SEMENTE = 1000
CENARIOS = ((1.00, "#D55E00"), (0.75, "#0072B2"), (0.50, "#009E73"))


def exportar_csv(caminho, colunas, linhas):
    with caminho.open("w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerow(colunas)
        escritor.writerows(linhas)


def executar(destino):
    destino.mkdir(parents=True, exist_ok=True)
    fig, axs = plt.subplots(1, 2, figsize=(8.2, 3.6), sharex=True)
    resumo, por_repeticao, diario = [], [], []

    for q, cor in CENARIOS:
        a = np.array([simular(q, SEMENTE + i) for i in range(REPETICOES)])
        h = a[:, :, 1] * 100 / N
        v = a[:, :, 3] * 100 / N
        novas = (a[:, 0, 0] - a[:, -1, 0]) * 100 / N
        pico = h.max(axis=1)
        dia_pico = h.argmax(axis=1)
        pico_v = v.max(axis=1)
        resumo.append([
            q, novas.mean(), novas.std(ddof=1), pico.mean(),
            np.median(dia_pico), pico_v.mean(),
        ])

        for i in range(REPETICOES):
            por_repeticao.append([
                q, SEMENTE + i, novas[i], pico[i], dia_pico[i], pico_v[i]
            ])
            for dia, (s, inf, r, inf_v) in enumerate(a[i]):
                diario.append([q, SEMENTE + i, dia, s, inf, r, N-inf_v, inf_v])

        for ax, dados in zip(axs, [h, v]):
            ax.plot(dados.mean(axis=0), label=f"{q:.0%} do contato basal", color=cor)
            ax.fill_between(
                np.arange(T + 1), np.quantile(dados, 0.1, axis=0),
                np.quantile(dados, 0.9, axis=0), alpha=0.13, color=cor,
            )

        print(f"Contato {q:.0%}: novas infecções {novas.mean():.2f}% "
              f"(DP {novas.std(ddof=1):.2f}); pico {pico.mean():.2f}%; "
              f"dia mediano {np.median(dia_pico):g}")

    axs[0].set_ylabel("Humanos infectantes (%)")
    axs[1].set_ylabel("Vetores infectantes (%)")
    for ax in axs:
        ax.set_xlabel("Dia")
        ax.grid(alpha=0.2)
    axs[0].legend(fontsize=8, frameon=False)
    fig.tight_layout()
    fig.savefig(destino / "figura_1.png", dpi=220)
    plt.close(fig)

    exportar_csv(destino / "resumo.csv", [
        "contato_relativo", "novas_infeccoes_humanas_pct",
        "dp_novas_infeccoes_pp", "pico_humano_medio_pct",
        "dia_mediano_pico_humano", "pico_vetorial_medio_pct",
    ], resumo)
    exportar_csv(destino / "repeticoes.csv", [
        "contato_relativo", "semente", "novas_infeccoes_humanas_pct",
        "pico_humano_pct", "dia_pico_humano", "pico_vetorial_pct",
    ], por_repeticao)
    exportar_csv(destino / "historico.csv", [
        "contato_relativo", "semente", "dia", "S_h", "I_h", "R_h", "S_v", "I_v",
    ], diario)
    print(f"Resultados gravados em: {destino.resolve()}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("results"))
    executar(parser.parse_args().output)
