export PYTHONUTF8=1
python -I -X utf8 videos/tes_nivel_mal/atlas/sacar_modelos.py guerrero_espada guerrero_arco armadura_acero armadura_elfica gigante > videos/tes_nivel_mal/atlas/rev/cuerpos.log 2>&1
cd videos/tes_nivel_mal/atlas; for q in "guerrero_espada 0 .34 .56" "guerrero_arco 0 .5" "armadura_acero 0 .5" "gigante 0 1.0 1.38"; do set -- $q; python mira_pose.py rev/_m_$1.png $q; done
