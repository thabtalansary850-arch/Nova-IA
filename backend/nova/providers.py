import httpx
from .config import settings
async def generate_reply(messages):
    if not (settings.model_base_url and settings.model_name and settings.model_api_key): return None
    url=settings.model_base_url
    if not url.endswith('/chat/completions'): url+='/chat/completions'
    async with httpx.AsyncClient(timeout=60) as client:
        response=await client.post(url,headers={'Authorization':f'Bearer {settings.model_api_key}'},json={'model':settings.model_name,'messages':messages,'temperature':0.6})
        response.raise_for_status(); data=response.json()
    return data['choices'][0]['message']['content']
async def web_search(query):
    if not settings.search_api_key: return {'enabled':False,'message':'أضف مفتاح NOVA_SEARCH_API_KEY على الخادم لتفعيل البحث.','results':[]}
    async with httpx.AsyncClient(timeout=25) as client:
        response=await client.post('https://api.tavily.com/search',json={'api_key':settings.search_api_key,'query':query,'max_results':5})
        response.raise_for_status(); data=response.json()
    return {'enabled':True,'results':[{'title':x.get('title'),'url':x.get('url'),'content':x.get('content')} for x in data.get('results',[])]}
