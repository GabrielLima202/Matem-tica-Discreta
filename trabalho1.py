
print("=" * 50)
print("       FUNCAO INVERSA E COMPOSICAO")
print("=" * 50)

# Cadastro da funcao f
print("\n--- CADASTRO DA FUNCAO F ---")

f = {}

n = int(input("Quantidade de elementos de f: "))

for i in range(n):
    print("\nElemento", i + 1)
    x = input("Entrada: ")
    y = input("Saida: ")

    if x in f:
        print("Entrada repetida! Valor atualizado.")

    f[x] = y

# Cadastro da funcao g
print("\n--- CADASTRO DA FUNCAO G ---")

g = {}

n = int(input("Quantidade de elementos de g: "))

for i in range(n):
    print("\nElemento", i + 1)
    x = input("Entrada: ")
    y = input("Saida: ")

    if x in g:
        print("Entrada repetida! Valor atualizado.")

    g[x] = y

# Cadastro do contradominio
print("\n--- CONTRADOMINIO DE F ---")

contradominio = []

n = int(input("Quantidade de elementos: "))

for i in range(n):
    x = input("Elemento " + str(i + 1) + ": ")
    contradominio.append(x)

# Mostrar as funcoes
print("\n" + "=" * 50)
print("              FUNCOES CADASTRADAS")
print("=" * 50)

print("\nFuncao F:")
for x in f:
    print("  f(", x, ") =", f[x])

print("\nFuncao G:")
for x in g:
    print("  g(", x, ") =", g[x])

# Composicao g(f(x))
print("\n" + "=" * 50)
print("             COMPOSICAO G(F(X))")
print("=" * 50)

for x in f:
    y = f[x]

    if y in g:
        resultado = g[y]
        print("g(f(" + x + ")) = g(" + y + ") =", resultado)
    else:
        print("Nao existe g(" + y + ")")

# Verificar se f e injetora
injetora = True

valores = list(f.values())

for i in range(len(valores)):
    for j in range(i + 1, len(valores)):
        if valores[i] == valores[j]:
            injetora = False

# Verificar se f e sobrejetora
sobrejetora = True

for x in contradominio:
    if x not in valores:
        sobrejetora = False

for x in valores:
    if x not in contradominio:
        sobrejetora = False

# Resultado da verificacao
print("\n" + "=" * 50)
print("           VERIFICACAO DE BIJETIVIDADE")
print("=" * 50)

if injetora:
    print("\nInjetora:    SIM")
else:
    print("\nInjetora:    NAO")

if sobrejetora:
    print("Sobrejetora: SIM")
else:
    print("Sobrejetora: NAO")

# Verificar bijetividade
if injetora and sobrejetora:
    print("Bijetora:    SIM")

    # Construir a inversa
    inversa = {}

    for x in f:
        y = f[x]
        inversa[y] = x

    print("\n" + "=" * 50)
    print("               FUNCAO INVERSA")
    print("=" * 50)

    for x in inversa:
        print("f^-1(" + x + ") =", inversa[x])

    # Testar a inversa
    print("\n" + "=" * 50)
    print("                TESTE DA INVERSA")
    print("=" * 50)

    for x in f:
        y = f[x]
        resultado = inversa[y]

        print("\nf^-1(f(" + x + ")) = f^-1(" + y + ") = " + resultado)

        if resultado == x:
            print("Resultado: CORRETO")
        else:
            print("Resultado: INCORRETO")

else:
    print("Bijetora:    NAO")
    print("\nA funcao F nao possui inversa.")

print("\n" + "=" * 50)
print("             PROGRAMA FINALIZADO")
print("=" * 50)
