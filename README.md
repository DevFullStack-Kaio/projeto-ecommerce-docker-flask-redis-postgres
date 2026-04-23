🛒 Caso Loja ACME – Aplicação Resiliente com Docker, Flask e Redis
📌 Visão Geral

Este projeto implementa uma aplicação web simples simulando um cenário de varejo da empresa fictícia ACME, com foco na aplicação de práticas modernas de DevOps.

A aplicação foi construída utilizando Flask, containerizada com Docker e integrada a um serviço de cache Redis, com mecanismos de resiliência (retry + fallback) para garantir continuidade mesmo em cenários de falha.

🎯 Objetivos do Projeto
Demonstrar conceitos de arquitetura baseada em serviços
Aplicar containerização com Docker
Implementar comunicação entre serviços (Web + Redis)
Garantir resiliência da aplicação
Simular falhas (Engenharia do Caos)
Criar base para práticas DevOps (CI/CD, observabilidade)

🧱 Arquitetura da Solução
🐍 Aplicação Web: Flask (Python)
🧠 Cache: Redis
🐳 Containerização: Docker
🔗 Orquestração: Docker Compose

A aplicação segue uma arquitetura simples baseada em serviços desacoplados.

🚀 Como Executar o Projeto
🔧 Pré-requisitos
Docker instalado
Docker Desktop em execução

▶️ Subindo a aplicação
docker compose up --build

🌐 Acesso

A aplicação estará disponível em:
http://localhost:8000

📌 Testando a API
Criar produto
curl -X POST http://localhost:8000/produtos \
-H "Content-Type: application/json" \
-d '{"nome": "Produto 1", "preco": 10}'
Listar produtos em:
http://localhost:8000/produtos
A rota `/produtos` demonstra a persistência de dados em PostgreSQL, evidenciando o funcionamento da API REST integrada ao banco de dados.

📡 Endpoints da API
🔹 Página inicial
GET /

Retorna o número de acessos:

ACME Loja - visitas: X
🔹 Listar produtos
GET /produtos
🔹 Adicionar produto
POST /produtos

Exemplo:

{
  "nome": "Notebook",
  "preco": 3500
}

💥 Resiliência Implementada

A aplicação foi projetada para continuar funcionando mesmo quando o Redis está indisponível.

✔ Estratégias utilizadas:
Retry automático (tentativas de reconexão)
Fallback local (contador em memória)

🔴 Simulação de falha (Engenharia do Caos)

Parar o Redis:

docker stop caso-loja-acme-redis-1

Resultado:

ACME Loja - visitas: (fallback) X
🟢 Recuperação
docker start caso-loja-acme-redis-1

A aplicação retorna ao funcionamento normal automaticamente.

📊 Resultados
A aplicação não apresenta erro 500 em caso de falha
Continua operando em modo degradado
Recuperação automática após restabelecimento do serviço
🧠 Conceitos Aplicados
Containerização
Comunicação entre serviços
Resiliência de aplicações
Engenharia do Caos
Retry e fallback
Arquitetura desacoplada
🚀 Possíveis Evoluções
Banco de dados PostgreSQL
Pipeline CI/CD (GitHub Actions)
Monitoramento com Prometheus e Grafana
Healthchecks automatizados
Deploy em Kubernetes
📸 Demonstração

"Implementei uma API RESTful com persistência em PostgreSQL, cache com Redis e conteinerização via Docker Compose."

Adicione prints da aplicação aqui

/images/app.png
/images/teste-caos.png
👨‍💻 Autor

Vanderlei Kaio
💼 DevOps | Backend | Cloud Computing

📌 Considerações Finais

Este projeto demonstra na prática como aplicar conceitos fundamentais de DevOps para construir sistemas mais resilientes, escaláveis e preparados para falhas, simulando cenários reais de produção.
