from abc import ABC, abstractmethod

class Jogador(ABC):
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade

    @property
    def idade(self):
        return self._idade
    
    @idade.setter
    def idade(self, valor):
        self._idade = self._validar_numero(valor, "idade")

    @property
    def nome(self):
        return self._nome
    
    @nome.setter
    def nome(self, valor):
        if valor.strip() == "":
            raise ValueError("o campo nome não pode ser vazio")
        else:
            self._nome = valor.strip()

    @abstractmethod
    def calcular_desempenho(self):
        pass

    def _validar_numero(self, valor, campo):
        if not isinstance(valor, (int, float)):
            raise TypeError(f"O valor de {campo} não deve ser um número.")
        if valor < 0:
            raise ValueError(f"O valor de {campo} não pode ser negativo.")
        return valor
    
class JogadorFutebol(Jogador):
    def __init__(self, nome, gols, assistencias, idade):
        super().__init__(nome, idade)
        self.gols = gols
        self.assistencias = assistencias

    @property
    def gols(self):
        return self._gols
    
    @gols.setter
    def gols(self, valor):
        self._gols = self._validar_numero(valor, "gols")

    @property
    def assistencias(self):
        return self._assistencias
    
    @assistencias.setter
    def assistencias(self, valor):
        self._assistencias = self._validar_numero(valor, "assistencias")
    
    def calcular_desempenho(self):
        return (self.gols * 2) + self.assistencias
    
class JogadorBasquete(Jogador):
    def __init__(self, nome, pontos, rebotes, idade):
        super().__init__(nome, idade)
        self.pontos = pontos
        self.rebotes = rebotes
    
    @property
    def pontos(self):
        return self._pontos
    
    @pontos.setter
    def pontos(self, valor):
        self._pontos = self._validar_numero(valor, "pontos")

    @property
    def rebotes(self):
        return self._rebotes
    
    @rebotes.setter
    def rebotes(self, valor):
        self._rebotes = self._validar_numero(valor, "rebotes")
    
    def calcular_desempenho(self):
        return (self.rebotes * 1.5) + self.pontos
    
class JogadorVolei(Jogador):
    def __init__(self, nome, aces, bloqueios, idade):
        super().__init__(nome, idade)
        self.aces = aces
        self.bloqueios = bloqueios
    
    @property
    def aces(self):
        return self._aces
    
    @aces.setter
    def aces(self, valor):
        self._aces = self._validar_numero(valor, "aces")

    @property
    def bloqueios(self):
        return self._bloqueios
    
    @bloqueios.setter
    def bloqueios(self, valor):
        self._bloqueios = self._validar_numero(valor, "bloqueios")
    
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
            print(f"nome:{j.nome}| tipo: {type(j).__name__}| idade: {j.idade}| desempenho:{desempenho}")
            
    def identificarMelhorJogador(self):
        if not self._jogadores:
            return None
        melhor = max(self._jogadores, key=lambda j: j.calcular_desempenho())
        print(f"\nDestaque: {melhor.nome} com desempenho de {melhor.calcular_desempenho():.2f}")
        return melhor

def main():
    meu_time = TimeAnalise()

    j1 = JogadorFutebol("Arrascaeta", 31, 10, 25)
    j2 = JogadorBasquete("LeBron",29, 30, 30)
    j3 = JogadorVolei("Bruninho", 19, 5, 18)

    meu_time.adicionarJogador(j1)
    meu_time.adicionarJogador(j2)
    meu_time.adicionarJogador(j3)

    meu_time.listarJogadores()
    meu_time.identificarMelhorJogador() 

main()