"""
Projeto AgroCampo - Módulo de cadastro de talhões
Autor: Ricardo Junior Sepúlveda dos Santos
Solicitação de mudança: SM-001 (time de operações da cooperativa)

Um talhão é uma área da propriedade rural destinada a uma cultura.
Este módulo permite cadastrar, listar e calcular a área total plantada.
"""

talhoes = []


def cadastrar_talhao(nome, cultura, area_hectares):
    """Cadastra um talhão validando os dados informados."""
    if not nome.strip():
        raise ValueError("O nome do talhão é obrigatório.")
    if area_hectares <= 0:
        raise ValueError("A área deve ser maior que zero.")
    talhao = {
        "id": len(talhoes) + 1,
        "nome": nome.strip(),
        "cultura": cultura.strip().capitalize(),
        "area_hectares": float(area_hectares),
    }
    talhoes.append(talhao)
    return talhao


def listar_talhoes():
    """Exibe todos os talhões cadastrados."""
    print("\n=== Talhões cadastrados ===")
    for t in talhoes:
        print(f"[{t['id']}] {t['nome']} - {t['cultura']} - {t['area_hectares']:.2f} ha")


def area_total_por_cultura():
    """Retorna a área total (ha) agrupada por cultura."""
    totais = {}
    for t in talhoes:
        totais[t["cultura"]] = totais.get(t["cultura"], 0) + t["area_hectares"]
    return totais


if __name__ == "__main__":
    cadastrar_talhao("Talhão Norte", "soja", 12.5)
    cadastrar_talhao("Talhão Sul", "milho", 8)
    cadastrar_talhao("Talhão Leste", "soja", 6.25)
    listar_talhoes()
    print("\n=== Área total por cultura ===")
    for cultura, area in area_total_por_cultura().items():
        print(f"{cultura}: {area:.2f} ha")
