API de e-commerce desenvolvida com Flask, PostgreSQL, Redis e Docker Compose.

## 📁 Estrutura do Projeto
caso-loja-acme/
│
├── app/                     # Código da aplicação Flask
│   ├── app.py              # API principal
│   ├── requirements.txt    # Dependências Python
│   ├── templates/          # HTML (futuro frontend)
│   └── static/             # Arquivos estáticos (CSS/JS)
│
├── docker-compose.yml      # Orquestração dos serviços
├── Dockerfile              # Build da aplicação
├── README.md               # Documentação
├── .gitignore              # Arquivos ignorados
│
└── img/                    # Prints da aplicação
   
O projeto simula um fluxo real de compras, incluindo cadastro de produtos, gerenciamento de carrinho e contagem de visitas com cache.

🚀 Tecnologias
- Python (Flask)
- PostgreSQL
- Redis
- Docker / Docker Compose

⚙️ Como executar
docker compose up --build

Acesse: 
http://localhost:8000

🌐 Endpoints
GET / → contador de visitas  
GET /produtos → lista produtos  
POST /produtos → cria produto  

POST /carrinho → cria carrinho  
POST /carrinho/{id}/adicionar → adiciona produto  
POST /carrinho/{id}/remover → remove produto  
GET /carrinho/{id} → visualizar carrinho 

🧪 Testando a API
![Produtos](img/produtos.png)
![carrinho1](img/carrinho1.png)
![Produtos-adicionados](img/produtos-adicionados.png)
![Produto-removido](img/produto-removido.png)
![Remover-produto-PowerShell](img/remover-produto-PowerShell.png)

💡 Funcionalidades
- Persistência de dados com PostgreSQL
- Cache de visitas com Redis
- Relacionamento entre entidades (Produto x Carrinho)
- Adição e remoção de produtos no carrinho
- API REST estruturada

