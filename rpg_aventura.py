"""
=============================================================================
  ██████╗ ██████╗  ██████╗     ██████╗  █████╗  ██████╗
  ██╔══██╗██╔══██╗██╔════╝     ██╔══██╗██╔══██╗██╔════╝
  ██████╔╝██████╔╝██║  ███╗    ██████╔╝███████║██║  ███╗
  ██╔══██╗██╔═══╝ ██║   ██║    ██╔══██╗██╔══██║██║   ██║
  ██║  ██║██║     ╚██████╔╝    ██║  ██║██║  ██║╚██████╔╝
  ╚═╝  ╚═╝╚═╝      ╚═════╝     ╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝
            RPG DE AVENTURA - MUNDO DOS REINOS
=============================================================================

"""

# =============================================================================
# IMPORTAÇÕES — Unidade 1: Biblioteca padrão obrigatória
# =============================================================================
import random        # Sorteios de dano, inimigos, eventos aleatórios
import time          # Pausas dramáticas para melhor experiência
import math          # Cálculos de atributos e XP
import datetime      # Salvar data da aventura no arquivo
import json          # Salvar e carregar progresso em formato estruturado
import os            # Verificar se arquivo de save existe

# =============================================================================
# CONSTANTES GLOBAIS
# =============================================================================

# Cores para terminal (ANSI escape codes)
COR_RESET   = "\033[0m"
COR_AMARELO = "\033[93m"
COR_VERDE   = "\033[92m"
COR_VERMELHO= "\033[91m"
COR_CIANO   = "\033[96m"
COR_MAGENTA = "\033[95m"
COR_AZUL    = "\033[94m"
COR_BRANCO  = "\033[97m"

# XP necessário para cada nível (calculado com math.floor)
XP_POR_NIVEL = {
    1: 0,
    2: 100,
    3: 250,
    4: 450,
    5: 700,
    6: 1000,
    7: 1400,
    8: 1900,
    9: 2500,
    10: 9999
}

# =============================================================================
# CATÁLOGO DE ITENS — Unidade 3: Dicionários para dados dos itens
# =============================================================================
CATALOGO_ITENS = {
    "Poção Pequena": {
        "tipo": "pocao",        # str
        "cura": 30,             # int
        "preco": 20,            # int
        "raridade": "Comum",    # str
        "descricao": "Restaura 30 pontos de vida."
    },
    "Poção Grande": {
        "tipo": "pocao",
        "cura": 70,
        "preco": 50,
        "raridade": "Incomum",
        "descricao": "Restaura 70 pontos de vida."
    },
    "Elixir de Mana": {
        "tipo": "mana",
        "mana": 40,
        "preco": 40,
        "raridade": "Incomum",
        "descricao": "Restaura 40 pontos de mana."
    },
    "Espada de Ferro": {
        "tipo": "arma",
        "bonus_ataque": 10,     # int
        "preco": 80,
        "raridade": "Comum",
        "descricao": "Aumenta o ataque em 10."
    },
    "Cajado Arcano": {
        "tipo": "arma",
        "bonus_ataque": 15,
        "preco": 100,
        "raridade": "Incomum",
        "descricao": "Aumenta o ataque em 15."
    },
    "Arco Élfico": {
        "tipo": "arma",
        "bonus_ataque": 12,
        "preco": 90,
        "raridade": "Incomum",
        "descricao": "Aumenta o ataque em 12."
    },
    "Armadura de Couro": {
        "tipo": "armadura",
        "bonus_defesa": 8,      # int
        "preco": 70,
        "raridade": "Comum",
        "descricao": "Aumenta a defesa em 8."
    },
    "Runa do Poder": {
        "tipo": "especial",
        "bonus_ataque": 20,
        "bonus_defesa": 10,
        "preco": 200,
        "raridade": "Raro",
        "descricao": "Item raro. +20 ATQ e +10 DEF."
    },
}

# =============================================================================
# CATÁLOGO DE INIMIGOS — Unidade 3: Dicionários para dados dos inimigos
# =============================================================================
INIMIGOS_NORMAIS = [
    {"nome": "Goblin",      "vida": 40,  "ataque": 8,  "defesa": 2,  "xp": 30,  "moedas": 15},
    {"nome": "Lobo Cinza",  "vida": 50,  "ataque": 10, "defesa": 3,  "xp": 40,  "moedas": 10},
    {"nome": "Orc",         "vida": 70,  "ataque": 14, "defesa": 5,  "xp": 60,  "moedas": 25},
    {"nome": "Esqueleto",   "vida": 45,  "ataque": 9,  "defesa": 4,  "xp": 35,  "moedas": 12},
    {"nome": "Banshee",     "vida": 55,  "ataque": 12, "defesa": 2,  "xp": 50,  "moedas": 20},
    {"nome": "Troll",       "vida": 90,  "ataque": 16, "defesa": 7,  "xp": 80,  "moedas": 35},
    {"nome": "Vampiro",     "vida": 75,  "ataque": 18, "defesa": 6,  "xp": 90,  "moedas": 40},
]

# Chefes especiais (Funcionalidade Extra)
CHEFES = [
    {
        "nome": "Dragão das Sombras",
        "vida": 300, "ataque": 35, "defesa": 15,
        "xp": 500,  "moedas": 200,
        "habilidade": "Sopro de Fogo",  # str
        "chefe": True                   # bool
    },
    {
        "nome": "Lich Supremo",
        "vida": 250, "ataque": 40, "defesa": 10,
        "xp": 450,  "moedas": 180,
        "habilidade": "Toque da Morte",
        "chefe": True
    },
    {
        "nome": "Golem de Pedra",
        "vida": 350, "ataque": 28, "defesa": 25,
        "xp": 480,  "moedas": 190,
        "habilidade": "Terremoto",
        "chefe": True
    },
]

