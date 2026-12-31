const db2=require_db2(), DL=require_DBCreatureList(), LF=require_listfile(); const o=[];
await DL.initialize_creature_list();
const D=await db2.CreatureDisplayInfo.getAllRows(), X=await db2.CreatureDisplayInfoExtra.getAllRows(), M=await db2.CreatureModelData.getAllRows();
const kf=new Map(); for(const p of ['creature/humanfemalekid/humanfemalekid.m2','creature/humanfemalekid2/humanfemalekid2.m2','creature/humanfemalekid/humanfemalekid_hd.m2']){const i=LF.getByFilename(p); o.push([p,i]); if(i) kf.set(i,p.split('/').pop());}
for(const i of [2029,7029]){const d=D.get(i); o.push([i,d&&{m:d.ModelID,x:d.ExtendedDisplayInfoID,f:M.get(d.ModelID)?.FileDataID,ex:X.get(d.ExtendedDisplayInfoID)}]);}
const nom=new Map(); const hf=[]; for(const c of DL.get_all_creatures().values()){ if(!nom.has(c.displayID)) nom.set(c.displayID,c.name+' '+c.always_items.length); const d=D.get(c.displayID), e=d&&X.get(d.ExtendedDisplayInfoID); if(e&&e.DisplayRaceID===1&&e.DisplaySexID===1) hf.push(c.name+'|'+c.displayID+'|'+c.always_items.length); }
const ms=new Map(); for(const [i,m] of M) if(kf.has(m.FileDataID)) ms.set(i,kf.get(m.FileDataID));
for(const [i,d] of D) if(ms.has(d.ModelID)) o.push([i,ms.get(d.ModelID),nom.get(i)||'',d.CreatureModelScale,d.TextureVariationFileDataID]);
window.__D=D; window.__X=X; window.__M=M; o.push(hf.length); o.push(...hf); return o;
