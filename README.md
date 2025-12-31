# Mega-Sena Stats Generator CLI

Este é um sistema simples em Python para gerar números da Mega-Sena baseado em estatísticas históricas.

## Funcionalidades
- **Pura Sorte**: Geração aleatória padrão.
- **Frequência Histórica**: Pesa os números que mais apareceram nos sorteios anteriores.
- **Equilíbrio Matemático**: Filtra jogos baseados na soma média histórica e na distribuição de pares/ímpares.
- **Duplas Dinâmicas**: Utiliza os pares de números que mais saíram juntos na história.

## Como usar
1. Certifique-se de ter o Python instalado.
2. Execute o arquivo principal:
   ```bash
   python mega_sena_cli.py
   ```

## Arquivos
- `mega_sena_cli.py`: O programa principal.
- `mega_stats.json`: Dados estatísticos processados (necessário para as opções 2, 3 e 4).
- `analyze_mega.py`: Script usado para gerar as estatísticas a partir do CSV.

---
*Nota: Este sistema é para fins educacionais e diversão. Loterias são jogos de azar e não há garantia de ganhos.*