# =============================================================================
# MISSÕES — Unidade 3: Lista de dicionários
# =============================================================================
MISSOES_DISPONIVEIS = [
    {
        "id": 1,
        "titulo": "Primeira Batalha",
        "descricao": "Derrote 3 inimigos.",
        "objetivo": "matar",
        "quantidade": 3,
        "progresso": 0,
        "recompensa_xp": 80,
        "recompensa_moedas": 50,
        "concluida": False          # bool
    },
    {
        "id": 2,
        "titulo": "Caçador de Goblins",
        "descricao": "Derrote 5 Goblins.",
        "objetivo": "matar_goblin",
        "quantidade": 5,
        "progresso": 0,
        "recompensa_xp": 150,
        "recompensa_moedas": 80,
        "concluida": False
    },
    {
        "id": 3,
        "titulo": "Comerciante Iniciante",
        "descricao": "Acumule 100 moedas de ouro.",
        "objetivo": "moedas",
        "quantidade": 100,
        "progresso": 0,
        "recompensa_xp": 100,
        "recompensa_moedas": 0,
        "concluida": False
    },
    {
        "id": 4,
        "titulo": "Sobrevivente",
        "descricao": "Chegue ao nível 3.",
        "objetivo": "nivel",
        "quantidade": 3,
        "progresso": 0,
        "recompensa_xp": 200,
        "recompensa_moedas": 120,
        "concluida": False
    },
    {
        "id": 5,
        "titulo": "Caçador de Chefes",
        "descricao": "Derrote 1 chefe.",
        "objetivo": "matar_chefe",
        "quantidade": 1,
        "progresso": 0,
        "recompensa_xp": 300,
        "recompensa_moedas": 150,
        "concluida": False
    },
]

# =============================================================================
# FUNÇÕES UTILITÁRIAS — Unidade 4: Funções auxiliares bem documentadas
# =============================================================================

def pausar(segundos: float = 1.0):
    """
    Pausa a execução por um determinado tempo.
    
    Parâmetros:
        segundos (float): Tempo de pausa em segundos.
    """
    time.sleep(segundos)  # float — Unidade 1


def limpar_linha():
    """Imprime uma linha separadora para melhorar a legibilidade."""
    print(COR_CIANO + "─" * 55 + COR_RESET)


def titulo(texto: str):
    """
    Exibe um título centralizado e destacado.
    
    Parâmetros:
        texto (str): Texto a ser exibido como título.
    """
    limpar_linha()
    print(COR_AMARELO + f"  {texto.upper()}" + COR_RESET)
    limpar_linha()


def cor_raridade(raridade: str) -> str:
    """
    Retorna a cor ANSI correspondente à raridade do item.
    
    Parâmetros:
        raridade (str): Nome da raridade.
    
    Retorna:
        str: Código de cor ANSI.
    """
    # Dicionário de cores por raridade — U3: Dicionário
    cores = {
        "Comum": COR_BRANCO,
        "Incomum": COR_VERDE,
        "Raro": COR_AZUL,
        "Épico": COR_MAGENTA,
        "Lendário": COR_AMARELO,
    }
    return cores.get(raridade, COR_BRANCO)  # .get() evita KeyError


def entrada_inteira(prompt: str, minimo: int = None, maximo: int = None) -> int:
    """
    Lê uma entrada inteira do usuário com validação.
    Implementa tratamento de erros — Unidade 4: try/except.
    
    Parâmetros:
        prompt  (str): Mensagem exibida ao usuário.
        minimo  (int): Valor mínimo aceito (opcional).
        maximo  (int): Valor máximo aceito (opcional).
    
    Retorna:
        int: Valor inteiro válido digitado pelo usuário.
    """
    while True:  # U2: while — repete até entrada válida
        try:
            valor = int(input(prompt))  # int() — conversão de tipo, U1
            # Verifica faixa de valores se especificada
            if minimo is not None and valor < minimo:
                print(COR_VERMELHO + f"  Digite um valor >= {minimo}." + COR_RESET)
                continue
            if maximo is not None and valor > maximo:
                print(COR_VERMELHO + f"  Digite um valor <= {maximo}." + COR_RESET)
                continue
            return valor
        except ValueError:  # U4: tratamento de erro para entrada não numérica
            print(COR_VERMELHO + "  ⚠ Digite apenas números!" + COR_RESET)


# =============================================================================
# CRIAÇÃO DO PERSONAGEM — Unidade 3: Função com retorno de dicionário
# =============================================================================

def criar_personagem() -> dict:
    """
    Solicita dados ao jogador e cria o dicionário do personagem.
    
    Classes disponíveis: Guerreiro, Mago, Arqueiro.
    Cada classe possui atributos iniciais distintos.
    
    Retorna:
        dict: Dicionário completo com todos os atributos do personagem.
    """
    titulo("CRIAÇÃO DE PERSONAGEM")

    # --- Nome do personagem --- U1: str, input()
    nome = ""
    while not nome.strip():  # U2: while — garante nome não vazio
        nome = input(COR_CIANO + "  Digite o nome do seu herói: " + COR_RESET)
        if not nome.strip():
            print(COR_VERMELHO + "  O nome não pode ser vazio!" + COR_RESET)

    print()
    titulo("ESCOLHA SUA CLASSE")
    print("  [1] ⚔  Guerreiro — Alta vida e defesa, ataque médio")
    print("  [2] 🔮 Mago      — Vida baixa, alto ataque mágico, habilidades especiais")
    print("  [3] 🏹 Arqueiro  — Equilibrado, alta chance crítica")
    print()

    opcao_classe = entrada_inteira(
        COR_CIANO + "  Escolha sua classe (1-3): " + COR_RESET,
        minimo=1, maximo=3
    )

    # U2: if/elif/else — determina atributos com base na classe
    if opcao_classe == 1:
        classe        = "Guerreiro"     # str
        vida_max      = 120             # int
        mana_max      = 40              # int
        ataque_base   = 18              # int
        defesa_base   = 12              # int
        chance_critica = 0.10           # float — 10%
        habilidade     = "Golpe Brutal" # str
        simbolo        = "⚔"
    elif opcao_classe == 2:
        classe         = "Mago"
        vida_max       = 80
        mana_max       = 120
        ataque_base    = 25
        defesa_base    = 5
        chance_critica = 0.15           # float — 15%
        habilidade     = "Bola de Fogo"
        simbolo        = "🔮"
    else:
        classe         = "Arqueiro"
        vida_max       = 100
        mana_max       = 60
        ataque_base    = 20
        defesa_base    = 8
        chance_critica = 0.25           # float — 25%
        habilidade     = "Flecha Dupla"
        simbolo        = "🏹"

    # Dicionário do personagem — U3: Dicionário com vários tipos
    personagem = {
        "nome":           nome,           # str
        "classe":         classe,         # str
        "simbolo":        simbolo,        # str
        "nivel":          1,              # int
        "xp":             0,              # int
        "vida":           vida_max,       # int
        "vida_max":       vida_max,       # int
        "mana":           mana_max,       # int
        "mana_max":       mana_max,       # int
        "ataque":         ataque_base,    # int
        "defesa":         defesa_base,    # int
        "chance_critica": chance_critica, # float
        "habilidade":     habilidade,     # str
        "moedas":         50,             # int — começa com 50 moedas
        "vivo":           True,           # bool
        "arma_equipada":  None,           # str ou None
        "armadura_equipada": None,        # str ou None
        "kills":          0,              # int — total de inimigos derrotados
        "kills_goblin":   0,              # int
        "kills_chefe":    0,              # int
    }

    print()
    print(COR_VERDE + f"  ✔ Personagem '{nome}' criado com sucesso!" + COR_RESET)
    pausar(1.5)
    return personagem


