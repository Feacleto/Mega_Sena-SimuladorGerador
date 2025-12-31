import pandas as pd
import json
from collections import Counter
import os

def analyze():
    # Caminhos dos arquivos na mesma pasta do script
    base_path = os.path.dirname(os.path.abspath(__file__))
    csv_path = os.path.join(base_path, 'megasena.csv')
    json_path = os.path.join(base_path, 'mega_stats.json')

    print("Iniciando análise...")

    try:
        # Tenta ler o arquivo. O encoding 'utf-8-sig' resolve problemas com o caractere 'ª'
        try:
            df = pd.read_csv(csv_path, sep=',', encoding='utf-8-sig')
        except:
            df = pd.read_csv(csv_path, sep=',', encoding='latin-1')

        # Limpeza: remove espaços em branco dos nomes das colunas
        df.columns = [c.strip() for c in df.columns]

        # Mapeamento dinâmico: procura as colunas que contêm "Dezena"
        # Isso evita erros se o nome for '1ª Dezena', '1Âª Dezena' ou 'Dezena 1'
        number_cols = [col for col in df.columns if 'Dezena' in col][:6]

        if len(number_cols) < 6:
            print(f"Erro: Não encontrei as 6 colunas de dezenas. Colunas detectadas: {list(df.columns)}")
            return

        # Converte as colunas para numérico e remove linhas onde não há sorteio (linhas de ganhadores extras)
        for col in number_cols:
            df[col] = pd.to_numeric(df[col], errors='coerce')
        
        df = df.dropna(subset=number_cols)
        
        # Garante que os números sejam inteiros
        for col in number_cols:
            df[col] = df[col].astype(int)

        # --- Cálculos Estatísticos ---
        
        # 1. Frequência individual
        all_numbers = df[number_cols].values.flatten()
        freq = Counter(all_numbers)
        
        # 2. Frequência de pares (as duplas que mais saem juntas)
        pairs = Counter()
        for _, row in df.iterrows():
            nums = sorted(row[number_cols].tolist())
            for i in range(6):
                for j in range(i + 1, 6):
                    pairs[(nums[i], nums[j])] += 1
                    
        # 3. Média e Desvio Padrão da soma de cada jogo
        df['sum'] = df[number_cols].sum(axis=1)
        avg_sum = df['sum'].mean()
        std_sum = df['sum'].std()
        
        # 4. Distribuição de Pares/Ímpares
        def count_even(row):
            return sum(1 for n in row[number_cols] if n % 2 == 0)
        
        df['even_count'] = df.apply(count_even, axis=1)
        even_dist = df['even_count'].value_counts(normalize=True).to_dict()

        # Montagem do objeto de estatísticas
        stats = {
            "total_draws": len(df),
            "frequency": {int(k): v for k, v in freq.items()},
            "top_pairs": [{"pair": list(k), "count": v} for k, v in pairs.most_common(50)],
            "avg_sum": round(float(avg_sum), 2),
            "std_sum": round(float(std_sum), 2),
            "even_dist": {int(k): round(float(v), 4) for k, v in even_dist.items()}
        }
        
        with open(json_path, 'w', encoding='utf-8') as f:
            json.dump(stats, f, indent=4, ensure_ascii=False)
            
        print(f"Sucesso! {len(df)} sorteios analisados.")
        print(f"Estatísticas salvas em: {json_path}")

    except FileNotFoundError:
        print(f"Erro: O arquivo 'megasena.csv' não foi encontrado em: {base_path}")
    except Exception as e:
        print(f"Ocorreu um erro inesperado: {e}")

if __name__ == "__main__":
    analyze()