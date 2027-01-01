const SHELL='pe-current-shell-v8-1',MODULES='pe-current-modules';
const assets=['./','index.html','reader.html','mock.html','rapid.html','notes.html','favicon.svg','manifest.json','quizzes-data.js','quizzes.json','search-index.js','questions-bank.js'];
const libs=["https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.min.js","https://unpkg.com/pdf-lib@1.17.1/dist/pdf-lib.min.js","https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.worker.min.js"];
self.addEventListener('install',e=>e.waitUntil((async()=>{
 const cache=await caches.open(SHELL);
 await cache.addAll(assets);
 await Promise.allSettled(libs.map(url=>cache.add(new Request(url,{mode:'cors',credentials:'omit'}))));
 await self.skipWaiting();
})()));
self.addEventListener('activate',e=>e.waitUntil((async()=>{
 for(const name of await caches.keys())if(name==='priyadarshi-edutech-v7'||(name.startsWith('pe-current-shell-')&&name!==SHELL))await caches.delete(name);
 await self.clients.claim();
})()));
self.addEventListener('fetch',e=>{
 const req=e.request,url=new URL(req.url);
 if(req.method!=='GET'||(!req.url.startsWith(self.registration.scope)&&!libs.includes(req.url)))return;
 e.respondWith((async()=>{
 const key=url.origin===location.origin?url.origin+url.pathname:req.url;
 const shell=await caches.open(SHELL),modules=await caches.open(MODULES);
 const saved=await modules.match(key);
 try{
  const res=await fetch(req);
  if(!res.ok&&saved)return saved;
  if(res.status===200&&(saved||libs.includes(key)||assets.some(a=>new URL(a,self.registration.scope).href===key))){
    await (saved?modules:shell).put(key,res.clone()).catch(()=>{});
  }
  return res;
 }catch{
  return saved||await shell.match(key)||Response.error();
 }
 })());
});