# =============================================================================
# STATUS DO PERSONAGEM — Unidade 3: Função com parâmetro
# =============================================================================

def mostrar_status(personagem: dict):
    """
    Exibe os atributos completos do personagem no terminal.
    
    Parâmetros:
        personagem (dict): Dicionário com os dados do personagem.
    """
    titulo(f"STATUS — {personagem['nome']}")

    # Barra de vida visual
    proporcao_vida = personagem['vida'] / personagem['vida_max']  # float
    blocos = math.floor(proporcao_vida * 20)                      # math — U1
    barra_vida = ("█" * blocos) + ("░" * (20 - blocos))

    # Barra de mana visual
    proporcao_mana = personagem['mana'] / personagem['mana_max']  # float
    blocos_mana = math.floor(proporcao_mana * 20)
    barra_mana = ("█" * blocos_mana) + ("░" * (20 - blocos_mana))

    print(f"  {personagem['simbolo']} {COR_AMARELO}{personagem['nome']}{COR_RESET} "
          f"— {personagem['classe']} | Nível {personagem['nivel']}")
    print()
    print(f"  ❤  Vida : {COR_VERMELHO}{barra_vida}{COR_RESET} "
          f"{personagem['vida']}/{personagem['vida_max']}")
    print(f"  💧 Mana : {COR_AZUL}{barra_mana}{COR_RESET} "
          f"{personagem['mana']}/{personagem['mana_max']}")
    print()
    print(f"  ⚔  Ataque  : {COR_VERMELHO}{personagem['ataque']}{COR_RESET}")
    print(f"  🛡  Defesa  : {COR_CIANO}{personagem['defesa']}{COR_RESET}")

    # Exibe chance crítica formatada como % — float → str
    critica_pct = int(personagem['chance_critica'] * 100)
    print(f"  🎯 Crítico : {COR_AMARELO}{critica_pct}%{COR_RESET}")

    print(f"  ✨ XP      : {personagem['xp']} / "
          f"{XP_POR_NIVEL.get(personagem['nivel'] + 1, 9999)}")
    print(f"  💰 Moedas  : {COR_AMARELO}{personagem['moedas']}{COR_RESET}")

    # Equipamentos
    arma = personagem['arma_equipada'] if personagem['arma_equipada'] else "Nenhuma"
    armadura = personagem['armadura_equipada'] if personagem['armadura_equipada'] else "Nenhuma"
    print(f"  🗡  Arma    : {arma}")
    print(f"  🥋 Armadura: {armadura}")
    print(f"  💥 Habilidade: {personagem['habilidade']}")
    limpar_linha()


# =============================================================================
# INVENTÁRIO — Unidade 3: Lista e funções de inventário
# =============================================================================

def mostrar_inventario(inventario: list):
    """
    Exibe todos os itens do inventário do jogador.
    
    Parâmetros:
        inventario (list): Lista de strings com nomes dos itens.
    """
    titulo("INVENTÁRIO")
    if not inventario:  # U2: if — lista vazia
        print("  O inventário está vazio.")
    else:
        # U2: for — percorre todos os itens da lista
        for i, item_nome in enumerate(inventario, start=1):
            item = CATALOGO_ITENS.get(item_nome, {})
            raridade = item.get("raridade", "Comum")
            cor = cor_raridade(raridade)
            print(f"  [{i}] {cor}{item_nome}{COR_RESET} — {raridade} — {item.get('descricao','')}")
    limpar_linha()


def usar_item(personagem: dict, inventario: list) -> bool:
    """
    Permite ao jogador usar um item do inventário.
    
    Parâmetros:
        personagem (dict): Dados do personagem.
        inventario (list): Lista de itens disponíveis.
    
    Retorna:
        bool: True se item foi usado, False caso contrário.
    """
    mostrar_inventario(inventario)

    if not inventario:
        pausar(1)
        return False

    print("  [0] Cancelar")
    opcao = entrada_inteira(
        COR_CIANO + "  Usar item número: " + COR_RESET,
        minimo=0, maximo=len(inventario)
    )

    if opcao == 0:
        return False

    item_nome = inventario[opcao - 1]  # Acessa item pelo índice — U3: Lista
    item = CATALOGO_ITENS.get(item_nome, {})
    tipo = item.get("tipo", "")

    # U2: if/elif/else — decide ação conforme tipo do item
    if tipo == "pocao":
        cura = item["cura"]  # int
        personagem["vida"] = min(personagem["vida"] + cura, personagem["vida_max"])
        print(COR_VERDE + f"  ✔ Usou {item_nome}. +{cura} vida!" + COR_RESET)
        inventario.pop(opcao - 1)   # Remove da lista — U3: Lista
        pausar(1)
        return True

    elif tipo == "mana":
        mana_rec = item["mana"]  # int
        personagem["mana"] = min(personagem["mana"] + mana_rec, personagem["mana_max"])
        print(COR_AZUL + f"  ✔ Usou {item_nome}. +{mana_rec} mana!" + COR_RESET)
        inventario.pop(opcao - 1)
        pausar(1)
        return True

    elif tipo == "arma":
        # Desequipa arma anterior, se houver
        if personagem["arma_equipada"]:
            print(f"  Desequipou: {personagem['arma_equipada']}")
            personagem["ataque"] -= CATALOGO_ITENS[personagem["arma_equipada"]]["bonus_ataque"]
        personagem["arma_equipada"] = item_nome
        personagem["ataque"] += item["bonus_ataque"]
        print(COR_VERDE + f"  ✔ Equipou {item_nome}. +{item['bonus_ataque']} ataque!" + COR_RESET)
        inventario.pop(opcao - 1)
        pausar(1)
        return True

    elif tipo == "armadura":
        if personagem["armadura_equipada"]:
            print(f"  Desequipou: {personagem['armadura_equipada']}")
            personagem["defesa"] -= CATALOGO_ITENS[personagem["armadura_equipada"]]["bonus_defesa"]
        personagem["armadura_equipada"] = item_nome
        personagem["defesa"] += item["bonus_defesa"]
        print(COR_VERDE + f"  ✔ Equipou {item_nome}. +{item['bonus_defesa']} defesa!" + COR_RESET)
        inventario.pop(opcao - 1)
        pausar(1)
        return True

    elif tipo == "especial":
        personagem["ataque"] += item.get("bonus_ataque", 0)
        personagem["defesa"] += item.get("bonus_defesa", 0)
        print(COR_MAGENTA + f"  ✔ Usou {item_nome}! "
              f"+{item.get('bonus_ataque',0)} ATQ, +{item.get('bonus_defesa',0)} DEF!" + COR_RESET)
        inventario.pop(opcao - 1)
        pausar(1)
        return True

    else:
        print(COR_VERMELHO + "  Não é possível usar este item aqui." + COR_RESET)
        pausar(1)
        return False


