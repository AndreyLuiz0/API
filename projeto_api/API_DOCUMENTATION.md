# Documentação da API de Preços de Combustíveis

## Visão Geral

A API de Preços de Combustíveis é uma aplicação RESTful desenvolvida com FastAPI que permite gerenciar informações sobre postos de gasolina, produtos combustíveis e seus preços. A API oferece autenticação JWT, filtros avançados e documentação automática.

## Base URL

```
http://localhost:8000
```

## Autenticação

A API utiliza autenticação JWT (JSON Web Token). Para acessar os endpoints protegidos, você deve:

1. Fazer login para obter um token
2. Incluir o token no header `Authorization: Bearer <token>`

### Endpoints de Autenticação

#### POST /auth/register
Registra um novo usuário.

**Request Body:**
```json
{
    "username": "string",
    "email": "string",
    "password": "string"
}
```

**Response:**
```json
{
    "id": 1,
    "username": "string",
    "email": "string",
    "is_active": true,
    "is_admin": false,
    "created_at": "2025-01-15T10:30:00Z",
    "updated_at": null
}
```

#### POST /auth/token
Faz login e retorna um token de acesso.

**Request Body (form-data):**
```
username: string
password: string
```

**Response:**
```json
{
    "access_token": "string",
    "token_type": "bearer"
}
```

#### GET /auth/me
Retorna informações do usuário atual.

**Headers:**
```
Authorization: Bearer <token>
```

**Response:**
```json
{
    "id": 1,
    "username": "string",
    "email": "string",
    "is_active": true,
    "is_admin": false,
    "created_at": "2025-01-15T10:30:00Z",
    "updated_at": null
}
```

## Endpoints de Postos de Gasolina

### GET /gas-stations/
Lista postos de gasolina com paginação e filtros.

**Query Parameters:**
- `skip` (int, optional): Número de registros para pular (default: 0)
- `limit` (int, optional): Número máximo de registros (default: 100, max: 1000)
- `city` (string, optional): Filtrar por cidade
- `state` (string, optional): Filtrar por estado

**Headers:**
```
Authorization: Bearer <token>
```

**Response:**
```json
[
    {
        "id": 1,
        "cnpj": "08.775.979/0002-62",
        "name": "ECONOGÁS DO BRASIL DIST. DERIV. DE PET. BIOC. E GÁS NAT",
        "street": "RUA TABELIÃO IDELFONSO CAVALCANTI",
        "number": "455",
        "complement": null,
        "neighborhood": "CENTRO",
        "zip_code": "62010-000",
        "region": "NE",
        "state": "CE",
        "city": "SOBRAL",
        "created_at": "2025-01-15T10:30:00Z",
        "updated_at": null
    }
]
```

### GET /gas-stations/{id}
Obtém um posto específico por ID.

**Headers:**
```
Authorization: Bearer <token>
```

**Response:**
```json
{
    "id": 1,
    "cnpj": "08.775.979/0002-62",
    "name": "ECONOGÁS DO BRASIL DIST. DERIV. DE PET. BIOC. E GÁS NAT",
    "street": "RUA TABELIÃO IDELFONSO CAVALCANTI",
    "number": "455",
    "complement": null,
    "neighborhood": "CENTRO",
    "zip_code": "62010-000",
    "region": "NE",
    "state": "CE",
    "city": "SOBRAL",
    "created_at": "2025-01-15T10:30:00Z",
    "updated_at": null
}
```

### GET /gas-stations/cnpj/{cnpj}
Obtém um posto específico por CNPJ.

**Headers:**
```
Authorization: Bearer <token>
```

### POST /gas-stations/
Cria um novo posto (apenas admin).

**Headers:**
```
Authorization: Bearer <token>
Content-Type: application/json
```

**Request Body:**
```json
{
    "cnpj": "12.345.678/0001-90",
    "name": "Posto Teste",
    "street": "Rua Teste",
    "number": "123",
    "complement": "Loja 1",
    "neighborhood": "Centro",
    "zip_code": "12345-000",
    "region": "SE",
    "state": "SP",
    "city": "São Paulo"
}
```

### PUT /gas-stations/{id}
Atualiza um posto (apenas admin).

**Headers:**
```
Authorization: Bearer <token>
Content-Type: application/json
```

**Request Body:**
```json
{
    "name": "Novo Nome do Posto",
    "street": "Nova Rua"
}
```

### DELETE /gas-stations/{id}
Remove um posto (apenas admin).

**Headers:**
```
Authorization: Bearer <token>
```

## Endpoints de Produtos

### GET /products/
Lista produtos combustíveis.

**Query Parameters:**
- `skip` (int, optional): Número de registros para pular (default: 0)
- `limit` (int, optional): Número máximo de registros (default: 100, max: 1000)

**Headers:**
```
Authorization: Bearer <token>
```

