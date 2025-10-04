# 🎯 Instruções para Demonstração

## 🚀 Início Rápido

### Opção 1: Demonstração Automática (Recomendado)
```bash
python start_demo.py
```
Este comando inicia tudo automaticamente e abre o navegador!

### Opção 2: Início Manual
1. **Terminal 1 - API:**
```bash
python run_api.py
```

2. **Terminal 2 - Frontend:**
```bash
python serve_frontend.py
```

## 🌐 Acessar a Demonstração

### URLs Disponíveis
- **Frontend**: http://localhost:3000/frontend.html
- **API**: http://localhost:8000
- **Health Check**: http://localhost:8000/health

### Credenciais
- **Usuário**: `admin`
- **Senha**: `admin123`

## 🎮 Como Usar o Frontend

### 1. Acesse o Frontend
Abra http://localhost:3000/frontend.html no seu navegador

### 2. Faça Login
- Usuário: `admin`
- Senha: `admin123`
- Clique em "Fazer Login"

### 3. Explore os Dados
- **Estatísticas**: Veja contadores em tempo real
- **Postos**: Lista de postos de gasolina
- **Produtos**: Lista de combustíveis
- **Preços**: Tabela de preços com detalhes

### 4. Use os Filtros
- Digite uma cidade no campo "Filtrar por cidade"
- Digite um estado no campo "Filtrar por estado"
- Clique em "Aplicar Filtros"

### 5. Atualize os Dados
- Use os botões "🔄 Atualizar" para recarregar dados
- Os dados são atualizados em tempo real

## 📊 Dados Disponíveis

### Postos de Gasolina (3)
- Posto Exemplo 1 - São Paulo/SP
- Posto Exemplo 2 - Rio de Janeiro/RJ
- Posto Exemplo 3 - Fortaleza/CE

### Produtos (4)
- GASOLINA
- GASOLINA ADITIVADA
- DIESEL S10
- ETANOL

### Preços (12)
- Combinações de postos e produtos
- Preços de venda e compra
- Datas de coleta
- Bandeiras

## 🧪 Testes para Fazer

### Teste 1: Conectividade
1. Acesse http://localhost:8000/health
2. Deve retornar: `{"status": "healthy", "message": "API funcionando"}`

### Teste 2: API Endpoints
```bash
# Postos
curl http://localhost:8000/gas-stations

# Produtos
curl http://localhost:8000/products

# Preços
curl http://localhost:8000/fuel-prices

# Login
curl -X POST http://localhost:8000/auth/token \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"admin123"}'
```

### Teste 3: Frontend
1. Acesse http://localhost:3000/frontend.html
2. Faça login
3. Verifique se os dados aparecem
4. Teste os filtros
5. Verifique a responsividade

## 🎨 Funcionalidades do Frontend

### ✅ Interface Visual
- Design moderno e responsivo
- Cores atrativas e gradientes
- Animações suaves
- Cards com estatísticas

### ✅ Interatividade
- Login com feedback visual
- Filtros em tempo real
- Botões de atualização
- Estados de loading

### ✅ Dados
- Tabelas organizadas
- Informações completas
- Formatação adequada
- Relacionamentos visíveis

## 🔧 Solução de Problemas

### API não responde
```bash
# Verificar se está rodando
netstat -an | findstr :8000

# Reiniciar API
python run_api.py
```

### Frontend não carrega
```bash
# Verificar se está rodando
netstat -an | findstr :3000

# Reiniciar frontend
python serve_frontend.py
```

### Erro de CORS
- O frontend já está configurado para lidar com CORS
- Se houver problemas, verifique se ambos os servidores estão rodando

### Dados não aparecem
1. Verifique se fez login
2. Verifique se a API está respondendo
3. Abra o console do navegador (F12) para ver erros

## 📱 Responsividade

### Desktop
- Layout em grid
- Tabelas completas
- Todos os recursos visíveis

### Tablet
- Layout adaptado
- Tabelas com scroll
- Botões maiores

### Mobile
- Layout vertical
- Tabelas responsivas
- Interface touch-friendly

## 🎉 Demonstração Completa

### O que foi implementado:
- ✅ API RESTful completa
- ✅ Banco de dados SQLite
- ✅ Autenticação JWT
- ✅ Frontend moderno
- ✅ Filtros funcionais
- ✅ Design responsivo
- ✅ Dados de exemplo
- ✅ Documentação completa

### Tecnologias utilizadas:
- **Backend**: Python, SQLite, HTTP Server
- **Frontend**: HTML5, CSS3, JavaScript ES6+
- **API**: RESTful com JSON
- **Autenticação**: JWT simples
- **Design**: CSS Grid, Flexbox, Gradientes

## 🚀 Próximos Passos

1. **Explore o código** para entender a implementação
2. **Teste todas as funcionalidades** do frontend
3. **Experimente os filtros** com diferentes valores
4. **Verifique a responsividade** em diferentes dispositivos
5. **Analise a estrutura** do projeto

**A demonstração está 100% funcional e pronta para apresentação!** 🎯
