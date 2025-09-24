# main.py
from typing import List
from cartas import Card, criar_deck

MAX_ROUNDS = 1000  # evita loops infinitos

def print_card(card: Card) -> None:
    print(f"\nCarta: {card.nome}")
    for k, v in card.atributos.items():
        print(f"  {k}: {v}")

def escolher_atributo(card: Card) -> str:
    atributos = list(card.atributos.keys())
    print("\nAtributos disponíveis:")
    for i, a in enumerate(atributos, start=1):
        print(f"  {i}. {a}")

    while True:
        escolha = input("Escolha um atributo (digite o número ou o nome): ").strip().lower()
        if escolha.isdigit():
            idx = int(escolha) - 1
            if 0 <= idx < len(atributos):
                return atributos[idx]
        else:
            for a in atributos:
                if escolha == a.lower():
                    return a
        print("Escolha inválida. Tente novamente.")

def jogar():
    deck = criar_deck(shuffle=True)
    mid = len(deck) // 2
    jogador: List[Card] = deck[:mid]
    computador: List[Card] = deck[mid:]

    rodada = 0
    while jogador and computador and rodada < MAX_ROUNDS:
        rodada += 1
        print(f"\n--- Rodada {rodada} ---")

        carta_j = jogador.pop(0)
        carta_c = computador.pop(0)

        print("Sua carta:")
        print_card(carta_j)

        atributo = escolher_atributo(carta_j)
        valor_j = carta_j.atributos[atributo]
        valor_c = carta_c.atributos.get(atributo, 0)

        print("\nCarta do computador:")
        print_card(carta_c)

        print(f"\nVocê escolheu: {atributo.upper()} -> {valor_j} x {valor_c}")

        if valor_j > valor_c:
            print("\n🎉 Você venceu a rodada!")
            jogador.extend([carta_j, carta_c])
        elif valor_j < valor_c:
            print("\n💀 Você perdeu a rodada!")
            computador.extend([carta_c, carta_j])
        else:
            print("\n🤝 Empate! Cartas retornam ao fundo dos decks")
            jogador.append(carta_j)
            computador.append(carta_c)

        print(f"Tamanho dos decks -> Você: {len(jogador)} | Computador: {len(computador)}")

    # Resultado final do jogo
    if not computador:
        print("\n✨ Parabéns — você ganhou o jogo!")
    elif not jogador:
        print("\n😥 O computador ganhou o jogo. Tente novamente!")
    else:
        print("\n⏳ Jogo parado: atingido o número máximo de rodadas.")

if __name__ == '__main__':
    print("=== SUPER TRUNFO (versão terminal) ===")
    jogar()
