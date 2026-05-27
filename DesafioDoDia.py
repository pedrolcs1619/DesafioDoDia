# O código funciona, mas está uma bagunça! Refatore-o.

def processar_natal(lista_criancas, presentes_estoque):
    p_total = 0
    enviados = []
    
    for c in lista_criancas:
        # Verifica se a criança se comportou
        if c['comportamento'] == 'bom' or c['comportamento'] == 'excelente':
            pedidos = c['pedidos']
            for p in pedidos:
                # Busca o presente no estoque
                p_encontrado = None
                for estoque in presentes_estoque:
                    if estoque['nome'] == p:
                        p_encontrado = estoque
                        break
                
                if p_encontrado:
                    # Verifica limite de peso do trenó (Max 500kg)
                    if p_total + p_encontrado['peso'] <= 500:
                        p_total += p_encontrado['peso']
                        enviados.append({"crianca": c['nome'], "presente": p})
                    else:
                        print("ALERTA: Trenó muito pesado! Não dá para levar: " + p)
        else:
            # Criança malcomportada só pode ganhar presente se custar menos de 50 dinheiros
            pedidos = c['pedidos']
            for p in pedidos:
                p_encontrado = None
                for estoque in presentes_estoque:
                    if estoque['nome'] == p:
                        p_encontrado = estoque
                        break
                if p_encontrado:
                    if p_encontrado['preco'] <= 50:
                        if p_total + p_encontrado['peso'] <= 500:
                            p_total += p_encontrado['peso']
                            enviados.append({"crianca": c['nome'], "presente": p})
                        else:
                            print("ALERTA: Trenó cheio!")
                    else:
                        print(c['nome'] + " foi mal comportado(a) e pediu algo muito caro: " + p)
                        
    return {"status": "Sucesso", "peso_total": p_total, "entregas": enviados}

# Dados para teste
criancas = [
    {"nome": "Aninha", "comportamento": "bom", "pedidos": ["Bicicleta", "Doce"]},
    {"nome": "Pedrinho", "comportamento": "ruim", "pedidos": ["Playstation 5", "Doce"]},
    {"nome": "Joaozinho", "comportamento": "excelente", "pedidos": ["Quebra-cabeça"]}
]

estoque = [
    {"nome": "Bicicleta", "peso": 12.0, "preco": 150},
    {"nome": "Doce", "peso": 0.5, "preco": 5},
    {"nome": "Playstation 5", "peso": 4.5, "preco": 500},
    {"nome": "Quebra-cabeça", "peso": 1.2, "preco": 30}
]

# Execução
resultado = processar_natal(criancas, estoque)
print("\n--- RESULTADO FINAL ---")
print(resultado)