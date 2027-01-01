import uuid
from fastapi import FastAPI,Header,HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel,Field
from .config import settings
from . import store
from .core import chat
from .providers import web_search
app=FastAPI(title='NOVA CORE API',version='0.1.0',description='Private orchestration, memory and skills foundation.')
app.add_middleware(CORSMiddleware,allow_origins=settings.cors_origins,allow_credentials=False,allow_methods=['GET','POST'],allow_headers=['Authorization','Content-Type'])
@app.on_event('startup')
def startup(): store.init_db()
def authorize(authorization):
    if settings.api_key and authorization != 'Bearer '+settings.api_key: raise HTTPException(status_code=401,detail='Invalid API key')
class ChatInput(BaseModel):
    message:str=Field(min_length=1,max_length=12000)
    conversation_id:str|None=None
class SearchInput(BaseModel): query:str=Field(min_length=2,max_length=500)
class SkillInput(BaseModel):
    id:str=Field(min_length=2,max_length=80,pattern=r'^[a-z0-9][a-z0-9_-]*$')
    name:str=Field(min_length=2,max_length=100)
    description:str=Field(min_length=5,max_length=500)
    instructions:str=Field(min_length=10,max_length=8000)
class ImprovementInput(BaseModel):
    title:str=Field(min_length=3,max_length=160)
    rationale:str=Field(min_length=5,max_length=2000)
@app.get('/api/health')
def health(): return {'ok':True,'service':'NOVA CORE','version':'0.1.0','model_connected':bool(settings.model_base_url and settings.model_name and settings.model_api_key),'search_connected':bool(settings.search_api_key)}
@app.post('/api/chat')
async def chat_endpoint(body:ChatInput,authorization:str|None=Header(default=None)):
    authorize(authorization); return await chat(body.conversation_id or str(uuid.uuid4()),body.message)
@app.get('/api/memory/{conversation_id}')
def memory(conversation_id:str,authorization:str|None=Header(default=None)):
    authorize(authorization); return {'conversation_id':conversation_id,'messages':store.get_history(conversation_id,100)}
@app.get('/api/skills')
def skills(authorization:str|None=Header(default=None)):
    authorize(authorization); return {'skills':store.list_skills()}
@app.post('/api/skills/propose')
def propose_skill(body:SkillInput,authorization:str|None=Header(default=None)):
    authorize(authorization); store.propose_skill(body.id,body.name,body.description,body.instructions); return {'status':'pending_review','message':'تم حفظ المهارة للمراجعة؛ لم تُشغّل تعليماتها.'}
@app.post('/api/skills/{skill_id}/approve')
def approve_skill(skill_id:str,authorization:str|None=Header(default=None)):
    authorize(authorization)
    if not store.set_skill_status(skill_id,'approved'): raise HTTPException(status_code=404,detail='Skill not found')
    return {'status':'approved','skill_id':skill_id}
@app.post('/api/search')
async def search(body:SearchInput,authorization:str|None=Header(default=None)):
    authorize(authorization)
    try: return await web_search(body.query)
    except Exception as exc: raise HTTPException(status_code=502,detail='Search provider error: '+type(exc).__name__)
@app.get('/api/improvements')
def improvements(authorization:str|None=Header(default=None)):
    authorize(authorization); return {'proposals':store.list_improvements()}
@app.post('/api/improvements')
def improvement(body:ImprovementInput,authorization:str|None=Header(default=None)):
    authorize(authorization); item_id=store.add_improvement(body.title,body.rationale); return {'id':item_id,'status':'proposed','message':'اقتراح محفوظ؛ لا يتم تعديل الشيفرة أو نشرها تلقائيًا.'}
