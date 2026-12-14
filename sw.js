// Moja slova – radi bez interneta nakon prvog otvaranja
const V="slova-2.0";
const FILES=["./", "index.html", "manifest.json", "icons/icon-180.png", "icons/icon-192.png", "icons/icon-512.png", "icons/icon.svg", "icons/maskable-512.png", "a/f0.mp3", "a/f1.mp3", "a/f2.mp3", "a/f3.mp3", "a/f4.mp3", "a/f5.mp3", "a/k0.mp3", "a/k1.mp3", "a/k10.mp3", "a/k11.mp3", "a/k12.mp3", "a/k13.mp3", "a/k14.mp3", "a/k15.mp3", "a/k16.mp3", "a/k17.mp3", "a/k18.mp3", "a/k19.mp3", "a/k2.mp3", "a/k20.mp3", "a/k21.mp3", "a/k22.mp3", "a/k23.mp3", "a/k24.mp3", "a/k25.mp3", "a/k26.mp3", "a/k27.mp3", "a/k28.mp3", "a/k29.mp3", "a/k3.mp3", "a/k4.mp3", "a/k5.mp3", "a/k6.mp3", "a/k7.mp3", "a/k8.mp3", "a/k9.mp3", "a/l0.mp3", "a/l1.mp3", "a/l10.mp3", "a/l11.mp3", "a/l12.mp3", "a/l13.mp3", "a/l14.mp3", "a/l15.mp3", "a/l16.mp3", "a/l17.mp3", "a/l18.mp3", "a/l19.mp3", "a/l2.mp3", "a/l20.mp3", "a/l21.mp3", "a/l22.mp3", "a/l23.mp3", "a/l24.mp3", "a/l25.mp3", "a/l26.mp3", "a/l27.mp3", "a/l28.mp3", "a/l29.mp3", "a/l3.mp3", "a/l4.mp3", "a/l5.mp3", "a/l6.mp3", "a/l7.mp3", "a/l8.mp3", "a/l9.mp3", "a/miss.mp3", "a/n1.mp3", "a/n2.mp3", "a/n3.mp3", "a/n4.mp3", "a/n5.mp3", "a/n6.mp3", "a/no.mp3", "a/p0.mp3", "a/p1.mp3", "a/p2.mp3", "a/p3.mp3", "a/q1.mp3", "a/q2.mp3", "a/q3.mp3", "a/q4.mp3", "a/q5.mp3", "a/q6.mp3", "a/roll.mp3", "a/star.mp3", "a/w0.mp3", "a/w1.mp3", "a/w10.mp3", "a/w11.mp3", "a/w12.mp3", "a/w13.mp3", "a/w14.mp3", "a/w15.mp3", "a/w16.mp3", "a/w17.mp3", "a/w18.mp3", "a/w19.mp3", "a/w2.mp3", "a/w20.mp3", "a/w21.mp3", "a/w22.mp3", "a/w23.mp3", "a/w24.mp3", "a/w25.mp3", "a/w26.mp3", "a/w27.mp3", "a/w28.mp3", "a/w29.mp3", "a/w3.mp3", "a/w4.mp3", "a/w5.mp3", "a/w6.mp3", "a/w7.mp3", "a/w8.mp3", "a/w9.mp3", "a/win.mp3"];
self.addEventListener("install",e=>{e.waitUntil(caches.open(V).then(c=>c.addAll(FILES)).then(()=>self.skipWaiting()))});
self.addEventListener("activate",e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==V).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener("fetch",e=>{
  if(e.request.method!=="GET")return;
  e.respondWith(caches.match(e.request,{ignoreSearch:true}).then(r=>r||fetch(e.request).then(res=>{
    if(res&&(res.ok||res.type==="opaque")){const cp=res.clone();caches.open(V).then(c=>c.put(e.request,cp))}
    return res;
  }).catch(()=>caches.match("index.html"))));
});
