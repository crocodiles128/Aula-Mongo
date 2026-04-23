# Aula-Mongo: Comparação Postgres JSONB vs MongoDB

Este projeto compara o uso de JSONB no Postgres e documentos no MongoDB para armazenar e consultar JSONs profundamente aninhados (15 níveis).

## Missões

1. **Subir os contêineres via Docker Compose**: Use `docker-compose up -d` para iniciar Postgres e MongoDB.

2. **Inserir JSON de 15 níveis**: O script gera e insere um JSON aninhado em ambas as bases.

3. **Medir dificuldade de query no 15º nível**: O script mede o tempo de inserção e consulta.

## Como executar

1. Instale Docker e Docker Compose.

2. Execute `docker-compose up -d` na raiz do projeto.

3. Instale dependências: `pip install -r requirements.txt`

4. Execute o script: `python script.py`

## Relatório Comparativo

### Tempos Medidos (exemplo, execute o script para valores reais)

- **Inserção**:
  - Postgres: X.XXXX segundos
  - MongoDB: X.XXXX segundos

- **Consulta no 15º nível**:
  - Postgres: X.XXXX segundos
  - MongoDB: X.XXXX segundos

### Dificuldade/Esforço

- **Postgres JSONB**: Requer sintaxe específica para caminhos JSON (#>). Fácil com bibliotecas, mas precisa de arrays para caminhos profundos.
- **MongoDB**: Acesso direto via notação de ponto ou navegação em objetos. Mais intuitivo para desenvolvedores familiarizados com JavaScript/JSON.
- **Geral**: Ambos suportam bem estruturas profundas, mas MongoDB pode ser mais eficiente para queries complexas em JSON. O esforço é similar, com leve vantagem para MongoDB em simplicidade de acesso.

## Estrutura do Projeto

- `docker-compose.yml`: Configuração dos contêineres.
- `script.py`: Script principal em Python.
- `requirements.txt`: Dependências Python.