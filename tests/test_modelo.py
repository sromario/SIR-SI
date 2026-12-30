import unittest
import numpy as np
from src.modelo import N, L, INICIAIS, fracao_local, simular


class TestModelo(unittest.TestCase):
    def test_inicial_e_conservacao(self):
        a = simular(1, 1000, dias=20)
        np.testing.assert_equal(a[0], [N-INICIAIS, INICIAIS, 0, 0])
        self.assertEqual(a.shape, (21, 4))
        self.assertTrue(np.all(a[:, :3].sum(axis=1) == N))
        self.assertTrue(np.all(np.diff(a[:, 0]) <= 0))
        self.assertTrue(np.all(np.diff(a[:, 2]) >= 0))
        self.assertTrue(np.all((a[:, 3] >= 0) & (a[:, 3] <= N)))

    def test_sem_contato(self):
        a = simular(0, 1000, dias=20)
        self.assertTrue(np.all(a[:, 0] == N-INICIAIS))
        self.assertTrue(np.all(a[:, 3] == 0))

    def test_reprodutibilidade(self):
        np.testing.assert_array_equal(
            simular(.75, 1003, dias=30), simular(.75, 1003, dias=30)
        )

    def test_bordas_periodicas(self):
        m = np.zeros((L, L), bool)
        m[0, 0] = True
        f = fracao_local(m)
        self.assertAlmostEqual(f[-1, -1], 1/9)
        self.assertAlmostEqual(f[0, 0], 1/9)
        self.assertEqual(np.count_nonzero(f), 9)
        self.assertAlmostEqual(f.sum(), 1)


if __name__ == "__main__":
    unittest.main()
