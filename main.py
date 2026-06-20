import os
import logging
import requests
from dotenv import load_dotenv
from supabase import create_client, Client

# Configuração de logs para boas práticas de monitoramento
logging.basicConfig(
    level=logging.INFO, 
    format='%(asctime)s - %(levelname)s - %(message)s'
)

# Carregar variáveis de ambiente do arquivo .env
load_dotenv()

# Credenciais
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
ZAPI_INSTANCE = os.getenv("ZAPI_INSTANCE")
ZAPI_TOKEN = os.getenv("ZAPI_TOKEN")
ZAPI_CLIENT_TOKEN = os.getenv("ZAPI_CLIENT_TOKEN")

def get_contacts(supabase: Client) -> list:
    """Busca até 3 contatos cadastrados na tabela 'contacts' do Supabase."""
    try:
        response = supabase.table('contacts').select('*').limit(3).execute()
        return response.data
    except Exception as e:
        logging.error(f"Erro ao buscar contatos no Supabase: {e}")
        return []

def send_whatsapp_message(phone: str, name: str):
    """Envia uma mensagem personalizada via Z-API."""
    # Rota padrão da Z-API para envio de texto
    url = f"https://api.z-api.io/instances/{ZAPI_INSTANCE}/token/{ZAPI_TOKEN}/send-text"
    
    headers = {
        "Client-Token": ZAPI_CLIENT_TOKEN,
        "Content-Type": "application/json"
    }
    
    message = f"Olá, {name} tudo bem com você?"
    
    payload = {
        "phone": phone,
        "message": message
    }
    
    try:
        response = requests.post(url, json=payload, headers=headers)
        response.raise_for_status() # Lança exceção se o status HTTP indicar erro
        logging.info(f"Mensagem enviada com sucesso para {name} ({phone})")
    except requests.exceptions.RequestException as e:
        logging.error(f"Erro na requisição para a Z-API ao enviar para {phone}: {e}")

def main():
    # Validação inicial de variáveis de ambiente
    if not all([SUPABASE_URL, SUPABASE_KEY, ZAPI_INSTANCE, ZAPI_TOKEN]):
        logging.error("Variáveis de ambiente ausentes. Configure o arquivo .env corretamente.")
        return

    # Inicializa o cliente do Supabase
    supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)
    
    logging.info("Iniciando busca de contatos no banco de dados...")
    contacts = get_contacts(supabase)
    
    if not contacts:
        logging.warning("Nenhum contato encontrado ou falha na conexão com o banco.")
        return

    logging.info(f"{len(contacts)} contato(s) retornado(s). Iniciando disparos...")
    
    for contact in contacts:
        phone = contact.get('phone')
        name = contact.get('name')
        
        if phone and name:
            send_whatsapp_message(phone, name)
        else:
            logging.warning(f"Dados incompletos ignorados: {contact}")
            
    logging.info("Fluxo de envio finalizado.")

if __name__ == "__main__":
    main()