# =============================================================================
# SISTEMA DE NÍVEIS — Unidade 3: Função com lógica de progressão
# =============================================================================

def verificar_nivel(personagem: dict, historico: list):
    """
    Verifica se o personagem subiu de nível com base no XP atual.
    Usa a estrutura de PILHA (historico) para registrar o evento.
    
    Parâmetros:
        personagem (dict): Dados do personagem.
        historico  (list): Pilha de histórico de ações (U3: Pilha).
    """
    nivel_atual = personagem["nivel"]  # int
    proximo_nivel = nivel_atual + 1

    if proximo_nivel > 10:
        return  # Nível máximo atingido

    xp_necessario = XP_POR_NIVEL.get(proximo_nivel, 9999)

    # U2: while — sobe quantos níveis o XP permitir
    while personagem["xp"] >= xp_necessario and personagem["nivel"] < 10:
        personagem["nivel"] += 1
        novo_nivel = personagem["nivel"]

        # Aumenta atributos ao subir de nível
        personagem["vida_max"] += 15
        personagem["vida"]      = personagem["vida_max"]  # Cura completa
        personagem["mana_max"] += 10
        personagem["mana"]      = personagem["mana_max"]
        personagem["ataque"]   += 3
        personagem["defesa"]   += 2
        personagem["chance_critica"] = min(
            personagem["chance_critica"] + 0.02, 0.60   # float, máx 60%
        )

        print()
        print(COR_AMARELO + f"  ★ LEVEL UP! Agora você é nível {novo_nivel}! ★" + COR_RESET)
        print(COR_VERDE + "  +15 Vida Máx | +10 Mana Máx | +3 Ataque | +2 Defesa | +2% Crítico" + COR_RESET)

        # PILHA: empilha evento de level up no histórico — U3: Pilha
        # A pilha registra as últimas ações; pop() remove do topo (LIFO)
        historico.append(f"[Nível {novo_nivel}] Level Up!")
        pausar(1.5)

        # Atualiza xp_necessario para o próximo nível
        xp_necessario = XP_POR_NIVEL.get(personagem["nivel"] + 1, 9999)


# =============================================================================
# SISTEMA DE MISSÕES — Unidade 3: Função com lista de dicionários
# =============================================================================

def atualizar_missoes(personagem: dict, missoes: list, evento: str, valor: int = 1):
    """
    Atualiza o progresso das missões ativas com base em um evento.
    
    Parâmetros:
        personagem (dict): Dados do personagem.
        missoes    (list): Lista de missões.
        evento     (str): Tipo de evento ocorrido.
        valor      (int): Quantidade associada ao evento.
    """
    # U2: for — percorre todas as missões
    for missao in missoes:
        if missao["concluida"]:   # bool — U2: if
            continue

        # Verifica se o evento corresponde ao objetivo da missão
        objetivo = missao["objetivo"]
        correspondeu = False

        # U2: if/elif — verifica tipo de objetivo
        if objetivo == "matar" and evento == "matar":
            missao["progresso"] += valor
            correspondeu = True
        elif objetivo == "matar_goblin" and evento == "matar_goblin":
            missao["progresso"] += valor
            correspondeu = True
        elif objetivo == "matar_chefe" and evento == "matar_chefe":
            missao["progresso"] += valor
            correspondeu = True
        elif objetivo == "moedas" and evento == "moedas":
            missao["progresso"] = personagem["moedas"]
            correspondeu = True
        elif objetivo == "nivel" and evento == "nivel":
            missao["progresso"] = personagem["nivel"]
            correspondeu = True

        # Verifica se a missão foi concluída
        if correspondeu and missao["progresso"] >= missao["quantidade"]:
            missao["concluida"] = True  # bool
            print()
            print(COR_AMARELO + f"  ✅ MISSÃO CONCLUÍDA: {missao['titulo']}!" + COR_RESET)
            print(f"  Recompensa: +{missao['recompensa_xp']} XP, "
                  f"+{missao['recompensa_moedas']} moedas")
            personagem["xp"]     += missao["recompensa_xp"]
            personagem["moedas"] += missao["recompensa_moedas"]
            pausar(1.5)


def mostrar_missoes(missoes: list):
    """
    Exibe todas as missões e seus status.
    
    Parâmetros:
        missoes (list): Lista de missões.
    """
    titulo("MISSÕES")
    # U2: for — itera sobre cada missão
    for missao in missoes:
        if missao["concluida"]:  # bool
            status = COR_VERDE + "✅ CONCLUÍDA" + COR_RESET
        else:
            status = COR_AMARELO + f"{missao['progresso']}/{missao['quantidade']}" + COR_RESET

        print(f"  [{missao['id']}] {missao['titulo']}")
        print(f"      {missao['descricao']} — {status}")
        print(f"      Recompensa: {missao['recompensa_xp']} XP, "
              f"{missao['recompensa_moedas']} moedas")
        print()
    limpar_linha()


# =============================================================================
# COMBATE — Unidade 3: Função principal de combate por turnos
# Unidade 3: FILA de turnos implementada com lista
# =============================================================================

