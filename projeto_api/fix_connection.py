#!/usr/bin/env python3
"""
Script para corrigir problemas de conexão entre frontend e API
"""

import subprocess
import time
import os
import sys
import signal
import psutil

def kill_process_on_port(port):
    """Mata processos que estão usando uma porta específica"""
    try:
        for proc in psutil.process_iter(['pid', 'name', 'connections']):
            try:
                for conn in proc.info['connections'] or []:
                    if conn.laddr.port == port:
                        print(f"🔄 Matando processo {proc.info['pid']} na porta {port}")
                        proc.kill()
                        time.sleep(1)
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                pass
    except Exception as e:
        print(f"⚠️ Erro ao matar processos na porta {port}: {e}")

def check_port(port):
    """Verifica se uma porta está em uso"""
    try:
        import socket
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        result = sock.connect_ex(('localhost', port))
        sock.close()
        return result == 0
    except:
        return False

def main():
    """Função principal para corrigir conexões"""
    print("🔧 Corrigindo problemas de conexão...")
    
    # Matar processos nas portas 8000 e 3000
    print("\n1. 🧹 Limpando portas...")
    kill_process_on_port(8000)
    kill_process_on_port(3000)
    
    # Aguardar um pouco
    time.sleep(2)
    
    # Verificar se as portas estão livres
    print("\n2. 🔍 Verificando portas...")
    if check_port(8000):
        print("   ⚠️ Porta 8000 ainda em uso")
    else:
        print("   ✅ Porta 8000 livre")
    
    if check_port(3000):
        print("   ⚠️ Porta 3000 ainda em uso")
    else:
        print("   ✅ Porta 3000 livre")
    
    print("\n3. 🚀 Iniciando API...")
    try:
        # Iniciar API em background
        api_process = subprocess.Popen([sys.executable, "run_api.py"], 
                                     stdout=subprocess.PIPE, 
                                     stderr=subprocess.PIPE)
        time.sleep(3)
        
        # Verificar se API está rodando
        if check_port(8000):
            print("   ✅ API iniciada com sucesso")
        else:
            print("   ❌ Falha ao iniciar API")
            return
    except Exception as e:
        print(f"   ❌ Erro ao iniciar API: {e}")
        return
    
    print("\n4. 🌐 Iniciando Frontend...")
    try:
        # Iniciar frontend em background
        frontend_process = subprocess.Popen([sys.executable, "serve_frontend.py"], 
                                          stdout=subprocess.PIPE, 
                                          stderr=subprocess.PIPE)
        time.sleep(2)
        
        # Verificar se frontend está rodando
        if check_port(3000):
            print("   ✅ Frontend iniciado com sucesso")
        else:
            print("   ❌ Falha ao iniciar frontend")
            return
    except Exception as e:
        print(f"   ❌ Erro ao iniciar frontend: {e}")
        return
    
    print("\n5. 🧪 Testando conexões...")
    
    # Testar API
    try:
        import urllib.request
        response = urllib.request.urlopen('http://localhost:8000/health')
        data = response.read().decode()
        print("   ✅ API respondendo")
    except Exception as e:
        print(f"   ❌ API não responde: {e}")
        return
    
    # Testar Frontend
    try:
        response = urllib.request.urlopen('http://localhost:3000/frontend.html')
        if response.status == 200:
            print("   ✅ Frontend respondendo")
        else:
            print(f"   ❌ Frontend com erro: {response.status}")
            return
    except Exception as e:
        print(f"   ❌ Frontend não responde: {e}")
        return
    
    print("\n" + "="*60)
    print("🎉 PROBLEMA RESOLVIDO!")
    print("="*60)
    
    print("\n🌐 URLs Disponíveis:")
    print("   Frontend: http://localhost:3000/frontend.html")
    print("   API: http://localhost:8000")
    print("   Health Check: http://localhost:8000/health")
    
    print("\n🔑 Credenciais:")
    print("   Usuário: admin")
    print("   Senha: admin123")
    
    print("\n📋 Próximos Passos:")
    print("   1. Abra http://localhost:3000/frontend.html")
    print("   2. Faça login com admin/admin123")
    print("   3. A conexão com a API deve funcionar agora!")
    
    print("\n🛑 Para parar os servidores, pressione Ctrl+C")
    
    try:
        # Manter os processos rodando
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n\n🛑 Parando servidores...")
        try:
            api_process.terminate()
            frontend_process.terminate()
        except:
            pass
        print("✅ Servidores parados!")

if __name__ == "__main__":
    main()
