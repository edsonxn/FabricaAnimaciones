"""Escribe youtube.json con los capítulos sacados de timeline.json. Correr tras `tiempo`."""
import json
T = json.load(open("timeline.json", encoding="utf-8"))
ini = {e["id"]: float(e["t0"]) for e in T["escenas"]}
mm = lambda s: f"{int(s)//60}:{int(s)%60:02d}"
CAP = [("gancho", "Una botella con más presión que una llanta"), ("dentro", "El gas escondido"), ("pop", "¡Pop! en cámara lenta"),
       ("ojo", "Cómo abrirla sin perder un ojo"), ("copa", "¿De dónde salen las burbujas?"), ("cuchara", "La cucharita: ¿sirve?"),
       ("cierre", "Lo que te llevas y sus comentarios")]
F = [
 ("Presión, −89 °C, nube azul y ondas de choque", "Pressure, −89 °C, blue plume and shock waves", "Liger-Belair et al., Science Advances 2019 (DOI 10.1126/sciadv.aav5528)"),
 ("Nube azul y nube blanca según la temperatura; fotos y secuencia de cámara rápida", "Blue vs. white plume by temperature; high-speed photos", "Liger-Belair et al., Scientific Reports 2017 (PMC5599640), CC BY 4.0"),
 ("Velocidad del corcho, litros de gas y 5 % de la energía", "Cork speed, litres of gas and 5% of the energy", "Liger-Belair et al., Journal of Food Engineering 2013"),
 ("Corchos y ojos, cómo abrirla", "Corks and eyes, how to open it", "BMJ 2023;383:p2520 · American Academy of Ophthalmology"),
 ("Burbujas que nacen de fibras", "Bubbles born from fibres", "ACS Omega 2021 (PMC8047704) · American Scientist"),
 ("Un millón de burbujas por copa", "A million bubbles per glass", "Liger-Belair, J. Phys. Chem. B 2014 (DOI 10.1021/jp500295e)"),
 ("Las gotitas que saltan de la copa", "Droplets jumping out of the glass", "PNAS 2009 (DOI 10.1073/pnas.0906483106)"),
 ("El experimento de la cucharita (1994)", "The teaspoon experiment (1994)", "Valade et al., Le Vigneron Champenois 1994 · Scientific American"),
 ("Récord de frío, Vostok 1983 (−89,2 °C)", "Cold record, Vostok 1983 (−89.2 °C)", "WMO"),
 ("Bodegas del siglo XIX y caretas de alambre", "19th-century cellars and wire masks", "Vizetelly, Project Gutenberg 20889"),
]
fes = "\n".join(f"• {a}: {c}" for a, b, c in F); fen = "\n".join(f"• {b}: {c}" for a, b, c in F)
des = ("Una botella de sidra, cava o champán aguanta unas tres veces la presión de la llanta de tu coche… con un corcho y un alambre. "
 "Kuri se mete DENTRO para ver qué pasa cuando salta el corcho: el gas escondido en el líquido, por qué el cuello se enfría casi "
 "hasta el récord de la Antártida durante un parpadeo, de dónde salen los hilitos de burbujas, cómo abrirla sin perder un ojo… y si la "
 "cucharita en el cuello sirve de algo.\n\n⏱️ CAPÍTULOS\n"
 + "\n".join(f"{mm(ini[i]) if k else '0:00'} {n}" for k, (i, n) in enumerate(CAP))
 + "\n\n📚 FUENTES\n" + fes +
 "\n\n🔧 Más de 10 kilos sobre el corcho: cálculo propio (presión × área del cuello).\n🎨 Animación, dibujos y música hechos por nosotros con ayuda de IA."
 "\n🔞 Contenido educativo; si bebes, con calma y siendo adulto. Nunca apuntes un corcho a nadie.\n\n#ciencia #curiosidades #añonuevo")