def iniciar_combate(personagem: dict, inventario: list, missoes: list,
                    historico: list, inimigo_dados: dict = None) -> bool:
    """
    Executa um combate por turnos entre o jogador e um inimigo.
    
    Implementa FILA de turnos: o jogador e o inimigo são adicionados
    a uma fila (lista). A cada rodada, o primeiro da fila age e vai
    para o final. Isso representa a ordem de turno (FIFO — First In, First Out).
    
    Parâmetros:
        personagem    (dict): Dados do personagem.
        inventario    (list): Inventário do personagem.
        missoes       (list): Lista de missões ativas.
        historico     (list): Pilha de histórico de ações.
        inimigo_dados (dict): Se None, sorteia inimigo aleatório.
    
    Retorna:
        bool: True se o jogador venceu, False se foi derrotado.
    """
    # Sorteia inimigo se não foi especificado
    if inimigo_dados is None:
        inimigo_dados = random.choice(INIMIGOS_NORMAIS)  # random — U1

    # Cria uma cópia do inimigo para não alterar o original
    inimigo = inimigo_dados.copy()
    inimigo["vida_atual"] = inimigo["vida"]  # int

    eh_chefe = inimigo.get("chefe", False)  # bool

    titulo("⚔ COMBATE INICIADO!")
    if eh_chefe:
        print(COR_MAGENTA + f"  ☠ CHEFE: {inimigo['nome']} surge diante de você!" + COR_RESET)
    else:
        print(f"  Um(a) {COR_VERMELHO}{inimigo['nome']}{COR_RESET} aparece!")

    print(f"  Vida: {inimigo['vida']} | Ataque: {inimigo['ataque']} | Defesa: {inimigo['defesa']}")
    pausar(1)

    # -------------------------------------------------------------------------
    # FILA DE TURNOS — U3: Estrutura de Fila (FIFO)
    # A fila começa com [jogador, inimigo]. A cada iteração, o primeiro
    # elemento age e é movido para o final da fila com append() + pop(0).
    # Isso garante alternância justa de turnos.
    # -------------------------------------------------------------------------
    fila_turnos = ["jogador", "inimigo"]  # list como fila — U3

    rodada = 1  # int — contador de rodadas
    vencedor = None

    # U2: while — loop do combate até alguém morrer
    while personagem["vivo"] and inimigo["vida_atual"] > 0:
        limpar_linha()
        print(f"  Rodada {rodada}")
        print(f"  Você: {personagem['vida']}/{personagem['vida_max']} HP  "
              f"| {inimigo['nome']}: {inimigo['vida_atual']}/{inimigo['vida']} HP")
        limpar_linha()

        # Obtém quem age agora (início da fila)
        turno_atual = fila_turnos.pop(0)    # Remove da frente da fila — FIFO
        fila_turnos.append(turno_atual)     # Recoloca no final da fila

        # ---- TURNO DO JOGADOR ----
        if turno_atual == "jogador":
            print(COR_CIANO + "  Sua vez! Escolha uma ação:" + COR_RESET)
            print("  [1] Atacar")
            print("  [2] Habilidade especial")
            print("  [3] Usar item")
            print("  [4] Fugir")
            print()

            acao = entrada_inteira(
                COR_CIANO + "  > " + COR_RESET,
                minimo=1, maximo=4
            )

            # U2: if/elif/else — decide ação do jogador
            if acao == 1:
                # Ataque normal
                dano_base = random.randint(
                    personagem["ataque"] - 3,
                    personagem["ataque"] + 5
                )  # random — U1

                # Verifica acerto crítico — float (chance_critica)
                eh_critico: bool = random.random() < personagem["chance_critica"]
                if eh_critico:
                    dano_base = int(dano_base * 1.8)  # int() — U1
                    print(COR_AMARELO + "  💥 CRÍTICO!" + COR_RESET)

                dano_final = max(1, dano_base - inimigo["defesa"])  # int, mínimo 1
                inimigo["vida_atual"] -= dano_final

                descricao = "crítico" if eh_critico else "dano"
                print(f"  Você atacou! {descricao}: {COR_VERMELHO}{dano_final}{COR_RESET}")

                # PILHA: registra ação no histórico — U3: Pilha (append = push)
                historico.append(f"Você atacou {inimigo['nome']} por {dano_final}")

            elif acao == 2:
                # Habilidade especial — consome mana
                custo_mana = 20  # int
                if personagem["mana"] >= custo_mana:
                    personagem["mana"] -= custo_mana
                    habilidade = personagem["habilidade"]

                    # Dano especial — multiplicador float
                    dano_habilidade = int(personagem["ataque"] * 1.5)
                    dano_habilidade = max(1, dano_habilidade - inimigo["defesa"])
                    inimigo["vida_atual"] -= dano_habilidade

                    print(COR_MAGENTA + f"  ✨ {habilidade}! "
                          f"Dano: {dano_habilidade} (-{custo_mana} mana)" + COR_RESET)
                    historico.append(f"Usou {habilidade} em {inimigo['nome']}: {dano_habilidade}")
                else:
                    print(COR_VERMELHO + "  Mana insuficiente! Ataque normal." + COR_RESET)
                    dano = max(1, personagem["ataque"] - inimigo["defesa"])
                    inimigo["vida_atual"] -= dano
                    print(f"  Dano: {COR_VERMELHO}{dano}{COR_RESET}")

            elif acao == 3:
                # Usa item — chama função de inventário
                usou = usar_item(personagem, inventario)
                if not usou:
                    print("  Turno perdido.")
                pausar(0.5)
                rodada += 1
                continue  # Pula turno do inimigo para esse ciclo

            elif acao == 4:
                # Tentativa de fuga — 40% de chance
                if random.random() < 0.40:  # float — random()
                    print(COR_AMARELO + "  Você fugiu com sucesso!" + COR_RESET)
                    historico.append(f"Fugiu do combate com {inimigo['nome']}")
                    pausar(1)
                    return False  # Derrota por fuga
                else:
                    print(COR_VERMELHO + "  Não conseguiu fugir!" + COR_RESET)

        # ---- TURNO DO INIMIGO ----
        elif turno_atual == "inimigo" and inimigo["vida_atual"] > 0:
            # Chefe usa habilidade especial com 30% de chance
            if eh_chefe and random.random() < 0.30:  # float
                dano_inimigo = int(inimigo["ataque"] * 1.6)  # int()
                print(COR_MAGENTA + f"  ☠ {inimigo['nome']} usou "
                      f"{inimigo['habilidade']}!" + COR_RESET)
            else:
                dano_inimigo = random.randint(
                    inimigo["ataque"] - 2,
                    inimigo["ataque"] + 4
                )  # random

            dano_recebido = max(1, dano_inimigo - personagem["defesa"])
            personagem["vida"] -= dano_recebido

            print(f"  {inimigo['nome']} atacou você! "
                  f"Dano: {COR_VERMELHO}{dano_recebido}{COR_RESET}")

            # Verifica derrota do jogador
            if personagem["vida"] <= 0:
                personagem["vida"]  = 0
                personagem["vivo"]  = False  # bool

        rodada += 1
        pausar(0.8)

    # ---- RESULTADO DO COMBATE ----
    limpar_linha()
    if personagem["vivo"] and inimigo["vida_atual"] <= 0:
        # Vitória
        print(COR_VERDE + f"  ✔ Você derrotou {inimigo['nome']}!" + COR_RESET)
        xp_ganho     = inimigo["xp"]      # int
        moedas_ganho = random.randint(    # random
            inimigo["moedas"] - 5, inimigo["moedas"] + 10
        )
        moedas_ganho = max(0, moedas_ganho)

        print(f"  +{xp_ganho} XP | +{moedas_ganho} moedas")
        personagem["xp"]     += xp_ganho
        personagem["moedas"] += moedas_ganho
        personagem["kills"]  += 1

        # PILHA: empilha resultado no histórico — U3: Pilha
        historico.append(f"Derrotou {inimigo['nome']} (+{xp_ganho} XP)")

        # Chance de item cair — 35% de chance
        if random.random() < 0.35:  # float
            item_sorteado = random.choice(list(CATALOGO_ITENS.keys()))
            inventario.append(item_sorteado)  # U3: Lista — adiciona item
            item_info = CATALOGO_ITENS[item_sorteado]
            cor = cor_raridade(item_info["raridade"])
            print(f"  🎁 Item obtido: {cor}{item_sorteado}{COR_RESET} "
                  f"({item_info['raridade']})")

        # Atualiza missões
        atualizar_missoes(personagem, missoes, "matar")
        if inimigo["nome"] == "Goblin":
            personagem["kills_goblin"] += 1
            atualizar_missoes(personagem, missoes, "matar_goblin")
        if eh_chefe:
            personagem["kills_chefe"] += 1
            atualizar_missoes(personagem, missoes, "matar_chefe")

        atualizar_missoes(personagem, missoes, "moedas")
        atualizar_missoes(personagem, missoes, "nivel", personagem["nivel"])

        # Verifica subida de nível
        verificar_nivel(personagem, historico)
        atualizar_missoes(personagem, missoes, "nivel", personagem["nivel"])

        pausar(1.5)
        return True  # bool — vitória

    else:
        # Derrota
        print(COR_VERMELHO + "  ☠ Você foi derrotado..." + COR_RESET)
        pausar(2)
        return False  # bool — derrota


