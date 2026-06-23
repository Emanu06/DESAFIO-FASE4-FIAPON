import heapq


MODULOS_TUPLAS = (
    ("Habitação",              45.0, 5, 200, "Alta"),
    ("Centro de Controle",     30.0, 5, 100, "Muito Alta"),
    ("Armazenamento de Energia",10.0, 5, 500, "Média"),
    ("Agricultura",            25.0, 4, 300, "Baixa"),
    ("Laboratório Científico", 35.0, 3, 150, "Alta"),
    ("Comunicação",            20.0, 4,  80, "Muito Alta"),
    ("Suporte Médico",         40.0, 5, 120, "Alta"),
    ("Produção de Oxigênio",   50.0, 5, 250, "Média"),
)


modulos = {
    "Habitação": {
        "consumo_kw": 45.0,
        "prioridade": 5,
        "capacidade_kwh": 200,
        "comunicacao": "Alta",
        "status": "Ativo",
        "descricao": "Acomodação da tripulação e suporte básico à sobrevivência."
    },
    "Centro de Controle": {
        "consumo_kw": 30.0,
        "prioridade": 5,
        "capacidade_kwh": 100,
        "comunicacao": "Muito Alta",
        "status": "Ativo",
        "descricao": "Monitoramento e gerenciamento de todas as operações."
    },
    "Armazenamento de Energia": {
        "consumo_kw": 10.0,
        "prioridade": 5,
        "capacidade_kwh": 500,
        "comunicacao": "Média",
        "status": "Ativo",
        "descricao": "Armazena energia produzida pelos painéis solares da base."
    },
    "Agricultura": {
        "consumo_kw": 25.0,
        "prioridade": 4,
        "capacidade_kwh": 300,
        "comunicacao": "Baixa",
        "status": "Ativo",
        "descricao": "Produção de alimentos e suporte à sustentabilidade."
    },
    "Laboratório Científico": {
        "consumo_kw": 35.0,
        "prioridade": 3,
        "capacidade_kwh": 150,
        "comunicacao": "Alta",
        "status": "Ativo",
        "descricao": "Pesquisas e análises de materiais e condições marcianas."
    },
    "Comunicação": {
        "consumo_kw": 20.0,
        "prioridade": 4,
        "capacidade_kwh": 80,
        "comunicacao": "Muito Alta",
        "status": "Ativo",
        "descricao": "Troca de dados entre módulos e comunicação com a Terra."
    },
    "Suporte Médico": {
        "consumo_kw": 40.0,
        "prioridade": 5,
        "capacidade_kwh": 120,
        "comunicacao": "Alta",
        "status": "Ativo",
        "descricao": "Atendimento médico e monitoramento da saúde da tripulação."
    },
    "Produção de Oxigênio": {
        "consumo_kw": 50.0,
        "prioridade": 5,
        "capacidade_kwh": 250,
        "comunicacao": "Média",
        "status": "Ativo",
        "descricao": "Geração e distribuição de oxigênio para toda a base."
    },
}


lista_modulos = [
    "Habitação",
    "Centro de Controle",
    "Armazenamento de Energia",
    "Agricultura",
    "Laboratório Científico",
    "Comunicação",
    "Suporte Médico",
    "Produção de Oxigênio",
]


N = len(lista_modulos)


grafo = {
    "Habitação":               [("Centro de Controle", 2), ("Suporte Médico", 3), ("Produção de Oxigênio", 4)],
    "Centro de Controle":      [("Habitação", 2), ("Comunicação", 1), ("Laboratório Científico", 3), ("Armazenamento de Energia", 5)],
    "Armazenamento de Energia":[("Centro de Controle", 5), ("Agricultura", 2), ("Suporte Médico", 4), ("Produção de Oxigênio", 3), ("Habitação", 6)],
    "Agricultura":             [("Armazenamento de Energia", 2), ("Laboratório Científico", 3)],
    "Laboratório Científico":  [("Centro de Controle", 3), ("Agricultura", 3), ("Comunicação", 2)],
    "Comunicação":             [("Centro de Controle", 1), ("Laboratório Científico", 2), ("Suporte Médico", 5)],
    "Suporte Médico":          [("Habitação", 3), ("Armazenamento de Energia", 4), ("Comunicação", 5)],
    "Produção de Oxigênio":    [("Habitação", 4), ("Armazenamento de Energia", 3)],
}


def criar_matriz_adjacencia():


    matriz = [[0] * N for _ in range(N)]
    for origem, vizinhos in grafo.items():
        i = lista_modulos.index(origem)
        for destino, peso in vizinhos:
            j = lista_modulos.index(destino)
            matriz[i][j] = peso
    return matriz


