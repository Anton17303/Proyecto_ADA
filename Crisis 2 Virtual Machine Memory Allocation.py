def knapsack_01(W, weights, values):
    """
    Knapsack 0/1 - Programacion Dinamica tabular.
    Retorna (valor_optimo, lista_de_VMs_seleccionadas).
    Complejidad: Tiempo O(n*W), Espacio O(n*W).
    """
    n = len(weights)
    # Tabla DP de (n+1) x (W+1)
    dp = [[0] * (W + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        wi, vi = weights[i-1], values[i-1]
        for c in range(W + 1):
            if wi > c:
                dp[i][c] = dp[i-1][c]           # VM i no cabe
            else:
                dp[i][c] = max(
                    dp[i-1][c],                  # excluir VM i
                    vi + dp[i-1][c - wi]         # incluir VM i
                )

    # Reconstruccion de la solucion
    selected, c = [], W
    for i in range(n, 0, -1):
        if dp[i][c] != dp[i-1][c]:              # VM i fue incluida
            selected.append(i)
            c -= weights[i-1]
    selected.reverse()

    return dp[n][W], selected


# --- Verificacion con el contraejemplo de Seccion 1 ---
W       = 10
weights = [1, 5, 5]       # VM1, VM2, VM3
values  = [6, 10, 10]

opt_val, opt_vms = knapsack_01(W, weights, values)
print(f"Valor optimo : {opt_val}")   # Esperado: 20
print(f"VMs elegidas : {opt_vms}")   # Esperado: [2, 3]

# --- Caso de uso: lote de 5 VMs ---
W2       = 15
weights2 = [2, 3, 4, 5, 9]
values2  = [3, 4, 5, 8, 10]
v2, sel2 = knapsack_01(W2, weights2, values2)
print(f"Caso 2 | Valor: {v2}, VMs: {sel2}")
