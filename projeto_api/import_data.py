import pandas as pd
from sqlalchemy.orm import Session
from database import SessionLocal, engine
from models import User, GasStation, Product, FuelPrice
from services.auth_service import get_password_hash
import os

def import_csv_data():
    """Importa dados do CSV para o banco de dados"""
    
    # Criar tabelas
    from database import Base
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    
    try:
        # Ler arquivo CSV
        print("Lendo arquivo CSV...")
        df = pd.read_csv("Preços semestrais - AUTOMOTIVOS_2025.01.csv", sep=";", encoding="utf-8")
        
        # Limpar e preparar dados
        print("Preparando dados...")
        
        # Criar usuário admin padrão
        admin_user = db.query(User).filter(User.username == "admin").first()
        if not admin_user:
            admin_user = User(
                username="admin",
                email="admin@fuelapi.com",
                hashed_password=get_password_hash("admin123"),
                is_admin=True
            )
            db.add(admin_user)
            db.commit()
            print("Usuário admin criado")
        
        # Processar postos de gasolina
        print("Processando postos de gasolina...")
        gas_stations_data = df[['CNPJ da Revenda', 'Revenda', 'Nome da Rua', 'Numero Rua', 
                               'Complemento', 'Bairro', 'Cep', 'Regiao - Sigla', 'Estado - Sigla', 'Municipio']].drop_duplicates()
        
        gas_stations_created = 0
        for _, row in gas_stations_data.iterrows():
            existing_station = db.query(GasStation).filter(GasStation.cnpj == row['CNPJ da Revenda']).first()
            if not existing_station:
                gas_station = GasStation(
                    cnpj=row['CNPJ da Revenda'],
                    name=row['Revenda'],
                    street=row['Nome da Rua'],
                    number=row['Numero Rua'] if pd.notna(row['Numero Rua']) else None,
                    complement=row['Complemento'] if pd.notna(row['Complemento']) else None,
                    neighborhood=row['Bairro'],
                    zip_code=row['Cep'],
                    region=row['Regiao - Sigla'],
                    state=row['Estado - Sigla'],
                    city=row['Municipio']
                )
                db.add(gas_station)
                gas_stations_created += 1
        
        db.commit()
        print(f"Postos de gasolina criados: {gas_stations_created}")
        
        # Processar produtos
        print("Processando produtos...")
        products_data = df[['Produto', 'Unidade de Medida']].drop_duplicates()
        
        products_created = 0
        for _, row in products_data.iterrows():
            existing_product = db.query(Product).filter(Product.name == row['Produto']).first()
            if not existing_product:
                product = Product(
                    name=row['Produto'],
                    unit_of_measure=row['Unidade de Medida']
                )
                db.add(product)
                products_created += 1
        
        db.commit()
        print(f"Produtos criados: {products_created}")
        
        # Processar preços de combustíveis
        print("Processando preços de combustíveis...")
        fuel_prices_created = 0
        
        # Obter mapeamentos
        gas_stations_map = {gs.cnpj: gs.id for gs in db.query(GasStation).all()}
        products_map = {p.name: p.id for p in db.query(Product).all()}
        
        for _, row in df.iterrows():
            try:
                # Converter data
                collection_date = pd.to_datetime(row['Data da Coleta'], format='%d/%m/%Y').date()
                
                # Converter preços
                sale_price = float(str(row['Valor de Venda']).replace(',', '.'))
                purchase_price = float(str(row['Valor de Compra']).replace(',', '.')) if pd.notna(row['Valor de Compra']) else None
                
                fuel_price = FuelPrice(
                    gas_station_id=gas_stations_map[row['CNPJ da Revenda']],
                    product_id=products_map[row['Produto']],
                    collection_date=collection_date,
                    sale_price=sale_price,
                    purchase_price=purchase_price,
                    brand=row['Bandeira'] if pd.notna(row['Bandeira']) else None
                )
                db.add(fuel_price)
                fuel_prices_created += 1
                
                # Commit a cada 1000 registros para evitar problemas de memória
                if fuel_prices_created % 1000 == 0:
                    db.commit()
                    print(f"Processados {fuel_prices_created} preços...")
                    
            except Exception as e:
                print(f"Erro ao processar linha {_}: {e}")
                continue
        
        db.commit()
        print(f"Preços de combustíveis criados: {fuel_prices_created}")
        
        print("Importação concluída com sucesso!")
        
    except Exception as e:
        print(f"Erro durante a importação: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    import_csv_data()
