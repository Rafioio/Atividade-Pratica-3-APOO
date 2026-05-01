**Institui¸c~ao:** Universidade Federal de Minas Gerais (UFMG) 
**Disciplina:** Algoritmos e Estruturas de Dados / Programa¸c~ao Orientada a Objetos 
**Professor(a):** Luiza Bernardes Real 
**Ano/Semestre:** 2026/1 
## Alunos Participantes 
**Rafael Campello** (Matrıcula: 2024017457) 
**Gustavo Silvestre** (Matrıcula: 2024019948) 
**Gustavo de Oliveira Cardoso Rezende** (Matrıcula: 2024015802)

Sistema de Análise de Desempenho Esportivo (APPOO 2026/1)
Este repositório contém a implementação da Atividade Prática 3 da disciplina de Análise e Projeto Orientado a Objetos, ministrada pela Prof. Luiza Bernardes Real. O projeto consiste em um sistema em Python para automação e cálculo de estatísticas de atletas de diferentes modalidades esportivas.

🎯 Objetivo
O objetivo principal é aplicar os pilares da Programação Orientada a Objetos (POO) — Abstração, Encapsulamento, Herança e Polimorfismo — para gerenciar e analisar o desempenho de jogadores de Futebol, Basquete e Vôlei de forma padronizada e segura.

🛠️ Tecnologias Utilizadas
Linguagem: Python 3.x

Paradigma: Orientação a Objetos

Bibliotecas: abc (Abstract Base Classes) para definição de interfaces e classes abstratas.

🏗️ Estrutura do Projeto
O sistema é composto pelas seguintes entidades:

Jogador (Classe Abstrata): Define a base para todos os atletas, exigindo a implementação do método de cálculo de desempenho.

Classes Especializadas:

JogadorFutebol: Desempenho baseado em gols e assistências.

JogadorBasquete: Desempenho baseado em pontos, rebotes e assistências.

JogadorVolei: Desempenho baseado em aces, bloqueios e ataques.

TimeAnalise: Classe responsável por gerenciar a coleção de jogadores, realizar a listagem, processar o polimorfismo e identificar o destaque da equipe.

🛡️ Diferenciais da Implementação
Encapsulamento Rigoroso: Uso de @property e setters para proteção de atributos, garantindo que estatísticas negativas não sejam registradas.

Polimorfismo: Processamento de diferentes tipos de jogadores dentro de uma mesma coleção de dados.

Tratamento de Exceções: Validação de entradas para assegurar a integridade dos dados inseridos no sistema.