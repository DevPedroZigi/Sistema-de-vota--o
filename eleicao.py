print("Digite os nomes dos candidatos:")

candidatos = []
for i in range(1, 4):
    while True:
        nome = input(f"{i}: ")
        if nome.strip() == "":
            print("Nome em branco, digite algo")
        else:
            candidatos.append(nome.strip())
            break

votos = [0, 0, 0]  
nulos = 0

while True:
    print("\nCANDIDATOS\n")
    print(f"1 - {candidatos[0]}")
    print(f"2 - {candidatos[1]}")
    print(f"3 - {candidatos[2]}")
    print("0 - FIM DA VOTAÇÃO\n")

    voto = int(input("VOTO: "))

    if voto == 0:
        break
    elif voto == 1:
        votos[0] += 1
    elif voto == 2:
        votos[1] += 1
    elif voto == 3:
        votos[2] += 1
    else:
        nulos += 1

total = votos[0] + votos[1] + votos[2] + nulos

print("\nCANDIDATOS")
print(f"TOTAS DE VOTOS: {total}")

for i in range(3):
    percentual = (votos[i] / total * 100) if total > 0 else 0
    print(f"{i + 1} - {candidatos[i]:<10} --> {votos[i]} votos --> {percentual:.1f}%")

percentual_nulos = (nulos / total * 100) if total > 0 else 0
print(f"    NULOS      --> {nulos} votos --> {percentual_nulos:.1f}%")
