# Guia de Instalação - API de Preços de Combustíveis

## Pré-requisitos

- Python 3.8 ou superior
- pip (gerenciador de pacotes Python)
- Git (opcional, para clonar o repositório)

## Instalação Rápida

### 1. Clonar o Repositório (se aplicável)
```bash
git clone <url-do-repositorio>
cd projeto_api
```

### 2. Executar Script de Configuração
```bash
python setup.py
```

Este script irá:
- Verificar se o Python está instalado
- Instalar todas as dependências
- Verificar se o arquivo CSV existe
- Importar os dados para o banco de dados
- Criar o usuário admin padrão

## Instalação Manual

### 1. Instalar Dependências
```bash
pip install -r requirements.txt
```

### 2. Configurar Variáveis de Ambiente (Opcional)
```bash
# Copiar arquivo de exemplo
cp env.example .env

# Editar configurações (opcional)
nano .env
```

### 3. Importar Dados
```bash
python import_data.py
```

### 4. Iniciar a API
```bash
python main.py
```

## Verificação da Instalação

### 1. Testar a API
```bash
python test_api.py
```

### 2. Acessar Documentação
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

### 3. Testar Endpoints
```bash
# Health check
curl http://localhost:8000/health

# Login
curl -X POST "http://localhost:8000/auth/token" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=admin&password=admin123"
```

## Estrutura de Arquivos

```
projeto_api/
├── main.py                          # Aplicação principal
├── database.py                      # Configuração do banco
├── config.py                        # Configurações
├── import_data.py                   # Script de importação
├── test_api.py                      # Script de testes
├── setup.py                         # Script de configuração
├── requirements.txt                 # Dependências Python
├── README.md                        # Documentação principal
├── API_DOCUMENTATION.md            # Documentação da API
├── INSTALLATION.md                 # Este arquivo
├── env.example                     # Exemplo de configuração
├── .gitignore                      # Arquivos ignorados pelo Git
├── Fuel_API_Postman_Collection.json # Coleção do Postman
├── models/                         # Modelos do banco de dados
│   ├── __init__.py
│   ├── user.py
│   ├── gas_station.py
│   ├── product.py
│   └── fuel_price.py
├── schemas/                        # Schemas Pydantic
│   ├── __init__.py
│   ├── user.py
│   ├── gas_station.py
│   ├── product.py
│   └── fuel_price.py
├── services/                       # Lógica de negócio
│   ├── __init__.py
│   ├── auth_service.py
│   ├── gas_station_service.py
│   ├── product_service.py
│   └── fuel_price_service.py
└── routers/                        # Endpoints da API
    ├── __init__.py
    ├── auth.py
    ├── gas_stations.py
    ├── products.py
    └── fuel_prices.py
```

## Dependências

### Principais
- **FastAPI**: Framework web moderno e rápido
- **SQLAlchemy**: ORM para Python
- **Pydantic**: Validação de dados
- **Uvicorn**: Servidor ASGI
- **Pandas**: Manipulação de dados CSV

### Segurança
- **python-jose**: Implementação JWT
- **passlib**: Criptografia de senhas
- **bcrypt**: Algoritmo de hash

### Desenvolvimento
- **python-dotenv**: Gerenciamento de variáveis de ambiente
- **python-multipart**: Suporte a formulários

## Configuração do Banco de Dados

A API utiliza SQLite por padrão, que é criado automaticamente no arquivo `fuel_prices.db`.

### Estrutura das Tabelas

1. **users**: Usuários do sistema
2. **gas_stations**: Postos de gasolina
3. **products**: Produtos combustíveis
4. **fuel_prices**: Preços dos combustíveis

### Relacionamentos

- `gas_stations` 1:N `fuel_prices`
- `products` 1:N `fuel_prices`

## Usuários Padrão

Após a importação dos dados, os seguintes usuários são criados:

- **Admin**: `admin` / `admin123`
- **Email**: `admin@fuelapi.com`
- **Permissões**: Administrador completo

## Configurações Avançadas

### Variáveis de Ambiente

```bash
# Chave secreta para JWT
SECRET_KEY=your-super-secret-key

# Algoritmo de criptografia
ALGORITHM=HS256

# Tempo de expiração do token (minutos)
ACCESS_TOKEN_EXPIRE_MINUTES=30

# URL do banco de dados
DATABASE_URL=sqlite:///./fuel_prices.db
```

### Personalização

1. **Alterar Porta**: Modifique `main.py`
```python
uvicorn.run(app, host="0.0.0.0", port=8001)
```

2. **Alterar Banco**: Modifique `database.py`
```python
SQLALCHEMY_DATABASE_URL = "postgresql://user:password@localhost/dbname"
```

3. **Alterar Configurações**: Modifique `config.py`

## Solução de Problemas

### Erro de Dependências
```bash
# Atualizar pip
python -m pip install --upgrade pip

# Reinstalar dependências
pip install -r requirements.txt --force-reinstall
```

### Erro de Importação de Dados
```bash
# Verificar se o arquivo CSV existe
ls -la "Preços semestrais - AUTOMOTIVOS_2025.01.csv"

# Verificar permissões
chmod 644 "Preços semestrais - AUTOMOTIVOS_2025.01.csv"
```

### Erro de Conexão
```bash
# Verificar se a porta está em uso
netstat -an | grep 8000

# Usar porta diferente
python main.py --port 8001
```

### Erro de Banco de Dados
```bash
# Remover banco existente
rm fuel_prices.db

# Recriar banco
python import_data.py
```

## Desenvolvimento

### Estrutura de Desenvolvimento

1. **Models**: Definem as entidades do banco
2. **Schemas**: Validam dados de entrada/saída
3. **Services**: Contêm a lógica de negócio
4. **Routers**: Definem os endpoints da API

### Adicionando Novos Endpoints

1. Criar schema em `schemas/`
2. Criar service em `services/`
3. Criar router em `routers/`
4. Registrar router em `main.py`

### Testes

```bash
# Executar testes
python test_api.py

# Testar endpoints específicos
curl -X GET "http://localhost:8000/health"
```

## Produção

### Configurações de Produção

1. **Alterar SECRET_KEY**: Use uma chave segura
2. **Configurar HTTPS**: Use proxy reverso (nginx)
3. **Configurar Banco**: Use PostgreSQL ou MySQL
4. **Configurar Logs**: Implemente logging estruturado
5. **Configurar Monitoramento**: Use ferramentas como Prometheus

### Docker (Opcional)

```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
EXPOSE 8000

CMD ["python", "main.py"]
```

## Suporte

Para dúvidas ou problemas:

1. Consulte a documentação da API
2. Verifique os logs da aplicação
3. Execute o script de testes
4. Consulte a documentação do FastAPI

## Licença

Este projeto está sob a licença MIT. Veja o arquivo LICENSE para mais detalhes.
