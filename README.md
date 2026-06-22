# Desafio b2bflow: Integração Supabase + Z-API 🚀

Este projeto é um script em Python desenvolvido para o desafio de estágio da b2bflow. Ele busca contatos cadastrados em um banco de dados Supabase e envia mensagens personalizadas no WhatsApp através da Z-API.

## 🛠️ Tecnologias Utilizadas
- Python 3
- Supabase (Database)
- Z-API (WhatsApp API)
- Biblioteca `requests` e `supabase-py`

## ⚙️ Setup da Tabela (Supabase)
Crie uma tabela chamada `contacts` no seu projeto Supabase com as seguintes colunas:
- `id` (int/uuid, PK)
- `name` (text) - Nome do contato
- `phone` (text) - Número do WhatsApp com DDI + DDD (Ex: 5511999999999)

## 🔑 Variáveis de Ambiente
Crie um arquivo `.env` na raiz do projeto contendo as seguintes chaves:
```env
SUPABASE_URL=sua_url_do_supabase
SUPABASE_KEY=sua_anon_key_do_supabase
ZAPI_INSTANCE=seu_instance_id_da_zapi
ZAPI_TOKEN=seu_instance_token_da_zapi
ZAPI_CLIENT_TOKEN=seu_client_token_de_seguranca