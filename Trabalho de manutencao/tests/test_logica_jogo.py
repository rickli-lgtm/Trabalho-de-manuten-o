import unittest
import logica_jogo as logica

class TestLogicaJogo(unittest.TestCase):

    def test_criar_tabuleiro(self):
        tabuleiro = logica.criar_tabuleiro()

        self.assertEqual(len(tabuleiro), 9)
        self.assertEqual(tabuleiro, [' '] * 9)

    def test_jogada_valida_livre(self):
        tabuleiro = [' '] * 9

        self.assertTrue(logica.jogada_valida(tabuleiro, 5))

    def test_jogada_valida_ocupada(self):
        tabuleiro = [' '] * 9
        tabuleiro[4] = 'X'

        self.assertFalse(logica.jogada_valida(tabuleiro, 5))

    def test_jogada_valida_fora_limite(self):
        tabuleiro = [' '] * 9

        self.assertFalse(logica.jogada_valida(tabuleiro, 0))
        self.assertFalse(logica.jogada_valida(tabuleiro, 10))

    def test_fazer_jogada(self):
        tabuleiro = [' '] * 9

        logica.fazer_jogada(tabuleiro, 1, 'X')

        self.assertEqual(tabuleiro[0], 'X')

    def test_obter_posicoes_livres(self):
        tabuleiro = [
            'X', ' ', 'O',
            ' ', 'X', ' ',
            'O', ' ', ' '
        ]

        livres = logica.obter_posicoes_livres(tabuleiro)

        self.assertEqual(livres, [2, 4, 6, 8, 9])

    def test_vitoria_linha(self):
        tabuleiro = [
            'X', 'X', 'X',
            ' ', ' ', ' ',
            ' ', ' ', ' '
        ]

        self.assertEqual(
            logica.verificar_vencedor(tabuleiro),
            'X'
        )

    def test_vitoria_coluna(self):
        tabuleiro = [
            'O', ' ', ' ',
            'O', ' ', ' ',
            'O', ' ', ' '
        ]

        self.assertEqual(
            logica.verificar_vencedor(tabuleiro),
            'O'
        )

    def test_vitoria_diagonal(self):
        tabuleiro = [
            'X', ' ', ' ',
            ' ', 'X', ' ',
            ' ', ' ', 'X'
        ]

        self.assertEqual(
            logica.verificar_vencedor(tabuleiro),
            'X'
        )

    def test_sem_vencedor(self):
        tabuleiro = [
            'X', 'O', 'X',
            'O', 'X', 'O',
            'O', 'X', 'O'
        ]

        self.assertIsNone(
            logica.verificar_vencedor(tabuleiro)
        )

    def test_tabuleiro_cheio(self):
        tabuleiro = [
            'X', 'O', 'X',
            'O', 'X', 'O',
            'O', 'X', 'O'
        ]

        self.assertTrue(
            logica.tabuleiro_cheio(tabuleiro)
        )

    def test_tabuleiro_nao_cheio(self):
        tabuleiro = [
            'X', 'O', ' ',
            'O', 'X', 'O',
            'O', 'X', 'O'
        ]

        self.assertFalse(
            logica.tabuleiro_cheio(tabuleiro)
        )


if __name__ == '__main__':
    unittest.main()