def exibir_rede():

    print("\n" + "=" * 60)
    print("       MAPA DA REDE - COLÔNIA AURORA SIGER")
    print("=" * 60)
    for modulo, vizinhos in grafo.items():
        print(f"\n  [{modulo}]")
        for destino, peso in vizinhos:
            print(f"      └─► {destino}  (custo: {peso})")
    print("\n" + "=" * 60)

def exibir_matriz():

    matriz = criar_matriz_adjacencia()
    print("\n" + "=" * 60)
    print("       MATRIZ DE ADJACÊNCIA")
    print("=" * 60)

    abrev = [m[:6] for m in lista_modulos]
    print("         " + "  ".join(f"{a:>6}" for a in abrev))
    for i, linha in enumerate(matriz):
        print(f"{lista_modulos[i][:8]:>8} " + "  ".join(f"{v:>6}" for v in linha))
    print()


def consultar_modulo():

    print("\n--- MÓDULOS DISPONÍVEIS ---")
    for i, nome in enumerate(lista_modulos, 1):
        print(f"  {i}. {nome}")
    escolha = input("\nDigite o número do módulo: ").strip()
    try:
        idx = int(escolha) - 1
        nome = lista_modulos[idx]
        dados = modulos[nome]
        print("\n" + "=" * 50)
        print(f"  MÓDULO: {nome}")
        print("=" * 50)
        print(f"  Descrição      : {dados['descricao']}")
        print(f"  Consumo (kW)   : {dados['consumo_kw']}")
        print(f"  Prioridade     : {dados['prioridade']} / 5")
        print(f"  Capacidade(kWh): {dados['capacidade_kwh']}")
        print(f"  Comunicação    : {dados['comunicacao']}")
        print(f"  Status         : {dados['status']}")
        print("\n  Conexões diretas:")
        for destino, peso in grafo[nome]:
            print(f"    → {destino}  (custo {peso})")
        print("=" * 50)
    except (ValueError, IndexError):
        print("  [ERRO] Opção inválida.")


def bfs(origem):

    visitados = []
    fila = [origem]
    visitado_set = {origem}

    print(f"\n  BFS a partir de '{origem}':")
    while fila:
        atual = fila.pop(0)
        visitados.append(atual)
        print(f"    → Visitando: {atual}")
        for vizinho, _ in grafo.get(atual, []):
            if vizinho not in visitado_set:
                visitado_set.add(vizinho)
                fila.append(vizinho)

    print(f"\n  Ordem de visita BFS: {' → '.join(visitados)}")
    return visitados


def dfs(origem, visitado_set=None, resultado=None, nivel=0):

    if visitado_set is None:
        visitado_set = set()
        resultado = []
        print(f"\n  DFS a partir de '{origem}':")

    visitado_set.add(origem)
    resultado.append(origem)
    indent = "    " + "  " * nivel
    print(f"{indent}→ Visitando: {origem}")

    for vizinho, _ in grafo.get(origem, []):
        if vizinho not in visitado_set:
            dfs(vizinho, visitado_set, resultado, nivel + 1)

    if nivel == 0:
        print(f"\n  Ordem de visita DFS: {' → '.join(resultado)}")
    return resultado


def dijkstra(origem, destino):



    distancias = {modulo: float('inf') for modulo in grafo}
    distancias[origem] = 0
    anteriores = {modulo: None for modulo in grafo}


    heap = [(0, origem)]

    while heap:
        custo_atual, atual = heapq.heappop(heap)


        if atual == destino:
            break


        if custo_atual > distancias[atual]:
            continue

        for vizinho, peso in grafo.get(atual, []):
            novo_custo = custo_atual + peso
            if novo_custo < distancias[vizinho]:
                distancias[vizinho] = novo_custo
                anteriores[vizinho] = atual
                heapq.heappush(heap, (novo_custo, vizinho))


    caminho = []
    atual = destino
    while atual is not None:
        caminho.insert(0, atual)
        atual = anteriores[atual]

    if distancias[destino] == float('inf'):
        print(f"\n  [!] Não há caminho entre '{origem}' e '{destino}'.")
        return [], float('inf')

    print(f"\n  Caminho mínimo: {' → '.join(caminho)}")
    print(f"  Custo total   : {distancias[destino]}")
    return caminho, distancias[destino]

def menu_dijkstra():

    print("\n--- MÓDULOS DISPONÍVEIS ---")
    for i, nome in enumerate(lista_modulos, 1):
        print(f"  {i}. {nome}")
    try:
        orig_idx = int(input("\nOrigem (número): ")) - 1
        dest_idx = int(input("Destino (número): ")) - 1
        origem = lista_modulos[orig_idx]
        destino = lista_modulos[dest_idx]
        print(f"\n  Calculando rota: {origem} → {destino}")
        dijkstra(origem, destino)
    except (ValueError, IndexError):
        print("  [ERRO] Seleção inválida.")