# =============================================================================
# EXPLORAR O MAPA — Unidade 2: Eventos aleatórios com random
# =============================================================================

def explorar_mapa(personagem: dict, inventario: list, missoes: list,
                  historico: list) -> bool:
    """
    Explora o mapa do mundo e gera eventos aleatórios.
    Pode encontrar inimigos, itens, armadilhas ou tesouros.
    
    Parâmetros:
        personagem (dict): Dados do personagem.
        inventario (list): Inventário do jogador.
        missoes    (list): Lista de missões.
        historico  (list): Pilha de histórico de ações.
    
    Retorna:
        bool: False se o jogador morreu, True caso contrário.
    """
    titulo("🗺  EXPLORAR O MAPA")

    # Lista de regiões disponíveis
    regioes = [
        "Floresta Sombria",
        "Cavernas do Norte",
        "Pântano Amaldiçoado",
        "Ruínas Antigas",
        "Montanhas do Doom",
    ]  # list — U3

    # U2: for — exibe as regiões disponíveis
    for i, regiao in enumerate(regioes, start=1):
        print(f"  [{i}] {regiao}")
    print("  [0] Voltar")
    print()

    opcao = entrada_inteira(
        COR_CIANO + "  Escolha uma região: " + COR_RESET,
        minimo=0, maximo=len(regioes)
    )

    if opcao == 0:
        return True

    regiao_escolhida = regioes[opcao - 1]  # str — acessa lista por índice
    print(f"\n  Você parte para {COR_CIANO}{regiao_escolhida}{COR_RESET}...")
    pausar(1.5)

    # Sorteia um evento aleatório — random — U1
    chance = random.random()  # float entre 0.0 e 1.0

    # U2: if/elif/else — eventos com probabilidades diferentes
    if chance < 0.45:
        # 45%: encontra inimigo normal
        print(f"  Você encontrou um inimigo em {regiao_escolhida}!")
        pausar(0.5)
        venceu = iniciar_combate(personagem, inventario, missoes, historico)
        if not venceu and not personagem["vivo"]:
            return False  # Jogador morreu

    elif chance < 0.60:
        # 15%: encontra chefe
        print(COR_MAGENTA + f"  Uma presença maligna emana de {regiao_escolhida}..." + COR_RESET)
        pausar(1)
        chefe = random.choice(CHEFES)
        venceu = iniciar_combate(personagem, inventario, missoes, historico,
                                 inimigo_dados=chefe)
        if not venceu and not personagem["vivo"]:
            return False

    elif chance < 0.75:
        # 15%: encontra tesouro
        item_sorteado = random.choice(list(CATALOGO_ITENS.keys()))
        inventario.append(item_sorteado)  # U3: Lista
        item_info = CATALOGO_ITENS[item_sorteado]
        cor = cor_raridade(item_info["raridade"])
        print(COR_AMARELO + f"  🎁 Você encontrou um baú com "
              f"{cor}{item_sorteado}{COR_RESET}!" + COR_RESET)
        historico.append(f"Achou tesouro: {item_sorteado}")
        pausar(1.5)

    elif chance < 0.85:
        # 10%: armadilha
        dano_armadilha = random.randint(10, 25)  # int — random.randint
        personagem["vida"] -= dano_armadilha
        personagem["vida"]  = max(0, personagem["vida"])
        print(COR_VERMELHO + f"  ⚠ Armadilha! -{dano_armadilha} vida!" + COR_RESET)
        historico.append(f"Caiu em armadilha: -{dano_armadilha} vida")
        if personagem["vida"] <= 0:
            personagem["vivo"] = False
            return False

    elif chance < 0.93:
        # 8%: encontra poção
        pocao = "Poção Pequena"
        inventario.append(pocao)
        print(COR_VERDE + f"  🧪 Você encontrou uma {pocao} no caminho!" + COR_RESET)
        historico.append(f"Achou {pocao}")
        pausar(1.5)

    else:
        # 7%: nada acontece
        print("  Você explorou a região e não encontrou nada de especial.")
        pausar(1)

    return True


# =============================================================================
# LOJA DE ITENS — Funcionalidade Extra
# =============================================================================

