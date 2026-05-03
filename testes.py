import unittest
from sistema import JogadorFutebol, JogadorBasquete, JogadorVolei, TimeAnalise

class TestSistemaEsportivo(unittest.TestCase):

    def test_nome_vazio(self):
        """Testa se o sistema impede nomes vazios ou com espaços"""
        with self.assertRaises(ValueError):
            JogadorFutebol("   ", 10, 5, 25)

    def test_valores_negativos(self):
        """Testa se o sistema impede estatísticas negativas"""
        with self.assertRaises(ValueError):
            # Testando gols negativos
            JogadorFutebol("Gabigol", -1, 5, 28)
        with self.assertRaises(ValueError):
            # Testando idade negativa
            JogadorBasquete("LeBron", 30, 10, -5)

    def test_tipo_invalido(self):
        """Testa se o sistema impede tipos não numéricos em campos estatísticos"""
        with self.assertRaises(TypeError):
            JogadorVolei("Bruninho", "muitos", 5, 30)

    ## --- TESTES DE DESEMPENHO (POLIMORFISMO) ---

    def test_calculo_futebol(self):
        """Valida a regra de desempenho do futebol: (gols * 2) + assistências"""
        j = JogadorFutebol("Zico", 10, 5, 30)
        self.assertEqual(j.calcular_desempenho(), 25)

    def test_calculo_basquete(self):
        """Valida a regra de desempenho do basquete: (rebotes * 1.5) + pontos"""
        j = JogadorBasquete("Oscar", 20, 10, 35)
        self.assertEqual(j.calcular_desempenho(), 35.0)

    def test_adicao_jogador_invalido(self):
        """Testa se a classe TimeAnalise aceita apenas objetos do tipo Jogador"""
        time = TimeAnalise()
        with self.assertRaises(TypeError):
            time.adicionarJogador("Não sou um objeto Jogador")

    def test_melhor_jogador(self):
        """Verifica se o sistema identifica corretamente o destaque do time[cite: 1]"""
        time = TimeAnalise()
        j_ruim = JogadorFutebol("Ruim", 1, 1, 20)      # Desempenho: 3
        j_bom = JogadorFutebol("Craque", 50, 50, 25)  # Desempenho: 150
        
        time.adicionarJogador(j_ruim)
        time.adicionarJogador(j_bom)
        
        melhor = time.identificarMelhorJogador()
        self.assertEqual(melhor.nome, "Craque")

if __name__ == '__main__':
    unittest.main()