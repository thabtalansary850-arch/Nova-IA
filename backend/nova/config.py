import os
from dotenv import load_dotenv
load_dotenv()
class Settings:
    app_name=os.getenv('NOVA_APP_NAME','NOVA AI')
    env=os.getenv('NOVA_ENV','development')
    database_path=os.getenv('NOVA_DATABASE_PATH','./data/nova.sqlite3')
    api_key=os.getenv('NOVA_API_KEY','')
    model_base_url=os.getenv('NOVA_MODEL_BASE_URL','').rstrip('/')
    model_name=os.getenv('NOVA_MODEL_NAME','')
    model_api_key=os.getenv('NOVA_MODEL_API_KEY','')
    search_api_key=os.getenv('NOVA_SEARCH_API_KEY','')
    cors_origins=[x.strip() for x in os.getenv('NOVA_CORS_ORIGINS','http://localhost:8000').split(',') if x.strip()]
settings=Settings()
