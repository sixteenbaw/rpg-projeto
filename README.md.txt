# 🎮 RPG de Aventura — Mundo dos Reinos

## 📚 Descrição do Projeto
O projeto **RPG de Aventura — Mundo dos Reinos** foi desenvolvido em Python com o objetivo de aplicar os conceitos fundamentais aprendidos na disciplina. O jogo funciona diretamente no terminal e permite que o jogador escolha um personagem, enfrente inimigos, evolua de nível, utilize itens, ganhe experiência e explore um sistema simples de aventura.

O sistema conta com:

- Sistema de combate em turnos;
- Inventário de itens;
- Sistema de XP e níveis;
- Loja de itens;
- Salvamento de progresso;
- Eventos aleatórios;
- Menus interativos no terminal.

---

# 👥 Integrantes do Grupo

- Nicoly de Lima Rolim - GitHub -> sixteenbaw
- Geovanny Kaizer -> KaizerGeovanny
- Eduardo Rodrigues -> eduardorodrigues666-ctrl
- Yasmin Ferreira -> yasyas-13
- Rafael Marques -> betulien13

---

# 🛠️ Pré-requisitos

Antes de executar o projeto, é necessário ter instalado:

- Python 3.x

## 🔎 Como verificar a versão do Python
No terminal, execute:

py --version

ou

python --version

Exemplo de saída:

Python 3.12.0

---

# 📂 Estrutura do Projeto

RPG-python/
│
├── rpg_aventura.py
├── codigo-rpg.txt
├── video/
├── FRAMES/
└── README.md

---

# ▶️ Como Executar o Projeto

## 1️⃣ Baixar ou clonar o projeto

Caso utilize Git:

git clone https://github.com/seu-repositorio/rpg-python.git

Ou apenas baixe os arquivos compactados.

---

## 2️⃣ Abrir a pasta do projeto

No terminal:

cd RPG-python

---

## 3️⃣ Executar o jogo

Execute o arquivo principal:

py rpg_aventura.py

ou

python rpg_aventura.py

---

# 🎮 Como Jogar

## Menu Principal
Ao iniciar o jogo, o usuário terá acesso ao menu principal com opções como:

- Iniciar aventura;
- Carregar progresso salvo;
- Visualizar informações;
- Encerrar jogo.

---

## Durante a aventura
O jogador poderá:

- Escolher ações de combate;
- Atacar inimigos;
- Utilizar poções e itens;
- Evoluir atributos;
- Ganhar moedas e experiência;
- Explorar eventos aleatórios.

---

# 🧠 Explicação Técnica do Projeto

## ✅ Unidade 1 — Fundamentos da Linguagem

### Tipos primitivos
Foram utilizados diversos tipos primitivos:

- int → vida, ataque, defesa, moedas e experiência;
- float → cálculos matemáticos e atributos;
- str → nomes de personagens, itens e menus;
- bool → verificações de combate e estados do jogo.

### Entrada e saída de dados
Foram utilizados:

input()
print()

Para interação completa com o usuário através do terminal.

### Bibliotecas padrão utilizadas

import random
import math
import datetime
import json
import os
import time

Cada biblioteca foi utilizada para funções específicas:

- random → sorteios e eventos aleatórios;
- math → cálculos de XP e progressão;
- datetime → registro da data do save;
- json → salvar e carregar progresso;
- os → verificar arquivos existentes;
- time → pausas dramáticas e melhor experiência.

---

# 🧹 Boas Práticas e Clean Code

O grupo utilizou boas práticas de programação:

- Código organizado em funções;
- Comentários explicativos;
- Nomes de variáveis claros;
- Separação lógica das funcionalidades;
- Uso de constantes globais;
- Estrutura modular e legível.

---

# 📄 Documentação

A documentação do projeto inclui:

- README.md;
- Apresentação em slides;
- Vídeo demonstrativo;
- Comentários no código.

---

# 🚀 Tecnologias Utilizadas

- Python 3
- JSON
- Terminal/Console
- Bibliotecas padrão do Python

---

# 📌 Critérios Atendidos

| Critério | Aplicação no Projeto |
|---|---|
| Funcionamento e lógica | Sistema completo de RPG funcional |
| Aplicação de conceitos | Uso de estruturas, funções, listas, dicionários e bibliotecas |
| Boas práticas | Código organizado e comentado |
| Documentação | README estruturado e apresentação |

---

# 📷 Esboço do Projeto

Fluxo básico do sistema:

Menu Principal
      ↓
Escolha do Jogador
      ↓
Exploração
      ↓
Combate
      ↓
Ganho de XP e Itens
      ↓
Loja / Inventário
      ↓
Salvar Progresso

---

# ✅ Conclusão

O projeto permitiu aplicar de forma prática os conteúdos estudados em Python, desenvolvendo lógica de programação, organização de código e interação com o usuário através de um jogo de RPG em terminal.

Além do aprendizado técnico, o trabalho também contribuiu para o desenvolvimento de trabalho em equipe, documentação de software e boas práticas de programação.
