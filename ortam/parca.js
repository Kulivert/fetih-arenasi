const fs=require('fs'),z=require('zlib');global.self=global;const K=process.argv[2];
for(const f of['img','img2','img3','img4','ter','ferman','menu','map22','bank'])require(K+'/data/'+f+'.js');
const g=s=>z.gzipSync(Buffer.from(s)).length;
const yaz=(ad,o,d=0)=>{if(typeof o=='string'){if(o.length>3000)console.log(ad.padEnd(22),String(o.length).padStart(8),'gz',String(g(o)).padStart(7),o.slice(0,14));return}
 if(Array.isArray(o)){if(d<4&&o.length<40)o.forEach((x,i)=>yaz(ad+'['+i+']',x,d+1));else console.log(ad.padEnd(22),'dizi',o.length,JSON.stringify(o).length)}
 else if(o&&typeof o=='object'){if(d<4)for(const k in o)yaz(ad+'.'+k,o[k],d+1)}};
for(const k of['img','img2','img3','img4','ter','fer','menu','map22'])yaz(k,self.FA_D[k]);
const b=self.FA_D.bank;for(const k in b)console.log('bank.'+k,Array.isArray(b[k])?b[k].length+' öğe':typeof b[k],JSON.stringify(b[k]).length);
