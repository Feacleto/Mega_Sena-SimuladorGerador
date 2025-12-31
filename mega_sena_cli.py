import random
import json
import os
import sys
from collections import Counter

class MegaSenaGenerator:
    def __init__(self, stats_path='mega_stats.json'):
        self.stats_path = stats_path
        self.stats = self.load_stats()
        
    def load_stats(self):
        if os.path.exists(self.stats_path):
            with open(self.stats_path, 'r') as f:
                return json.load(f)
        return None

    def generate_random(self):
        """Gera números puramente aleatórios."""
        return sorted(random.sample(range(1, 61), 6))

    def generate_weighted(self):
        """Gera números baseados na frequência histórica (pesos)."""
        if not self.stats:
            return self.generate_random()
        
        freq = self.stats['frequency']
        # Limpar NaNs e converter chaves para int
        clean_freq = {int(float(k)): v for k, v in freq.items() if k != 'NaN'}
        
        numbers = list(clean_freq.keys())
        weights = list(clean_freq.values())
        
        result = set()
        while len(result) < 6:
            num = random.choices(numbers, weights=weights, k=1)[0]
            result.add(num)
        return sorted(list(result))

    def generate_balanced(self):
        """Gera números buscando equilíbrio entre Pares/Ímpares e Soma Média."""
        if not self.stats:
            return self.generate_random()
            
        avg_sum = self.stats['avg_sum']
        std_sum = self.stats['std_sum']
        
        # Tenta gerar um jogo que esteja dentro de 1 desvio padrão da média e tenha 2-4 pares
        for _ in range(1000):
            game = random.sample(range(1, 61), 6)
            soma = sum(game)
            pares = sum(1 for n in game if n % 2 == 0)
            
            if (avg_sum - std_sum <= soma <= avg_sum + std_sum) and (2 <= pares <= 4):
                return sorted(game)
        
        return self.generate_random()

    def generate_hot_pairs(self):
        """Gera números baseados nos pares mais frequentes."""
        if not self.stats:
            return self.generate_random()
            
        top_pairs = self.stats['top_pairs']
        # Escolhe 2 pares frequentes e completa com 2 números aleatórios
        chosen_pairs = random.sample(top_pairs, 2)
        result = set()
        for p in chosen_pairs:
            result.update([int(n) for n in p['pair']])
            
        while len(result) < 6:
            result.add(random.randint(1, 60))
            
        return sorted(list(result))

def print_logo():
    print("""
    ==========================================
       MEGA-SENA STATS GENERATOR v1.0
    ==========================================
    """)

def main():
    gen = MegaSenaGenerator()
    
    while True:
        print_logo()
        print("Escolha uma estratégia de geração:")
        print("1. Pura Sorte (Aleatório)")
        print("2. Frequência Histórica (Números que mais saem)")
        print("3. Equilíbrio Matemático (Soma e Pares/Ímpares)")
        print("4. Duplas Dinâmicas (Pares frequentes)")
        print("5. Sair")
        
        choice = input("\nOpção: ")
        
        if choice == '5':
            print("Boa sorte! Tchau!")
            break
            
        num_jogos = input("Quantos jogos deseja gerar? (Padrão: 1): ")
        try:
            num_jogos = int(num_jogos) if num_jogos.strip() else 1
        except ValueError:
            num_jogos = 1
            
        print("\n--- SEUS NÚMEROS DA SORTE ---")
        for i in range(num_jogos):
            if choice == '1':
                jogo = gen.generate_random()
            elif choice == '2':
                jogo = gen.generate_weighted()
            elif choice == '3':
                jogo = gen.generate_balanced()
            elif choice == '4':
                jogo = gen.generate_hot_pairs()
            else:
                print("Opção inválida!")
                break
                
            print(f"Jogo {i+1:02d}: {' - '.join(f'{n:02d}' for n in jogo)}")
        
        input("\nPressione Enter para voltar ao menu...")
        os.system('clear' if os.name == 'posix' else 'cls')

if __name__ == "__main__":
    main()
