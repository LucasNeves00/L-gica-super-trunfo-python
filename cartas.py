# cartas.py
from dataclasses import dataclass
from typing import Dict, List
import random

@dataclass
class Card:
    nome: str
    atributos: Dict[str, int]

# Lista de cartas exemplo
CARDS: List[Card] = [
    Card("Leão", {"forca": 90, "velocidade": 70, "inteligencia": 60}),
    Card("Tigre", {"forca": 85, "velocidade": 75, "inteligencia": 65}),
    Card("Elefante", {"forca": 95, "velocidade": 40, "inteligencia": 70}),
    Card("Guepardo", {"forca": 60, "velocidade": 100, "inteligencia": 50}),
    Card("Macaco", {"forca": 50, "velocidade": 60, "inteligencia": 90}),
    Card("Águia", {"forca": 40, "velocidade": 95, "inteligencia": 70}),
]

def criar_deck(shuffle: bool = True) -> List[Card]:
    """Retorna uma cópia do deck (lista de Card)."""
    deck = CARDS.copy()
    if shuffle:
        random.shuffle(deck)
    return deck
