export PYTHONUTF8=1
S=videos/tes_nivel_mal/atlas/sacar_modelos.py; G=videos/_kit_atlas3d/modelos_tes/armadura_hierro.glb
python -I -X utf8 $S armadura_hierro | tail -c 1500
[ -f $G ] || { sed -i 's#"meshes/armor/iron/male/" + x for x in ("cuirasslight_1.nif"#"meshes/armor/iron/f/" + x for x in ("cuirassheavy_1.nif"#' $S; python -I -X utf8 $S armadura_hierro | tail -c 1500; }
ls -la $G