def menu_bfs():
    """Menu auxiliar para execução da BFS com seleção de origem."""
    print("\n--- MÓDULOS DISPONÍVEIS ---")
    for i, nome in enumerate(lista_modulos, 1):
        print(f"  {i}. {nome}")
    try:
        idx = int(input("\nOrigem da BFS (número): ")) - 1
        origem = lista_modulos[idx]
        bfs(origem)
    except (ValueError, IndexError):
        print("  [ERRO] Seleção inválida.")

def menu_dfs():
    """Menu auxiliar para execução da DFS com seleção de origem."""
    print("\n--- MÓDULOS DISPONÍVEIS ---")
    for i, nome in enumerate(lista_modulos, 1):
        print(f"  {i}. {nome}")
    try:
        idx = int(input("\nOrigem da DFS (número): ")) - 1
        origem = lista_modulos[idx]
        dfs(origem)
    except (ValueError, IndexError):
        print("  [ERRO] Seleção inválida.")


def simulacao_consumo():

    print("\n" + "=" * 60)
    print("  SIMULAÇÃO: CONSUMO ENERGÉTICO DA COLÔNIA")
    print("=" * 60)


    consumo_por_modulo = {nome: dados["consumo_kw"] for nome, dados in modulos.items()}
    consumo_total = sum(consumo_por_modulo.values())

    print("\n  Consumo por módulo (kW):")
    for nome, consumo in sorted(consumo_por_modulo.items(), key=lambda x: -x[1]):
        barra = "█" * int(consumo / 5)
        print(f"    {nome:<28}: {consumo:>5.1f} kW  {barra}")

    modulo_maior = max(consumo_por_modulo, key=consumo_por_modulo.get)
    print(f"\n  Consumo total atual   : {consumo_total:.1f} kW")
    print(f"  Módulo de maior consumo: {modulo_maior} ({consumo_por_modulo[modulo_maior]} kW)")


    r = 0.08
    print(f"\n  Projeção de crescimento (r = {r*100:.0f}% ao ano marciano):")
    print(f"  {'Período':<12} {'Consumo (kW)':>14}")
    print(f"  {'-'*30}")
    for t in range(0, 6):
        c_t = consumo_total * (1 + r) ** t
        print(f"  Ano {t:<8} {c_t:>14.1f} kW")

    print(f"\n  Capacidade total de armazenamento: "
          f"{sum(d['capacidade_kwh'] for d in modulos.values())} kWh")
    print("=" * 60)

def simulacao_falha():

    print("\n" + "=" * 60)
    print("  SIMULAÇÃO: FALHA DE MÓDULO")
    print("=" * 60)
    print("\n  Selecione o módulo que entrará em falha:")
    for i, nome in enumerate(lista_modulos, 1):
        print(f"  {i}. {nome}")
    try:
        idx = int(input("\n  Número do módulo em falha: ")) - 1
        modulo_falho = lista_modulos[idx]
    except (ValueError, IndexError):
        print("  [ERRO] Seleção inválida.")
        return


    grafo_sem_falha = {k: [(v, p) for v, p in vizinhos if v != modulo_falho]
                       for k, vizinhos in grafo.items() if k != modulo_falho}

    origem_teste = [m for m in lista_modulos if m != modulo_falho][0]
    visitados = set()
    fila = [origem_teste]
    visitados.add(origem_teste)
    while fila:
        atual = fila.pop(0)
        for viz, _ in grafo_sem_falha.get(atual, []):
            if viz not in visitados:
                visitados.add(viz)
                fila.append(viz)

    inacessiveis = [m for m in lista_modulos if m != modulo_falho and m not in visitados]

    print(f"\n  ⚠  Módulo em falha: {modulo_falho}")
    print(f"  Prioridade do módulo: {modulos[modulo_falho]['prioridade']} / 5")

    if inacessiveis:
        print(f"\n  ❌ Módulos INACESSÍVEIS após a falha:")
        for m in inacessiveis:
            print(f"     - {m}  (prioridade {modulos[m]['prioridade']})")
    else:
        print("\n  ✅ Todos os demais módulos permanecem conectados.")

    print("\n  Módulos ainda acessíveis:")
    for m in visitados:
        print(f"     ✓ {m}")
    print("=" * 60)

def simulacao_rota_energia():

    print("\n" + "=" * 60)
    print("  SIMULAÇÃO: DISTRIBUIÇÃO DE ENERGIA (PRIORIDADE MÁXIMA)")
    print("=" * 60)
    origem = "Armazenamento de Energia"
    criticos = [nome for nome, dados in modulos.items()
                if dados["prioridade"] == 5 and nome != origem]

    print(f"\n  Origem: {origem}")
    print(f"  Módulos críticos (prioridade 5): {len(criticos)} módulos\n")

    custo_total_rede = 0
    for destino in criticos:
        caminho, custo = dijkstra(origem, destino)
        custo_total_rede += custo

    print(f"\n  Custo total para abastecer todos os críticos: {custo_total_rede}")
    print("=" * 60)


