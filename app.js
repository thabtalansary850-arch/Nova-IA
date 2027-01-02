const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
const labels={chat:"المحادثة",self:"التطوير الذاتي",lab:"مختبر التعلّم",code:"استوديو البرمجة",creative:"الاستوديو الإبداعي",projects:"المشاريع",settings:"الإعدادات"};
function toast(t){const el=$("#toast");el.textContent=t;el.classList.add("show");setTimeout(()=>el.classList.remove("show"),2600)}
function showView(name){$$(".view").forEach(v=>v.classList.remove("active"));$("#view-"+name)?.classList.add("active");$$(".nav-item[data-view]").forEach(b=>b.classList.toggle("active",b.dataset.view===name));$("#crumb").textContent=labels[name]||"NOVA AI";$("#sidebar").classList.remove("open");}
$$(".nav-item[data-view]").forEach(b=>b.addEventListener("click",()=>showView(b.dataset.view)));
$("#openSide").onclick=()=>$("#sidebar").classList.add("open");$("#closeSide").onclick=()=>$("#sidebar").classList.remove("open");
const messages=$("#messages"), welcome=$("#welcome"), prompt=$("#prompt");
function addMessage(role,text){const el=document.createElement("div");el.className="message "+role;el.textContent=text;messages.append(el);welcome.style.display="none";return el}
const API_URL_KEY="novaApiBaseUrl", API_TOKEN_KEY="novaApiToken";
let conversationId=localStorage.getItem("novaConversationId")||crypto.randomUUID();
localStorage.setItem("novaConversationId",conversationId);
const apiBase=()=>((localStorage.getItem(API_URL_KEY)||"").trim().replace(/\\/$/,""));
const apiHeaders=()=>{const token=sessionStorage.getItem(API_TOKEN_KEY)||"";return {"Content-Type":"application/json",...(token?{"Authorization":"Bearer "+token}:{})}};
async function checkApi(){
 const base=apiBase(), badge=$("#apiStatusBadge"), info=$("#apiStatusText");
 if(!base){badge.textContent="غير مضبوط";info.textContent="أدخل رابط خادم NOVA CORE بعد نشره.";return false}
 try{const r=await fetch(base+"/api/health",{headers:apiHeaders()});if(!r.ok)throw new Error("HTTP "+r.status);const d=await r.json();badge.textContent=d.model_connected?"النموذج متصل":"الخادم متصل بلا نموذج";info.textContent=d.model_connected?"NOVA CORE متصل بنموذج لغوي.": "الخادم يعمل، لكن إعدادات النموذج غير مكتملة.";return !!d.model_connected}
 catch(e){badge.textContent="غير متصل";info.textContent="تعذر الوصول إلى الخادم. تحقق من الرابط والنشر وCORS.";return false}
}
async function reply(text){
 const base=apiBase();
 if(!base){addMessage("nova","واجهة NOVA جاهزة، لكن خادم NOVA CORE غير منشور أو لم يُضف رابطه في الإعدادات. انشر مجلد backend على خدمة تدعم Python، ثم أضف رابط الخادم هنا.");return}
 const pending=addMessage("nova","NOVA يفكر...");
 try{
  const r=await fetch(base+"/api/chat",{method:"POST",headers:apiHeaders(),body:JSON.stringify({message:text,conversation_id:conversationId})});
  const d=await r.json().catch(()=>({}));
  if(!r.ok)throw new Error(d.detail||("HTTP "+r.status));
  pending.textContent=d.answer||"وصل رد فارغ من الخادم.";
 }catch(e){pending.textContent="ما قدرت أتصل بعقل NOVA CORE. السبب: "+e.message+" — تأكد من نشر الخادم وإعداد CORS ورابط API.";}
}
$("#chatForm").addEventListener("submit",e=>{e.preventDefault();const t=prompt.value.trim();if(!t)return;addMessage("user",t);prompt.value="";reply(t)});
$$(".suggestion").forEach(b=>b.onclick=()=>{prompt.value=b.dataset.prompt;prompt.focus()});
$("#newChat").onclick=()=>{messages.innerHTML="";welcome.style.display="block";showView("chat");prompt.value="";conversationId=crypto.randomUUID();localStorage.setItem("novaConversationId",conversationId);};
$("#fileInput").onchange=e=>{const fs=[...e.target.files];$("#fileName").textContent=fs.length?fs.map(f=>f.name).join("، "):"";if(fs.length)toast("تم اختيار الملفات. افتح مختبر التعلّم لتحضيرها.");};
const lab=$("#labFiles"), labList=$("#labList");function addFiles(files){[...files].forEach(f=>{const row=document.createElement("div");row.className="file-item";const name=document.createElement("span");name.textContent=f.name;const size=document.createElement("small");size.textContent=(f.size/1024/1024).toFixed(2)+" MB";row.append(name,size);labList.append(row)});if(files.length)toast("تمت إضافة "+files.length+" ملف للتحضير المحلي.");}
lab.onchange=e=>addFiles(e.target.files);const dz=$("#dropzone");["dragenter","dragover"].forEach(ev=>dz.addEventListener(ev,e=>{e.preventDefault();dz.style.borderColor="#eee"}));["dragleave","drop"].forEach(ev=>dz.addEventListener(ev,e=>{e.preventDefault();dz.style.borderColor="#555"}));dz.addEventListener("drop",e=>addFiles(e.dataTransfer.files));
let devEntries=[];$$(".action").forEach(b=>b.onclick=()=>{let msg=b.dataset.action==="audit"?"تم إنشاء مهمة مراجعة أولية. يلزم فحص الشيفرة وربط بيئة اختبار.":b.dataset.action==="improve"?"اقتراح تحسين: ربط مزوّد AI من خلال خادم آمن، وإضافة اختبارات قبل اعتماد التغييرات.":"لا توجد تغييرات معتمدة حتى الآن.";devEntries.unshift({msg,date:new Date().toLocaleString("ar")});$("#devLog").innerHTML="";devEntries.forEach(x=>{const d=document.createElement("div");d.className="file-item";const s=document.createElement("span");s.textContent=x.msg;const tm=document.createElement("small");tm.textContent=x.date;d.append(s,tm);$("#devLog").append(d)});toast("تم تحديث سجل التطوير");});
let projects=JSON.parse(localStorage.getItem("novaProjects")||"[]");function renderProjects(){const box=$("#projectList");box.innerHTML="";if(!projects.length){box.textContent="لا توجد مشاريع محفوظة.";box.className="log-empty";return}box.className="project-list";projects.forEach(p=>{const d=document.createElement("div");d.className="project-card";const b=document.createElement("b");b.textContent=p.name;const q=document.createElement("p");q.textContent=p.desc;d.append(b,q);box.append(d)})}renderProjects();
$("#saveProject").onclick=()=>{const name=$("#projectName").value.trim(),desc=$("#projectDesc").value.trim();if(!name){toast("اكتب اسم المشروع أولًا");return}projects.unshift({name,desc});localStorage.setItem("novaProjects",JSON.stringify(projects));$("#projectName").value="";$("#projectDesc").value="";renderProjects();toast("تم حفظ المشروع على هذا الجهاز")};
$("#themeBtn").onclick=()=>{document.body.classList.toggle("light");$("#darkToggle").checked=!document.body.classList.contains("light")};$("#darkToggle").onchange=e=>document.body.classList.toggle("light",!e.target.checked);
$("#saveToggle").onchange=e=>toast(e.target.checked?"تم تفعيل الحفظ المحلي للمشاريع":"تنبيه: المشاريع الحالية تبقى في تخزين المتصفح");
prompt.addEventListener("keydown",e=>{if(e.key==="Enter"&&!e.shiftKey){e.preventDefault();$("#chatForm").requestSubmit()}});

const baseInput=$("#apiBaseUrl"), tokenInput=$("#apiToken");
if(baseInput)baseInput.value=localStorage.getItem(API_URL_KEY)||"";
if($("#connectApi"))$("#connectApi").onclick=async()=>{const value=baseInput.value.trim().replace(/\\/$/,"");if(!value){toast("أدخل رابط الخادم أولًا");return}localStorage.setItem(API_URL_KEY,value);if(tokenInput.value.trim())sessionStorage.setItem(API_TOKEN_KEY,tokenInput.value.trim());else sessionStorage.removeItem(API_TOKEN_KEY);await checkApi();toast("تم حفظ إعدادات الاتصال على هذا المتصفح");};
checkApi();
