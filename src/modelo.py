"""Autômato celular probabilístico de duas camadas com bordas periódicas."""
import numpy as np

L = 50                         # lado da grade
N = L * L                      # unidades por camada
T = 180                        # passos diários
INICIAIS = 10
BETA_H = 0.45                  # parâmetros hipotéticos, não calibrados
BETA_V = 0.45
GAMMA = 1 / 7
MU = 1 / 14
S, I, R = 0, 1, 2


def fracao_local(mascara):
    """Fração infectante nas 9 posições da camada oposta (Moore + centro)."""
    return sum(
        np.roll(mascara.astype(float), (i, j), (0, 1))
        for i in (-1, 0, 1)
        for j in (-1, 0, 1)
    ) / 9


def atualizar(h, v, q, rng):
    """Calcula a nova geração usando exclusivamente os estados anteriores."""
    sorteio_h = rng.random(h.shape)
    sorteio_v = rng.random(v.shape)
    prob_h = 1 - np.exp(-q * BETA_H * fracao_local(v))
    prob_v = 1 - np.exp(-q * BETA_V * fracao_local(h == I))
    prob_recuperacao = 1 - np.exp(-GAMMA)
    prob_substituicao = 1 - np.exp(-MU)

    proximo_h = h.copy()
    proximo_h[(h == S) & (sorteio_h < prob_h)] = I
    proximo_h[(h == I) & (sorteio_h < prob_recuperacao)] = R

    # True = vetor infectante; False = vetor suscetível.
    # A saída de um vetor infectante representa morte/reposição, não recuperação.
    proximo_v = (
        (v & (sorteio_v >= prob_substituicao))
        | (~v & (sorteio_v < prob_v))
    )
    return proximo_h, proximo_v


def simular(q, semente, dias=T):
    """Retorna matriz (dias+1, 4): [S humano, I humano, R humano, I vetor]."""
    if not 0 <= q <= 1:
        raise ValueError("q precisa estar entre 0 e 1")
    if dias < 0:
        raise ValueError("O número de dias não pode ser negativo")

    rng = np.random.default_rng(semente)
    h = np.zeros((L, L), dtype=int)
    v = np.zeros((L, L), dtype=bool)
    h.flat[rng.choice(N, INICIAIS, replace=False)] = I
    historico = []

    for dia in range(dias + 1):
        historico.append([
            np.sum(h == S), np.sum(h == I), np.sum(h == R), np.sum(v)
        ])
        if dia == dias:
            break
        proximo_h, proximo_v = atualizar(h, v, q, rng)
        if np.sum(proximo_h == S) > np.sum(h == S):
            raise RuntimeError("A população suscetível humana não pode crescer")
        h, v = proximo_h, proximo_v

    historico = np.array(historico)
    if not np.all(historico[:, :3].sum(axis=1) == N):
        raise RuntimeError("A população humana não foi conservada")
    return historico