def relatorio_esg():

    print("\n" + "=" * 60)
    print("  RELATÓRIO ESG - SUSTENTABILIDADE E GOVERNANÇA")
    print("  Colônia Aurora Siger")
    print("=" * 60)

    consumo_total = sum(d["consumo_kw"] for d in modulos.values())
    cap_total = sum(d["capacidade_kwh"] for d in modulos.values())
    eficiencia = (cap_total / (consumo_total * 24)) * 100


    ativos = [n for n, d in modulos.items() if d["status"] == "Ativo"]
    criticos = [n for n, d in modulos.items() if d["prioridade"] == 5]

    print(f"\n  [E] ENERGIA")
    print(f"    Consumo total     : {consumo_total:.1f} kW")
    print(f"    Capacidade total  : {cap_total} kWh")
    print(f"    Autonomia estimada: {cap_total/consumo_total:.1f} horas (sem geração)")
    print(f"    Índice cobertura  : {eficiencia:.1f}% do consumo diário armazenado")
    print(f"    Recomendação      : Ampliar painéis solares para cobrir 100% diário")

    print(f"\n  [S] SOCIAL / OPERACIONAL")
    print(f"    Módulos ativos    : {len(ativos)} / {N}")
    print(f"    Módulos críticos  : {len(criticos)} (prioridade máxima 5)")
    print(f"    Critérios críticos: Habitação, Controle, Energia, O2, Médico")
    print(f"    Recomendação      : Garantir redundância de conexões para módulos críticos")

    print(f"\n  [G] GOVERNANÇA")
    print(f"    Algoritmo de roteamento  : Dijkstra (menor custo energético)")
    print(f"    Monitoramento            : BFS/DFS para verificação de conectividade")
    print(f"    Critério de expansão     : Novos módulos devem ter ≥ 2 conexões")
    print(f"    Tomada de decisão        : Baseada em dados e modelos matemáticos")
    print(f"    Recomendação             : Auditar rotas a cada 30 dias marcianos")

    print("\n  ÍNDICE DE SUSTENTABILIDADE DA REDE:")

    score = sum(modulos[n]["capacidade_kwh"] * modulos[n]["prioridade"]
                for n in lista_modulos) / (consumo_total * 24)
    print(f"    Score ESG Aurora Siger: {score:.2f}  (meta: ≥ 2.0)")
    if score >= 2.0:
        print("    Status: ✅ SUSTENTÁVEL")
    else:
        print("    Status: ⚠  NECESSITA MELHORIAS")
    print("=" * 60)


def menu_principal():

    while True:
        print("\n" + "╔" + "═" * 50 + "╗")
        print("║     SIGIC - Aurora Siger - Menu Principal     ║")
        print("╠" + "═" * 50 + "╣")
        print("║  1. Visualizar rede da colônia                ║")
        print("║  2. Exibir matriz de adjacência               ║")
        print("║  3. Consultar módulo                          ║")
        print("║  4. Executar BFS (Busca em Largura)           ║")
        print("║  5. Executar DFS (Busca em Profundidade)      ║")
        print("║  6. Executar Dijkstra (Caminho Mínimo)        ║")
        print("║  7. Simulação: Consumo energético             ║")
        print("║  8. Simulação: Falha de módulo                ║")
        print("║  9. Simulação: Distribuição de energia        ║")
        print("║ 10. Relatório ESG (Sustentabilidade)          ║")
        print("║  0. Encerrar sistema                          ║")
        print("╚" + "═" * 50 + "╝")

        opcao = input("\n  Selecione uma opção: ").strip()

        if opcao == "1":
            exibir_rede()
        elif opcao == "2":
            exibir_matriz()
        elif opcao == "3":
            consultar_modulo()
        elif opcao == "4":
            menu_bfs()
        elif opcao == "5":
            menu_dfs()
        elif opcao == "6":
            menu_dijkstra()
        elif opcao == "7":
            simulacao_consumo()
        elif opcao == "8":
            simulacao_falha()
        elif opcao == "9":
            simulacao_rota_energia()
        elif opcao == "10":
            relatorio_esg()
        elif opcao == "0":
            print("\n  Sistema SIGIC encerrado. Até logo, colonizador!")
            break
        else:
            print("\n  [!] Opção inválida. Tente novamente.")


if __name__ == "__main__":
    print("\n  Inicializando SIGIC - Aurora Siger...")
    print(f"  {N} módulos carregados. Rede operacional.")
    menu_principal()
