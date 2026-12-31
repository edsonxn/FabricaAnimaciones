const L=require_DBCreatureList().get_all_creatures(); const o=[];
for(const [id,n,d,a] of [[9900639,'v_edwin',2029,[5191,5191]],[9900640,'v_nina_a',80,[]],[9900641,'v_nina_b',344,[]],[9900642,'v_nina_c',257,[]],[9900700,'v_edwin_sin',2029,[]]]) L.set(id,{id,name:n,displayID:d,always_items:a});
return L.size;
