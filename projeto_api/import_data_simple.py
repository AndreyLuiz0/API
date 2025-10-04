import csv
from sqlalchemy.orm import Session
from database import SessionLocal, engine
from models import User, GasStation, Product, FuelPrice
from services.auth_service import get_password_hash
from datetime import datetime

def import_csv_data():
    """Importa dados do CSV para o banco de dados (versão simplificada)"""
    
    # Criar tabelas
    from database import Base
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    
    try:
        # Ler arquivo CSV
        print("Lendo arquivo CSV...")
        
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
        gas_stations_data = {}
        products_data = {}
        fuel_prices_data = []
        
        with open("Preços semestrais - AUTOMOTIVOS_2025.01.csv", "r", encoding="utf-8") as file:
            reader = csv.DictReader(file, delimiter=";")
            
            for row in reader:
                # Processar posto de gasolina
                cnpj = row['CNPJ da Revenda']
                if cnpj not in gas_stations_data:
                    gas_stations_data[cnpj] = {
                        'cnpj': cnpj,
                        'name': row['Revenda'],
                        'street': row['Nome da Rua'],
                        'number': row['Numero Rua'] if row['Numero Rua'] else None,
                        'complement': row['Complemento'] if row['Complemento'] else None,
                        'neighborhood': row['Bairro'],
                        'zip_code': row['Cep'],
                        'region': row['Regiao - Sigla'],
                        'state': row['Estado - Sigla'],
                        'city': row['Municipio']
                    }
                
                # Processar produto
                product_name = row['Produto']
                if product_name not in products_data:
                    products_data[product_name] = {
                        'name': product_name,
                        'unit_of_measure': row['Unidade de Medida']
                    }
                
                # Processar preço
                try:
                    collection_date = datetime.strptime(row['Data da Coleta'], '%d/%m/%Y').date()
                    sale_price = float(row['Valor de Venda'].replace(',', '.'))
                    purchase_price = float(row['Valor de Compra'].replace(',', '.')) if row['Valor de Compra'] else None
                    
                    fuel_prices_data.append({
                        'cnpj': cnpj,
                        'product_name': product_name,
                        'collection_date': collection_date,
                        'sale_price': sale_price,
                        'purchase_price': purchase_price,
                        'brand': row['Bandeira'] if row['Bandeira'] else None
                    })
                except Exception as e:
                    print(f"Erro ao processar preço: {e}")
                    continue
        
        # Criar postos de gasolina
        gas_stations_created = 0
        for cnpj, data in gas_stations_data.items():
            existing_station = db.query(GasStation).filter(GasStation.cnpj == cnpj).first()
            if not existing_station:
                gas_station = GasStation(**data)
                db.add(gas_station)
                gas_stations_created += 1
        
        db.commit()
        print(f"Postos de gasolina criados: {gas_stations_created}")
        
        # Criar produtos
        products_created = 0
        for name, data in products_data.items():
            existing_product = db.query(Product).filter(Product.name == name).first()
            if not existing_product:
                product = Product(**data)
                db.add(product)
                products_created += 1
        
        db.commit()
        print(f"Produtos criados: {products_created}")
        
        # Obter mapeamentos
        gas_stations_map = {gs.cnpj: gs.id for gs in db.query(GasStation).all()}
        products_map = {p.name: p.id for p in db.query(Product).all()}
        
        # Criar preços de combustíveis
        fuel_prices_created = 0
        for price_data in fuel_prices_data:
            try:
                fuel_price = FuelPrice(
                    gas_station_id=gas_stations_map[price_data['cnpj']],
                    product_id=products_map[price_data['product_name']],
                    collection_date=price_data['collection_date'],
                    sale_price=price_data['sale_price'],
                    purchase_price=price_data['purchase_price'],
                    brand=price_data['brand']
                )
                db.add(fuel_price)
                fuel_prices_created += 1
                
                # Commit a cada 1000 registros
                if fuel_prices_created % 1000 == 0:
                    db.commit()
                    print(f"Processados {fuel_prices_created} preços...")
                    
            except Exception as e:
                print(f"Erro ao criar preço: {e}")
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
