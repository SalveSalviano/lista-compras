import json
import os

ARQUIVO = 'compras.json'

def carregar_lista():
    if os.path.exists(ARQUIVO):
        with open(ARQUIVO, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

def salvar_lista(lista):
    with open(ARQUIVO, 'w', encoding='utf-8') as f:
        json.dump(lista, f, ensure_ascii=False, indent=2)

def mostrar_lista(lista):
    if not lista:
        print("\n📝 Lista vazia!")
        return
    
    print("\n" + "="*50)
    print("           LISTA DE COMPRAS")
    print("="*50)
    
    total = 0
    for i, item in enumerate(lista, 1):
        status = "✅" if item.get("comprado") else "⬜"
        print(f"{i}. {status} {item['nome']:<20} {item['qtd']:<10} R$ {item['preco']:>8.2f}")
        total += item['preco']
    
    print("="*50)
    print(f"TOTAL ESTIMADO: R$ {total:.2f}")
    print("="*50)

def adicionar_item(lista):
    print("\n➕ ADICIONAR ITEM")
    nome = input("Nome do item: ").strip().title()
    qtd = input("Quantidade (ex: 2kg, 1un): ").strip()
    
    while True:
        try:
            preco = float(input("Preço: R$ ").replace(",", "."))
            break
        except ValueError:
            print("❌ Digite um valor válido!")
    
    lista.append({
        "nome": nome,
        "qtd": qtd,
        "preco": preco,
        "comprado": False
    })
    
    salvar_lista(lista)
    print(f"✅ {nome} adicionado!")

def marcar_comprado(lista):
    mostrar_lista(lista)
    
    try:
        num = int(input("\nNúmero do item comprado (0 para voltar): "))
        if num == 0:
            return
        
        if 1 <= num <= len(lista):
            lista[num-1]["comprado"] = True
            salvar_lista(lista)
            print(f"✅ {lista[num-1]['nome']} marcado como comprado!")
        else:
            print("❌ Item não encontrado!")
    except ValueError:
        print("❌ Digite um número válido!")

def remover_item(lista):
    mostrar_lista(lista)
    
    try:
        num = int(input("\nNúmero do item para remover (0 para voltar): "))
        if num == 0:
            return
        
        if 1 <= num <= len(lista):
            item = lista.pop(num-1)
            salvar_lista(lista)
            print(f"🗑️ {item['nome']} removido!")
        else:
            print("❌ Item não encontrado!")
    except ValueError:
        print("❌ Digite um número válido!")

def menu_principal():
    lista = carregar_lista()
    
    while True:
        print("\n" + "="*50)
        print("       🛒 LISTA DE COMPRAS DO MÊS")
        print("="*50)
        print("1. Ver lista")
        print("2. Adicionar item")
        print("3. Marcar como comprado")
        print("4. Remover item")
        print("5. Limpar lista")
        print("0. Sair")
        print("="*50)
        
        opcao = input("\nEscolha uma opção: ").strip()
        
        if opcao == "1":
            mostrar_lista(lista)
        elif opcao == "2":
            adicionar_item(lista)
        elif opcao == "3":
            marcar_comprado(lista)
        elif opcao == "4":
            remover_item(lista)
        elif opcao == "5":
            confirma = input("❓ Limpar toda a lista? (sim/nao): ").lower()
            if confirma == "sim":
                lista = []
                salvar_lista(lista)
                print("🗑️ Lista limpa!")
        elif opcao == "0":
            print("\n👋 Até logo!")
            break
        else:
            print("❌ Opção inválida!")

if __name__ == "__main__":
    menu_principal()
