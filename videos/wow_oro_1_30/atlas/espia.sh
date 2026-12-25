# avisa cuando la cola lleve N renders: bash espia.sh N
until [ "$(grep -c por_segundo render/ritmo.json)" -ge "$1" ] || grep -aq "cola: listo" _render_cola.log; do sleep 5; done; python -c "
import json;d=json.load(open('render/ritmo.json'));print({k:(v['toma_s'],v['render_s'],v['por_segundo'],v['ok']) for k,v in d.items()})"
