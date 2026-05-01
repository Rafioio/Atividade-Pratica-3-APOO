from abc import ABC, abstractmethod

class Jogador(ABC):
    def __init__(self, nome):
        self._nome = nome
    
    @property
    def nome(self):
        return self._nome
    
    @abstractmethod
    def calcular_desempenho(self):
        pass
    def _validar_valor(self, valor, campo):
        if valor < 0:
            raise ValueError(f"O valor de {campo} não pode ser negativo.")
        if valor == "":
            raise ValueError(f"O valor de {campo} não pode ser vazio.")
        return valor
    
class JogadorFutebol(Jogador):
    def __init__(self, nome, gols, assistencias):
        super().__init__(nome)
        self.gols = gols
        self.assistencias = assistencias

    @property
    def gols(self):
        return self._gols
    
    @gols.setter
    def gols(self, valor):
        self._gols = self._validar_valor(valor, "gols")

    @property
    def assistencias(self):
        return self._assistencias
    
    @assistencias.setter
    def assistencias(self, valor):
        self._assistencias = self._validar_valor(valor, "assistencias")
    
    def calcular_desempenho(self):
        return (self.gols * 2) + self.assistencias
    
class JogadorBasquete(Jogador):
    def __init__(self, nome, pontos, rebotes):
        super().__init__(nome)
        self.pontos = pontos
        self.rebotes = rebotes
    
    @property
    def pontos(self):
        return self._pontos
    
    @pontos.setter
    def pontos(self, valor):
        self._pontos = self._validar_valor(valor, "pontos")

    @property
    def rebotes(self):
        return self._rebotes
    
    @rebotes.setter
    def rebotes(self, valor):
        self._rebotes = self._validar_valor(valor, "rebotes")
    
    def calcular_desempenho(self):
        return (self.rebotes * 1.5) + self.pontos
    
class JogadorVolei(Jogador):
    def __init__(self, nome, aces, bloqueios):
        super().__init__(nome)
        self.aces = aces
        self.bloqueios = bloqueios
    
    @property
    def aces(self):
        return self._aces
    
    @aces.setter
    def aces(self, valor):
        self._aces = self._validar_valor(valor, "aces")

    @property
    def bloqueios(self):
        return self._bloqueios
    
    @bloqueios.setter
    def bloqueios(self, valor):
        self._bloqueios = self._validar_valor(valor, "bloqueios")
    
    def calcular_desempenho(self):
        return (self.bloqueios * 1.5) + self.aces

class TimeAnalise:
    def __init__(self):
        self._jogadores = []
    
    def adicionarJogador(self, jogador):
        if isinstance(jogador, Jogador):
            self._jogadores.append(jogador)
        else:
            raise TypeError("Erro: Objeto não é um tipo de Jogador válido.")
    
    def listarJogadores(self):
        print("\n--- Lista de Jogadores ---")
        for j in self._jogadores:
            desempenho = j.calcular_desempenho()
            print(f"nome:{j.nome}| tipo: {type(j).__name__}| desempenho:{desempenho}")
            
    def identificarMelhorJogador(self):
        if not self._jogadores:
            return None
        melhor = max(self._jogadores, key=lambda j: j.calcular_desempenho())
        print(f"\nDestaque: {melhor.nome} com desempenho de {melhor.calcular_desempenho():.2f}")
        return melhor

def main():
    meu_time = TimeAnalise()

    j1 = JogadorFutebol("Arrascaeta", 10, 15)
    j2 = JogadorBasquete("LeBron", 30, 10)
    j3 = JogadorVolei("Bruninho", 5, 8)

    meu_time.adicionarJogador(j1)
    meu_time.adicionarJogador(j2)
    meu_time.adicionarJogador(j3)

    meu_time.listarJogadores()
    meu_time.identificarMelhorJogador() 

main()