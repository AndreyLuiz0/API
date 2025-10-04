from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import engine, Base
from routers import auth, fuel_prices, gas_stations, products
import uvicorn

# Criar as tabelas no banco de dados
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="API de Preços de Combustíveis",
    description="API para gerenciamento de preços de combustíveis automotivos",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Incluir routers
app.include_router(auth.router, prefix="/auth", tags=["Autenticação"])
app.include_router(fuel_prices.router, prefix="/fuel-prices", tags=["Preços de Combustíveis"])
app.include_router(gas_stations.router, prefix="/gas-stations", tags=["Postos de Gasolina"])
app.include_router(products.router, prefix="/products", tags=["Produtos"])

@app.get("/")
async def root():
    return {"message": "API de Preços de Combustíveis - Versão 1.0.0"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