def loja(personagem: dict, inventario: list):
    """
    Permite ao jogador comprar itens com moedas de ouro.
    
    Parâmetros:
        personagem (dict): Dados do personagem.
        inventario (list): Inventário do jogador.
    """
    while True:  # U2: while — fica na loja até o jogador sair
        titulo("🏪 LOJA DO FERREIRO")
        print(f"  Suas moedas: {COR_AMARELO}{personagem['moedas']} 💰{COR_RESET}")
        print()

        # U3: Lista de itens da loja para exibição ordenada
        itens_loja = list(CATALOGO_ITENS.keys())

        # U2: for — percorre todos os itens para exibição
        for i, nome_item in enumerate(itens_loja, start=1):
            item = CATALOGO_ITENS[nome_item]
            cor  = cor_raridade(item["raridade"])
            print(f"  [{i:2}] {cor}{nome_item:<20}{COR_RESET} "
                  f"— {COR_AMARELO}{item['preco']:>4} 💰{COR_RESET} "
                  f"— {item['descricao']}")

        print(f"\n  [0] Sair da loja")
        print()

        opcao = entrada_inteira(
            COR_CIANO + "  Comprar item número: " + COR_RESET,
            minimo=0, maximo=len(itens_loja)
        )

        if opcao == 0:
            break

        item_nome  = itens_loja[opcao - 1]
        item       = CATALOGO_ITENS[item_nome]
        preco: int = item["preco"]

        # U2: if/else — verifica se tem moedas suficientes
        if personagem["moedas"] >= preco:
            personagem["moedas"] -= preco
            inventario.append(item_nome)      # U3: Lista — adiciona ao inventário
            print(COR_VERDE + f"  ✔ Comprou {item_nome} por {preco} moedas!" + COR_RESET)
        else:
            print(COR_VERMELHO + "  Moedas insuficientes!" + COR_RESET)

        pausar(1)


# =============================================================================
# HISTÓRICO — Unidade 3: Exibição da Pilha
# =============================================================================

def mostrar_historico(historico: list):
    """
    Exibe as últimas ações registradas na pilha de histórico.
    
    A pilha funciona como LIFO (Last In, First Out):
    - append() adiciona ao topo (push)
    - historico[-1] acessa o topo sem remover (peek)
    - pop() remove do topo (pop)
    
    Exibimos as últimas 10 ações sem destruir a pilha.
    
    Parâmetros:
        historico (list): Pilha de histórico de ações.
    """
    titulo("📜 HISTÓRICO DE AÇÕES (PILHA — LIFO)")
    print("  Últimas ações registradas (mais recente primeiro):\n")

    # Percorre os últimos 10 elementos da pilha sem modificá-la
    ultimas = historico[-10:] if len(historico) > 10 else historico
    for i, acao in enumerate(reversed(ultimas), start=1):  # reversed = topo primeiro
        print(f"  {i:2}. {acao}")

    if not historico:
        print("  Nenhuma ação registrada ainda.")

    limpar_linha()
    input(COR_CIANO + "  Pressione ENTER para continuar..." + COR_RESET)


# =============================================================================
# SALVAR / CARREGAR JOGO — Funcionalidade Extra: arquivo .json
# =============================================================================

def _nome_arquivo_save(nome_personagem: str) -> str:
    """Retorna o caminho do arquivo de save para um personagem."""
    nome_limpo = "".join(c for c in nome_personagem.lower() if c.isalnum() or c == "_")
    return f"save_{nome_limpo}.json"


def carregar_jogo(nome_personagem: str):
    """
    Carrega o progresso salvo de um arquivo JSON.
    Restaura personagem, inventario e missoes exatamente como foram salvos.

    Parâmetros:
        nome_personagem (str): Nome do personagem cujo save sera carregado.

    Retorna:
        tuple (personagem, inventario, missoes) se carregado com sucesso, ou None.
    """
    nome_arquivo = _nome_arquivo_save(nome_personagem)

    if not os.path.exists(nome_arquivo):
        print(COR_VERMELHO + f"  Nenhum save encontrado para '{nome_personagem}'." + COR_RESET)
        pausar(1.5)
        return None

    try:
        with open(nome_arquivo, "r", encoding="utf-8") as f:
            dados = json.load(f)

        personagem = dados["personagem"]
        inventario = dados["inventario"]
        missoes    = dados["missoes"]
        data_save  = dados.get("data_save", "desconhecida")

        print(COR_VERDE + f"  Save carregado! (salvo em: {data_save})" + COR_RESET)
        print(f"  {personagem['nome']} — {personagem['classe']} "
              f"Nivel {personagem['nivel']} | "
              f"Vida: {personagem['vida']}/{personagem['vida_max']} | "
              f"Moedas: {personagem['moedas']}")
        pausar(2)
        return personagem, inventario, missoes

    except (json.JSONDecodeError, KeyError) as e:
        print(COR_VERMELHO + f"  Arquivo de save corrompido: {e}" + COR_RESET)
        pausar(1.5)
        return None


def listar_saves() -> list:
    """
    Procura arquivos save_*.json na pasta atual.

    Retorna:
        list: Nomes dos personagens com save disponivel.
    """
    saves = []
    for arquivo in os.listdir("."):
        if arquivo.startswith("save_") and arquivo.endswith(".json"):
            saves.append(arquivo[5:-5])  # remove "save_" e ".json"
    return saves


def salvar_jogo(personagem: dict, inventario: list, missoes: list):
    """
    Salva o progresso completo do jogo em um arquivo JSON.
    O formato JSON permite recarregar todos os dados fielmente.

    Parâmetros:
        personagem (dict): Dados do personagem.
        inventario (list): Inventario do jogador.
        missoes    (list): Lista de missoes.
    """
    nome_arquivo = _nome_arquivo_save(personagem["nome"])
    agora = datetime.datetime.now()
    data_formatada = agora.strftime("%d/%m/%Y %H:%M:%S")

    dados_save = {
        "versao":     "1.0",
        "data_save":  data_formatada,
        "personagem": personagem,
        "inventario": inventario,
        "missoes":    missoes,
    }

    try:
        with open(nome_arquivo, "w", encoding="utf-8") as f:
            json.dump(dados_save, f, ensure_ascii=False, indent=2)

        print(COR_VERDE + f"  Jogo salvo em '{nome_arquivo}'!" + COR_RESET)
        print(f"  Data do save: {data_formatada}")

    except IOError as e:
        print(COR_VERMELHO + f"  Erro ao salvar: {e}" + COR_RESET)

    pausar(1)


# =============================================================================
# MENU PRINCIPAL — Unidade 2: while + if/elif/else
# =============================================================================