**Response:**
```json
[
    {
        "id": 1,
        "name": "GASOLINA",
        "unit_of_measure": "R$ / litro",
        "created_at": "2025-01-15T10:30:00Z",
        "updated_at": null
    }
]
```

### GET /products/{id}
Obtém um produto específico por ID.

### GET /products/name/{name}
Obtém um produto específico por nome.

### POST /products/
Cria um novo produto (apenas admin).

**Request Body:**
```json
{
    "name": "GASOLINA PREMIUM",
    "unit_of_measure": "R$ / litro"
}
```

### PUT /products/{id}
Atualiza um produto (apenas admin).

### DELETE /products/{id}
Remove um produto (apenas admin).

## Endpoints de Preços de Combustíveis

### GET /fuel-prices/
Lista preços de combustíveis com filtros.

**Query Parameters:**
- `skip` (int, optional): Número de registros para pular (default: 0)
- `limit` (int, optional): Número máximo de registros (default: 100, max: 1000)
- `gas_station_id` (int, optional): Filtrar por posto
- `product_id` (int, optional): Filtrar por produto
- `city` (string, optional): Filtrar por cidade
- `state` (string, optional): Filtrar por estado
- `start_date` (date, optional): Data inicial (formato: YYYY-MM-DD)
- `end_date` (date, optional): Data final (formato: YYYY-MM-DD)

**Headers:**
```
Authorization: Bearer <token>
```

**Response:**
```json
[
    {
        "id": 1,
        "gas_station_id": 1,
        "product_id": 1,
        "collection_date": "2025-01-01",
        "sale_price": 6.29,
        "purchase_price": null,
        "brand": "RAIZEN",
        "created_at": "2025-01-15T10:30:00Z",
        "updated_at": null
    }
]
```

### GET /fuel-prices/{id}
Obtém um preço específico por ID.

### POST /fuel-prices/
Cria um novo preço (apenas admin).

**Request Body:**
```json
{
    "gas_station_id": 1,
    "product_id": 1,
    "collection_date": "2025-01-15",
    "sale_price": 6.50,
    "purchase_price": 6.00,
    "brand": "TESTE"
}
```

### PUT /fuel-prices/{id}
Atualiza um preço (apenas admin).

### DELETE /fuel-prices/{id}
Remove um preço (apenas admin).

## Códigos de Status HTTP

- `200 OK`: Requisição bem-sucedida
- `201 Created`: Recurso criado com sucesso
- `204 No Content`: Recurso removido com sucesso
- `400 Bad Request`: Dados inválidos
- `401 Unauthorized`: Token inválido ou ausente
- `403 Forbidden`: Permissão insuficiente
- `404 Not Found`: Recurso não encontrado
- `422 Unprocessable Entity`: Erro de validação

## Exemplos de Uso

### 1. Fazer Login
```bash
curl -X POST "http://localhost:8000/auth/token" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=admin&password=admin123"
```

### 2. Listar Postos por Cidade
```bash
curl -X GET "http://localhost:8000/gas-stations/?city=SOBRAL&limit=5" \
  -H "Authorization: Bearer <seu_token>"
```

### 3. Listar Preços por Período
```bash
curl -X GET "http://localhost:8000/fuel-prices/?start_date=2025-01-01&end_date=2025-01-31&limit=10" \
  -H "Authorization: Bearer <seu_token>"
```

### 4. Criar Novo Posto (Admin)
```bash
curl -X POST "http://localhost:8000/gas-stations/" \
  -H "Authorization: Bearer <seu_token>" \
  -H "Content-Type: application/json" \
  -d '{
    "cnpj": "12.345.678/0001-90",
    "name": "Posto Teste",
    "street": "Rua Teste",
    "number": "123",
    "neighborhood": "Centro",
    "zip_code": "12345-000",
    "region": "SE",
    "state": "SP",
    "city": "São Paulo"
  }'
```

## Filtros Avançados

### Postos de Gasolina
- **Por Cidade**: `?city=SOBRAL`
- **Por Estado**: `?state=CE`
- **Paginação**: `?skip=0&limit=10`

### Preços de Combustíveis
- **Por Posto**: `?gas_station_id=1`
- **Por Produto**: `?product_id=1`
- **Por Cidade**: `?city=SOBRAL`
- **Por Estado**: `?state=CE`
- **Por Período**: `?start_date=2025-01-01&end_date=2025-01-31`
- **Combinação**: `?city=SOBRAL&product_id=1&start_date=2025-01-01`

## Limitações

- Máximo de 1000 registros por requisição
- Tokens expiram em 30 minutos (configurável)
- Apenas administradores podem criar, atualizar e remover recursos
- Usuários comuns podem apenas visualizar dados

## Suporte

Para dúvidas ou problemas, consulte:
- Documentação Swagger: http://localhost:8000/docs
- Documentação ReDoc: http://localhost:8000/redoc
- Código fonte: https://github.com/seu-usuario/fuel-api