IDI = {
 "en-US": ("What Happens INSIDE the Bottle When the CORK Pops", "salida/miniatura_en.jpg",
  "A bottle of sparkling wine or cider holds about three times the pressure of your car tire… with a cork and a piece of wire. Kuri goes INSIDE to see what happens when the cork flies: the gas hidden in the liquid, why the neck gets almost as cold as the Antarctic record for the blink of an eye, where those little strings of bubbles come from, how to open it without losing an eye… and whether the teaspoon in the neck does anything at all.", "SOURCES"),
 "pt-BR": ("O que acontece DENTRO da garrafa quando a ROLHA voa", "salida/miniatura_pt-BR.jpg",
  "Uma garrafa de espumante ou sidra aguenta cerca de três vezes a pressão do pneu do seu carro… com uma rolha e um arame. O Kuri entra LÁ DENTRO para ver o que acontece quando a rolha salta: o gás escondido no líquido, por que o gargalo esfria quase até o recorde da Antártida num piscar de olhos, de onde vêm os fiozinhos de bolhas, como abrir sem perder um olho… e se a colherinha no gargalo serve para alguma coisa.", "FONTES"),
 "ru": ("Что происходит ВНУТРИ бутылки, когда вылетает пробка", "salida/miniatura_ru.jpg",
  "Бутылка игристого или сидра выдерживает примерно втрое большее давление, чем шина вашей машины… с помощью пробки и проволоки. Кури забирается ВНУТРЬ, чтобы увидеть, что происходит, когда вылетает пробка: газ, спрятанный в жидкости, почему горлышко на мгновение остывает почти до антарктического рекорда, откуда берутся ниточки пузырьков, как открыть бутылку и не лишиться глаза… и помогает ли чайная ложка в горлышке.", "ИСТОЧНИКИ"),
 "ar": ("ماذا يحدث داخل الزجاجة عندما تطير السدادة؟", "salida/miniatura_ar.jpg",
  "زجاجة المشروب الفوّار تتحمّل نحو ثلاثة أضعاف ضغط إطار سيارتك… بسدادة وسلك فقط. يدخل كوري إلى الداخل ليرى ما يحدث عندما تطير السدادة: الغاز المختبئ في السائل، ولماذا يبرد عنق الزجاجة لطرفة عين إلى ما يقارب الرقم القياسي في القارة القطبية الجنوبية، ومن أين تأتي خيوط الفقاعات، وكيف تُفتح من دون أن تؤذي عينك… وهل تفيد الملعقة الصغيرة في عنق الزجاجة.", "المصادر"),
 "id": ("Apa yang Terjadi di DALAM Botol Saat Gabusnya Meletus", "salida/miniatura_id.jpg",
  "Sebotol anggur bersoda atau sari apel menahan tekanan sekitar tiga kali lipat ban mobilmu… hanya dengan gabus dan seutas kawat. Kuri masuk ke DALAM untuk melihat apa yang terjadi saat gabusnya melesat: gas yang tersembunyi di dalam cairan, mengapa leher botol mendingin hampir setara rekor Antarktika dalam sekejap mata, dari mana datangnya untaian gelembung, cara membukanya tanpa mencelakai mata… dan apakah sendok teh di leher botol ada gunanya.", "SUMBER"),
}
Y = {"titulo": "Qué pasa DENTRO de la botella al volar el CORCHO",
 "titulos_alternativos": ["La cucharita en la botella NO sirve: mira por qué", "El corcho sale y el gas baja a 89 grados BAJO CERO"],
 "descripcion": des,
 "etiquetas": ["botella de sidra", "champán", "cava", "corcho", "cucharita en la botella", "por qué salta el corcho", "burbujas", "año nuevo",
               "cómo abrir una botella de champán", "curiosidades", "ciencia", "kuriox"],
 "categoria": 27, "idioma": "es", "idioma_audio": "es", "para_ninos": False, "contenido_sintetico": True, "miniatura": "salida/miniatura.jpg",
 "idiomas": {k: {"titulo": t, "descripcion": d + f"\n\n{s}\n" + fen, "miniatura": m} for k, (t, m, d, s) in IDI.items()}}
json.dump(Y, open("youtube.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(T.get("provisional"), [len(x) for x in [Y["titulo"], *Y["titulos_alternativos"]] + [v["titulo"] for v in Y["idiomas"].values()]], len(des))
print("\n".join(l for l in des.split("\n") if l[:1].isdigit()))