def menu_principal(personagem: dict, inventario: list, missoes: list,
                   historico: list):
    """
    Loop principal do jogo. Exibe o menu e processa as escolhas do jogador.
    O jogo continua enquanto o personagem estiver vivo.
    
    Parâmetros:
        personagem (dict): Dados do personagem.
        inventario (list): Inventário do jogador.
        missoes    (list): Lista de missões ativas.
        historico  (list): Pilha de histórico de ações.
    """
    # U2: while — loop principal do jogo
    while personagem["vivo"]:  # bool — continua enquanto vivo
        titulo(f"RPG AVENTURA — {personagem['nome']} | Nível {personagem['nivel']}")
        print(f"  ❤  {personagem['vida']}/{personagem['vida_max']}  "
              f"| 💧 {personagem['mana']}/{personagem['mana_max']}  "
              f"| 💰 {personagem['moedas']}")
        print()
        print("  [1] 🗺  Explorar o Mapa")
        print("  [2] ⚔  Combate Rápido")
        print("  [3] 🎒 Inventário")
        print("  [4] 📋 Status do Personagem")
        print("  [5] 📜 Missões")
        print("  [6] 🏪 Loja de Itens")
        print("  [7] 📖 Histórico de Ações")
        print("  [8] 💾 Salvar Jogo")
        print("  [9] 🚪 Sair do Jogo")
        print()

        opcao = entrada_inteira(
            COR_CIANO + "  > " + COR_RESET,
            minimo=1, maximo=9
        )

        # U2: if/elif/else — processa a escolha do menu
        if opcao == 1:
            continuar = explorar_mapa(personagem, inventario, missoes, historico)
            if not continuar:
                break  # Jogador morreu

        elif opcao == 2:
            venceu = iniciar_combate(personagem, inventario, missoes, historico)
            if not personagem["vivo"]:
                break

        elif opcao == 3:
            titulo("🎒 INVENTÁRIO")
            mostrar_inventario(inventario)
            print("  [1] Usar item")
            print("  [0] Voltar")
            sub = entrada_inteira(COR_CIANO + "  > " + COR_RESET, minimo=0, maximo=1)
            if sub == 1:
                usar_item(personagem, inventario)

        elif opcao == 4:
            mostrar_status(personagem)
            input(COR_CIANO + "  Pressione ENTER para continuar..." + COR_RESET)

        elif opcao == 5:
            mostrar_missoes(missoes)
            input(COR_CIANO + "  Pressione ENTER para continuar..." + COR_RESET)

        elif opcao == 6:
            loja(personagem, inventario)

        elif opcao == 7:
            mostrar_historico(historico)

        elif opcao == 8:
            salvar_jogo(personagem, inventario, missoes)

        elif opcao == 9:
            # U2: if/else — confirmação de saída
            print()
            confirma = input(
                COR_AMARELO + "  Tem certeza que quer sair? (s/n): " + COR_RESET
            ).strip().lower()  # str — lower() normaliza entrada
            if confirma == "s":
                print(COR_CIANO + "\n  Até a próxima aventura, herói!" + COR_RESET)
                pausar(1)
                return  # Encerra o loop principal

    # ---- FIM DE JOGO ----
    if not personagem["vivo"]:
        titulo("☠ GAME OVER")
        print(COR_VERMELHO + f"  {personagem['nome']} foi derrotado..." + COR_RESET)
        print(f"  Nível atingido : {personagem['nivel']}")
        print(f"  Inimigos mortos: {personagem['kills']}")
        print(f"  XP acumulado   : {personagem['xp']}")
        pausar(2)


# =============================================================================
# TELA DE BOAS-VINDAS
# =============================================================================

def tela_abertura():
    """Exibe a tela de abertura e boas-vindas do jogo."""
    print(COR_AMARELO + """
  ╔═══════════════════════════════════════════════════╗
  ║        ⚔  RPG AVENTURA — MUNDO DOS REINOS  ⚔     ║
  ║                                                   ║
  ║     Um jogo de RPG medieval em modo texto         ║
  ║     com combates por turnos e exploração!         ║
  ╚═══════════════════════════════════════════════════╝
""" + COR_RESET)
    pausar(1)


# =============================================================================
# PONTO DE ENTRADA — Inicia automaticamente pelo menu principal (U4)
# =============================================================================

def menu_inicio() -> tuple:
    """
    Exibe o menu inicial com opcoes de novo jogo ou carregar save.
    Detecta automaticamente saves existentes na pasta.

    Retorna:
        tuple: (personagem, inventario, missoes, historico)
    """
    historico: list = []

    # Detecta saves existentes
    saves_encontrados = listar_saves()

    titulo("MENU INICIAL")
    print("  [1] Novo Jogo")

    # So mostra opcao de carregar se existir pelo menos um save
    if saves_encontrados:
        print("  [2] Carregar Jogo")
        opcao_max = 2
    else:
        opcao_max = 1

    print("  [0] Sair")
    print()

    opcao = entrada_inteira(
        COR_CIANO + "  > " + COR_RESET,
        minimo=0, maximo=opcao_max
    )

    if opcao == 0:
        print(COR_CIANO + "\n  Ate logo!\n" + COR_RESET)
        exit(0)

    # ---- CARREGAR JOGO ----
    if opcao == 2 and saves_encontrados:
        titulo("CARREGAR JOGO")
        print("  Saves encontrados:\n")
        for i, nome in enumerate(saves_encontrados, start=1):
            print(f"  [{i}] {nome}")
        print("  [0] Voltar")
        print()

        escolha = entrada_inteira(
            COR_CIANO + "  Escolha o save: " + COR_RESET,
            minimo=0, maximo=len(saves_encontrados)
        )

        if escolha == 0:
            # Volta para o menu inicial recursivamente
            return menu_inicio()

        nome_escolhido = saves_encontrados[escolha - 1]
        resultado = carregar_jogo(nome_escolhido)

        if resultado is not None:
            personagem, inventario, missoes = resultado
            return personagem, inventario, missoes, historico
        else:
            # Se falhou, cai para novo jogo
            print(COR_AMARELO + "  Iniciando novo jogo..." + COR_RESET)
            pausar(1)

    # ---- NOVO JOGO ----
    inventario: list = ["Pocao Pequena", "Pocao Pequena"]
    missoes:    list = [m.copy() for m in MISSOES_DISPONIVEIS]
    personagem: dict = criar_personagem()

    print()
    print(COR_CIANO + f"  Bem-vindo ao Mundo dos Reinos, {personagem['nome']}!" + COR_RESET)
    print(f"  Voce comeca com 2 Pocoes Pequenas e 50 moedas de ouro.")
    print(f"  Explore o mapa, complete missoes e torne-se lendario!")
    pausar(2)

    return personagem, inventario, missoes, historico


def main():
    """
    Funcao principal. Ponto de entrada do programa.
    Exibe menu de inicio (novo jogo / carregar), depois entra no loop principal.
    """
    tela_abertura()

    personagem, inventario, missoes, historico = menu_inicio()

    menu_principal(personagem, inventario, missoes, historico)

    print(COR_AMARELO + "\n  Obrigado por jogar RPG Aventura!" + COR_RESET)
    print(COR_CIANO   + "  Projeto Academico — Introducao a Programacao\n" + COR_RESET)


# Garante que o jogo só inicie quando executado diretamente
if __name__ == "__main__":
    main()





    
