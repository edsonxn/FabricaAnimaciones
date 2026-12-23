# -*- coding: utf-8 -*-
"""Parche de la COPIA de wow.export (nunca de la instalación buena): la pestaña Creatures exporta el PNJ con lo que se ve en la vista previa
(armas, hombreras, casco, capa). wow.export 0.2.21 solo escribe el cuerpo. Correr una vez, antes de `puente.py abrir`."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from puente import APP
p = APP + "/src/app.js"
s = open(p, encoding="utf-8").read()
if "/*equipo*/" in s:
    sys.exit("ya estaba")
a = """              exporter.setGeosetMask(core.view.creatureViewerGeosets);
              if (active_renderer && core.view.config.modelsExportApplyPose"""
assert s.count(a) == 1, s.count(a)
s = s.replace(a, """              exporter.setGeosetMask(core.view.creatureViewerGeosets);
              { /*equipo*/ const CE = require_CharacterExporter(), ce = new CE(active_renderer, equipment_model_renderers, collection_model_renderers), N = { 5: 'Shoulder (R)', 6: 'Shoulder (L)', 1: 'Main-hand', 2: 'Off-hand', 0: 'Shield', 11: 'Head' }, eq = [], adj = {};
                for (const g of ce.get_equipment_geometry(false)) { const en = equipment_model_renderers.get(g.slot_id), co = collection_model_renderers.get(g.slot_id), did = (en || co).display_id, d = DBItemModels.getDisplayData(did, creature_extra_info?.DisplayRaceID, creature_extra_info?.DisplaySexID);
                  const i = g.slot_id === 30 ? 1 : g.is_collection_style ? (en ? en.renderers.length : 0) + co.renderers.indexOf(g.renderer) : en.renderers.findIndex((x) => x.renderer === g.renderer), t = d?.textures || [];
                  eq.push({ ...g, item_id: did, textures: [t[i] || t[0]], nombre: g.is_collection_style ? null : N[g.attachment_id] || 'Adjunto ' + g.attachment_id });
                  if (!g.is_collection_style) { const at = active_renderer.m2.getAttachmentById?.(g.attachment_id) || active_renderer.skelLoader?.getAttachmentById?.(g.attachment_id); if (at) adj[N[g.attachment_id] || g.attachment_id] = [at.position[0], at.position[2], -at.position[1]]; } }
                if (eq.length) exporter.setEquipmentModelsGLTF(eq); require('fs').mkdirSync(require('path').dirname(final_path), { recursive: true }); require('fs').writeFileSync(final_path + '.adj.json', JSON.stringify(adj)); }
              if (active_renderer && core.view.config.modelsExportApplyPose""")
b = "name: `${slot_name}_Item${item_id}`,"
assert s.count(b) >= 1
i = s.index(b, s.index("async _addEquipmentToGLTF"))
s = s[:i] + "name: `${equip.nombre || slot_name}_Item${item_id}`," + s[i + len(b):]
a = '          creature_equipment = build_creature_equipment(display_info.extendedDisplayInfoID, creature);\n          if (creature_equipment) {\n            const checklist'
assert s.count(a) == 1
s = s.replace(a, "          is_character_model = true;   /*wow.export lo pone después de vestirlo y por eso no viste a nadie*/\n" + a)
for a, b in (
    ('      for (const [slot_id, display_id] of npc_armor)\n        equipment.set(slot_id, { display_id });\n',
     '      for (const [slot_id, display_id] of npc_armor) {\n        equipment.set(slot_id, { display_id });\n        if (slot_id === 3) equipment.set(30, { display_id });   /*hombrera derecha: wow.export solo les pone la izquierda*/\n      }\n'),
    ('DBItemModels.getDisplayData(entry.display_id, race_id, gender_index);\n      if (!display?.models || display.models.length === 0)\n        continue;\n',
     'DBItemModels.getDisplayData(entry.display_id, race_id, gender_index);\n      if (display?.models && (slot_id === 3 || slot_id === 30)) { const q = slot_id === 30 ? 1 : 0; display.models = [display.models[q] ?? display.models[0]].filter(Boolean); display.textures = [display.textures?.[q] ?? display.textures?.[0]].filter(Boolean); }\n      if (!display?.models || display.models.length === 0)\n        continue;\n')):
    assert s.count(a) == 1
    s = s.replace(a, b)
open(p, "w", encoding="utf-8").write(s)
print("parchado")
