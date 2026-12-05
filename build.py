#!/usr/bin/env python3
"""EDVert website - ONE file holds the settings, all text (4 languages), styling and the page builder.
Run:  python3 build.py   -> writes _worker.js (the whole website) next to this file.
Sections: 1) SETTINGS  2) TEXT/TRANSLATIONS  3) BUILDER  4) STYLES (CSS) + SCRIPT (JS) at the bottom."""
# ---------------------------------------------------------------
# EDVert website CONTENT. Every text on the site lives in this file.
# Each entry has 4 values in this order: English, Bahasa Indonesia,
# Chinese (Simplified), Spanish.  To change a sentence, edit it here,
# then re-run build.py (or let Cloudflare run it for you).
# ---------------------------------------------------------------
L = ["en", "id", "zh", "es"]
HL = {"en": "en", "id": "id", "zh": "zh-Hans", "es": "es"}          # html / hreflang codes
OG = {"en": "en_US", "id": "id_ID", "zh": "zh_CN", "es": "es_ES"}
NATIVE = {"en": "English", "id": "Bahasa Indonesia", "zh": "中文", "es": "Español"}
SHORT = {"en": "EN", "id": "ID", "zh": "中文", "es": "ES"}


def T(*a):
    return dict(zip(L, a))


S = {
 # navigation + shared
 "home": T("Home", "Beranda", "首页", "Inicio"),
 "about": T("About", "Tentang Kami", "关于我们", "Nosotros"),
 "portfolio": T("Businesses", "Bisnis", "业务板块", "Negocios"),
 "markets": T("Markets", "Pasar", "目标市场", "Mercados"),
 "sustain": T("Sustainability", "Keberlanjutan", "可持续发展", "Sostenibilidad"),
 "innov": T("Innovation", "Inovasi", "创新与增长", "Innovación"),
 "news": T("News", "Berita", "新闻资讯", "Noticias"),
 "contact": T("Contact", "Kontak", "联系我们", "Contacto"),
 "menu": T("Menu", "Menu", "菜单", "Menú"),
 "skip": T("Skip to content", "Langsung ke konten", "跳到内容", "Ir al contenido"),
 "close": T("Close", "Tutup", "关闭", "Cerrar"),
 "tagline": T("Cultivating Possibilities. Creating Value.", "Menumbuhkan Peluang. Menciptakan Nilai.", "培育无限可能，创造价值。", "Cultivando posibilidades. Creando valor."),
 "privacy": T("Privacy Policy", "Kebijakan Privasi", "隐私政策", "Política de Privacidad"),
 "terms": T("Terms & Conditions", "Syarat & Ketentuan", "条款与条件", "Términos y condiciones"),
 "rights": T("All rights reserved.", "Hak cipta dilindungi.", "版权所有。", "Todos los derechos reservados."),
 "legal_ph": T("[Placeholder: legal text to be provided by your legal advisor.]", "[Placeholder: teks hukum disediakan oleh penasihat hukum Anda.]", "[占位内容：法律文本请由您的法律顾问提供。]", "[Marcador: el texto legal lo proporcionará su asesor jurídico.]"),
 "lang": T("Language", "Bahasa", "语言", "Idioma"),
 "ph_note": T("Placeholder content", "Konten placeholder", "占位内容", "Contenido de marcador"),
 # home
 "hero_h": T("From Aquaculture to Endless Possibilities.", "Dari Akuakultur Menuju Peluang Tanpa Batas.", "从水产养殖，走向无限可能。", "De la acuicultura a posibilidades infinitas."),
 "hero_p": T("Building a diversified aquaculture, seafood and food products group from our Malaysian foundations to opportunities across international markets.",
             "Membangun grup akuakultur, hasil laut, dan produk pangan yang terdiversifikasi, dari fondasi kami di Malaysia menuju peluang di pasar internasional.",
             "立足马来西亚，打造多元化的水产养殖、海鲜及食品集团，迈向国际市场。",
             "Construimos un grupo diversificado de acuicultura, mariscos y alimentos, desde nuestras raíces en Malasia hacia oportunidades en mercados internacionales."),
 "cta_explore": T("Explore Our Businesses", "Jelajahi Bisnis Kami", "探索我们的业务", "Explora nuestros negocios"),
 "cta_partner": T("Partner With EDVert", "Bermitra dengan EDVert", "与 EDVert 合作", "Asóciate con EDVert"),
 "scroll": T("Scroll", "Gulir", "向下滚动", "Desplazar"),
 "intro_h": T("Rooted in Aquaculture. Expanding Through Innovation.", "Berakar pada Akuakultur. Berkembang melalui Inovasi.", "根植水产养殖，以创新拓展未来。", "Arraigados en la acuicultura. Creciendo con innovación."),
 "cta_discover": T("Discover EDVert", "Kenali EDVert", "了解 EDVert", "Descubre EDVert"),
 "eco_h": T("Our Business Ecosystem", "Ekosistem Bisnis Kami", "我们的业务生态", "Nuestro ecosistema de negocios"),
 "explore_div": T("Explore division", "Lihat divisi", "了解板块", "Ver división"),
 "chain_h": T("Beyond the Harvest", "Melampaui Panen", "超越收获", "Más allá de la cosecha"),
 "chain_p": T("Every harvest is an opportunity to create more value, across the whole chain.", "Setiap panen adalah peluang menciptakan nilai lebih, di seluruh rantai pasok.", "每一次收获，都是在整个产业链中创造更多价值的机会。", "Cada cosecha es una oportunidad de crear más valor en toda la cadena."),
 "chain": T(["Farming", "Harvesting", "Processing", "Product development", "Branding", "Distribution", "Consumers"],
            ["Budidaya", "Panen", "Pengolahan", "Pengembangan produk", "Branding", "Distribusi", "Konsumen"],
            ["养殖", "收获", "加工", "产品研发", "品牌建设", "分销", "消费者"],
            ["Cultivo", "Cosecha", "Procesamiento", "Desarrollo de productos", "Marca", "Distribución", "Consumidores"]),
 "phil_h": T("More Than Farming. More Than Seafood. More Possibilities.", "Lebih dari Bertani. Lebih dari Hasil Laut. Lebih Banyak Peluang.", "不止于养殖，不止于海鲜，更有无限可能。", "Más que cultivo. Más que mariscos. Más posibilidades."),
 "phil_p": T("We believe a successful aquaculture business should continuously evolve: creating value beyond raw production, developing products that answer real market needs, and staying open to new ideas, markets and possibilities.",
             "Kami percaya bisnis akuakultur yang sukses harus terus berkembang: menciptakan nilai di luar produksi mentah, mengembangkan produk yang menjawab kebutuhan pasar, dan terbuka pada ide, pasar, serta peluang baru.",
             "我们相信成功的水产养殖企业应不断进化：在原料生产之外创造价值，开发契合真实市场需求的产品，并始终对新想法、新市场和新机遇保持开放。",
             "Creemos que un negocio acuícola exitoso debe evolucionar continuamente: crear valor más allá de la producción primaria, desarrollar productos que respondan a necesidades reales del mercado y mantenerse abierto a nuevas ideas, mercados y posibilidades."),
 "markets_h": T("Markets We Aim to Serve", "Pasar yang Ingin Kami Layani", "我们的目标市场", "Mercados que aspiramos a atender"),
 "mk": T(["Seafood importers & distributors", "Restaurants & food service", "Hotels & hospitality", "Supermarkets & retailers", "Food manufacturers & processors", "OEM & private-label customers", "Online retailers & consumers"],
         ["Importir & distributor hasil laut", "Restoran & layanan makanan", "Hotel & perhotelan", "Supermarket & peritel", "Produsen & pengolah makanan", "Pelanggan OEM & private label", "Peritel online & konsumen"],
         ["海鲜进口商与分销商", "餐厅与餐饮服务", "酒店与酒店业", "超市与零售商", "食品制造与加工企业", "OEM 与自有品牌客户", "线上零售商与消费者"],
         ["Importadores y distribuidores de mariscos", "Restaurantes y servicios de alimentación", "Hoteles y hostelería", "Supermercados y minoristas", "Fabricantes y procesadores de alimentos", "Clientes OEM y marca privada", "Minoristas en línea y consumidores"]),
 "growth_h": T("Growth & Innovation", "Pertumbuhan & Inovasi", "增长与创新", "Crecimiento e innovación"),
 "growth_p": T("Our ambition is a diversified group with complementary businesses, multiple revenue streams and a portfolio of products and brands.",
               "Ambisi kami adalah grup terdiversifikasi dengan bisnis yang saling melengkapi, berbagai sumber pendapatan, serta portofolio produk dan merek.",
               "我们的目标是打造一个多元化集团，拥有互补的业务、多元的收入来源以及丰富的产品与品牌组合。",
               "Nuestra ambición es un grupo diversificado con negocios complementarios, múltiples fuentes de ingresos y una cartera de productos y marcas."),
 "cta_vision": T("Explore our vision", "Lihat visi kami", "了解我们的愿景", "Conoce nuestra visión"),
 "partner_h": T("Let's Create Value Together.", "Mari Ciptakan Nilai Bersama.", "携手共创价值。", "Creemos valor juntos."),
 "partner_p": T("Whether you are looking for seafood supply, product development, private-label opportunities or strategic partnerships, we welcome the opportunity to connect.",
                "Baik Anda mencari pasokan hasil laut, pengembangan produk, peluang private label, atau kemitraan strategis, kami menyambut kesempatan untuk terhubung.",
                "无论您寻求海鲜供应、产品开发、自有品牌合作还是战略伙伴关系，我们都欢迎与您联系。",
                "Ya busque suministro de mariscos, desarrollo de productos, marca privada o alianzas estratégicas, nos encantará conectar con usted."),
 "cta_conv": T("Start a Conversation", "Mulai Percakapan", "开始洽谈", "Iniciar una conversación"),
 "pop_h": T("Planning a partnership?", "Merencanakan kemitraan?", "正在考虑合作？", "¿Piensa en una alianza?"),
 "pop_p": T("Tell us about your supply, product or private-label needs and our team will respond.", "Ceritakan kebutuhan pasokan, produk, atau private label Anda dan tim kami akan menanggapi.", "告诉我们您的供应、产品或自有品牌需求，我们的团队将回复您。", "Cuéntenos sus necesidades de suministro, producto o marca privada y nuestro equipo responderá."),
 "pop_cta": T("Contact our team", "Hubungi tim kami", "联系我们的团队", "Contacte con nuestro equipo"),
 # about
 "about_h": T("About EDVert", "Tentang EDVert", "关于 EDVert", "Acerca de EDVert"),
 "who_h": T("Who We Are", "Siapa Kami", "我们是谁", "Quiénes somos"),
 "story_h": T("Our Story", "Kisah Kami", "我们的故事", "Nuestra historia"),
 "vision_h": T("Our Vision", "Visi Kami", "我们的愿景", "Nuestra visión"),
 "vision_p": T("To build a diversified and internationally recognised aquaculture and food products group, creating lasting value through quality products, innovative businesses and responsible growth.",
               "Membangun grup akuakultur dan produk pangan yang terdiversifikasi dan diakui secara internasional, menciptakan nilai jangka panjang melalui produk berkualitas, bisnis inovatif, dan pertumbuhan yang bertanggung jawab.",
               "打造多元化、享誉国际的水产养殖与食品集团，通过优质产品、创新业务和负责任的增长创造长久价值。",
               "Construir un grupo de acuicultura y alimentos diversificado y reconocido internacionalmente, creando valor duradero mediante productos de calidad, negocios innovadores y crecimiento responsable."),
 "mission_h": T("Our Mission", "Misi Kami", "我们的使命", "Nuestra misión"),
 "mission_p": T("To unlock the potential of aquaculture and seafood through farming, innovation, product diversification and strategic business development, creating meaningful value for customers, partners and the markets we serve.",
                "Membuka potensi akuakultur dan hasil laut melalui budidaya, inovasi, diversifikasi produk, dan pengembangan bisnis strategis, menciptakan nilai bermakna bagi pelanggan, mitra, dan pasar yang kami layani.",
                "通过养殖、创新、产品多元化和战略业务发展，释放水产养殖与海鲜的潜力，为客户、合作伙伴及所服务的市场创造有意义的价值。",
                "Liberar el potencial de la acuicultura y los mariscos mediante el cultivo, la innovación, la diversificación de productos y el desarrollo estratégico de negocios, creando valor significativo para clientes, socios y mercados."),
 "approach_h": T("Our Business Approach", "Pendekatan Bisnis Kami", "我们的经营方式", "Nuestro enfoque"),
 "approach_p": T("We bring together the foundations of farming with product development, processing, branding and distribution, guided by customer demand, product suitability, quality requirements and commercially viable supply chains.",
                 "Kami memadukan fondasi budidaya dengan pengembangan produk, pengolahan, branding, dan distribusi, dipandu oleh permintaan pelanggan, kesesuaian produk, standar mutu, dan rantai pasok yang layak secara komersial.",
                 "我们将养殖根基与产品研发、加工、品牌和分销相结合，以客户需求、产品适配性、质量要求和商业上可行的供应链为导向。",
                 "Unimos la base del cultivo con el desarrollo de productos, el procesamiento, la marca y la distribución, guiados por la demanda del cliente, la idoneidad del producto, los requisitos de calidad y cadenas de suministro comercialmente viables."),
 "leader_h": T("Leadership & Management", "Kepemimpinan & Manajemen", "领导团队", "Liderazgo y dirección"),
 "leader_p": T("[Placeholder: leadership profiles will be added here.]", "[Placeholder: profil kepemimpinan akan ditambahkan di sini.]", "[占位内容：领导团队简介将添加于此。]", "[Marcador: aquí se añadirán los perfiles del equipo directivo.]"),
 # portfolio / divisions
 "port_h": T("Our Business Portfolio", "Portofolio Bisnis Kami", "我们的业务组合", "Nuestra cartera de negocios"),
 "develop_h": T("What we are developing", "Yang sedang kami kembangkan", "我们的发展方向", "Lo que desarrollamos"),
 "concept_note": T("Brand names and packaging shown here are conceptual placeholders.", "Nama merek dan kemasan di sini hanyalah placeholder konseptual.", "此处展示的品牌名称和包装均为概念性占位内容。", "Los nombres de marca y envases mostrados son marcadores conceptuales."),
 "other_div": T("Other divisions", "Divisi lainnya", "其他业务板块", "Otras divisiones"),
 # markets / sustainability / innovation
 "mk_page_h": T("Markets & Industries", "Pasar & Industri", "市场与行业", "Mercados e industrias"),
 "sus_h": T("Sustainability & Responsible Aquaculture", "Keberlanjutan & Akuakultur Bertanggung Jawab", "可持续发展与负责任水产养殖", "Sostenibilidad y acuicultura responsable"),
 "sus_p": T("This page describes our aspirations and approach. It does not claim certifications or performance figures; verified achievements will be added once available.",
            "Halaman ini menjelaskan aspirasi dan pendekatan kami. Kami tidak mengklaim sertifikasi atau angka kinerja; capaian yang terverifikasi akan ditambahkan setelah tersedia.",
            "本页介绍我们的愿景与方法，不声称任何认证或绩效数据；经核实的成果将在具备后补充。",
            "Esta página describe nuestras aspiraciones y enfoque. No afirma certificaciones ni cifras de desempeño; los logros verificados se añadirán cuando estén disponibles."),
 "sus_items": T(["Responsible aquaculture", "Efficient resource use", "Environmental awareness", "Responsible sourcing", "Operational improvement", "Long-term development"],
                ["Akuakultur bertanggung jawab", "Pemanfaatan sumber daya efisien", "Kesadaran lingkungan", "Sumber pasokan bertanggung jawab", "Peningkatan operasional", "Pengembangan jangka panjang"],
                ["负责任的水产养殖", "高效利用资源", "环境意识", "负责任的采购", "运营改进", "长期发展"],
                ["Acuicultura responsable", "Uso eficiente de recursos", "Conciencia ambiental", "Abastecimiento responsable", "Mejora operativa", "Desarrollo a largo plazo"]),
 "aspiration": T("Our aspiration", "Aspirasi kami", "我们的愿景方向", "Nuestra aspiración"),
 "innov_h": T("Innovation & Growth", "Inovasi & Pertumbuhan", "创新与增长", "Innovación y crecimiento"),
 "innov_items": T(["Beyond raw seafood", "Value-added products", "Processing opportunities", "Consumer brands", "Complementary revenue streams", "Regional & international markets", "Strategic partnerships"],
                  ["Melampaui hasil laut mentah", "Produk bernilai tambah", "Peluang pengolahan", "Merek konsumen", "Sumber pendapatan pelengkap", "Pasar regional & internasional", "Kemitraan strategis"],
                  ["超越原料海鲜", "增值产品", "加工拓展", "消费品牌", "互补收入来源", "区域与国际市场", "战略合作"],
                  ["Más allá del marisco en bruto", "Productos de valor añadido", "Oportunidades de procesamiento", "Marcas de consumo", "Fuentes de ingresos complementarias", "Mercados regionales e internacionales", "Alianzas estratégicas"]),
 # news
 "news_h": T("News & Insights", "Berita & Wawasan", "新闻与洞察", "Noticias e ideas"),
 "news_p": T("Company announcements, business developments and aquaculture insights.", "Pengumuman perusahaan, perkembangan bisnis, dan wawasan akuakultur.", "公司公告、业务动态与水产养殖洞察。", "Anuncios de la empresa, novedades de negocio e ideas sobre acuicultura."),
 "sample": T("Sample article", "Artikel contoh", "示例文章", "Artículo de muestra"),
 "read": T("Read article", "Baca artikel", "阅读全文", "Leer artículo"),
 "sample_note": T("This is a clearly labelled sample article. Replace it with real company news.", "Ini adalah artikel contoh yang diberi label jelas. Ganti dengan berita perusahaan yang sebenarnya.", "这是明确标注的示例文章，请替换为真实的公司新闻。", "Este es un artículo de muestra claramente identificado. Sustitúyalo por noticias reales de la empresa."),
 # contact
 "contact_h": T("Let's Build Something Valuable Together.", "Mari Bangun Sesuatu yang Berharga Bersama.", "让我们携手创造有价值的未来。", "Construyamos juntos algo valioso."),
 "cats": T(["General enquiries", "Seafood supply", "Product development", "OEM & private label", "Distribution partnerships", "Strategic partnerships", "Other business opportunities"],
           ["Pertanyaan umum", "Pasokan hasil laut", "Pengembangan produk", "OEM & private label", "Kemitraan distribusi", "Kemitraan strategis", "Peluang bisnis lainnya"],
           ["一般咨询", "海鲜供应", "产品开发", "OEM 与自有品牌", "分销合作", "战略合作", "其他商业机会"],
           ["Consultas generales", "Suministro de mariscos", "Desarrollo de productos", "OEM y marca privada", "Alianzas de distribución", "Alianzas estratégicas", "Otras oportunidades"]),
 "f_name": T("Full name", "Nama lengkap", "姓名", "Nombre completo"),
 "f_company": T("Company name", "Nama perusahaan", "公司名称", "Empresa"),
 "f_email": T("Business email", "Email bisnis", "商务邮箱", "Correo corporativo"),
 "f_country": T("Country", "Negara", "国家/地区", "País"),
 "f_phone": T("Phone number", "Nomor telepon", "电话", "Teléfono"),
 "f_cat": T("Enquiry category", "Kategori pertanyaan", "咨询类别", "Categoría de consulta"),
 "f_msg": T("Message", "Pesan", "留言", "Mensaje"),
 "f_consent": T("I agree to the Privacy Policy and consent to being contacted.", "Saya menyetujui Kebijakan Privasi dan bersedia dihubungi.", "我同意隐私政策，并同意被联系。", "Acepto la Política de Privacidad y que me contacten."),
 "f_send": T("Send enquiry", "Kirim pertanyaan", "发送咨询", "Enviar consulta"),
 "e_req": T("Please fill in this field.", "Mohon isi kolom ini.", "请填写此项。", "Complete este campo."),
 "e_email": T("Enter a valid email address.", "Masukkan alamat email yang valid.", "请输入有效的邮箱地址。", "Introduzca un correo válido."),
 "e_ok": T("Thank you. Your enquiry has been sent.", "Terima kasih. Pertanyaan Anda telah terkirim.", "谢谢，您的咨询已发送。", "Gracias. Su consulta ha sido enviada."),
 "e_fail": T("Could not send. Please try again.", "Gagal mengirim. Silakan coba lagi.", "发送失败，请重试。", "No se pudo enviar. Inténtelo de nuevo."),
 "c_email": T("Email", "Email", "邮箱", "Correo"),
 "c_tel": T("Telephone", "Telepon", "电话", "Teléfono"),
 "c_addr": T("Office address", "Alamat kantor", "办公地址", "Dirección"),
 # ---- revised / added from the business background document ----
 "group": T("Aquaculture, Seafood & Food Products Group", "Grup Akuakultur, Hasil Laut & Produk Pangan", "水产养殖、海鲜与食品集团", "Grupo de acuicultura, mariscos y alimentos"),
 "intro_p": T("EDVert is a Singapore-based company bringing prawns from a Johor farm established in 1975 to market, and building a seafood and food products group around them.",
              "EDVert adalah perusahaan berbasis di Singapura yang membawa udang dari tambak di Johor yang berdiri sejak 1975 ke pasar, dan membangun grup hasil laut dan produk pangan di sekitarnya.",
              "EDVert 是一家总部位于新加坡的公司，将源自 1975 年创立的柔佛养殖场的对虾推向市场，并以此为基础打造海鲜与食品集团。",
              "EDVert es una empresa con sede en Singapur que lleva al mercado los langostinos de una granja de Johor fundada en 1975 y construye en torno a ellos un grupo de mariscos y alimentos."),
 "story_p": T("Our family has been part of the seafood industry since the early 1950s, when one grandfather began repairing trawlers and building sampans at a boatyard in Kang Kar, Singapore, and the other kept kelongs along the Straits of Johor.",
              "Keluarga kami telah berkecimpung di industri hasil laut sejak awal 1950-an, ketika seorang kakek mulai memperbaiki kapal pukat dan membuat sampan di galangan kapal di Kang Kar, Singapura, sementara kakek lainnya mengelola kelong di Selat Johor.",
              "我们的家族自 20 世纪 50 年代初便从事海产行业：祖父在新加坡康加（Kang Kar）的船坞修理拖网渔船、制造舢板，外祖父则在柔佛海峡一带经营渔栅（kelong）。",
              "Nuestra familia forma parte de la industria del marisco desde principios de la década de 1950, cuando un abuelo empezó a reparar arrastreros y construir sampanes en un astillero de Kang Kar, Singapur, y el otro mantenía kelongs a lo largo del estrecho de Johor."),
 "story2_p": T("In 1985 our father, Lee Heng Long, took charge of Penggarang Farms in Johor. For forty years, until 2025, he ran it with devotion, wiring the farm himself and building it one pond at a time. EDVert carries his craft forward.",
               "Pada 1985, ayah kami, Lee Heng Long, memimpin Penggarang Farms di Johor. Selama empat puluh tahun, hingga 2025, beliau mengelolanya dengan penuh dedikasi, memasang sendiri instalasi listrik tambak dan membangunnya satu kolam demi satu kolam. EDVert melanjutkan keahliannya.",
               "1985 年，我们的父亲 Lee Heng Long 接手柔佛的 Penggarang Farms。此后四十年，直至 2025 年，他倾注心血经营农场，亲自布设电路，一个池塘一个池塘地建设起来。EDVert 将传承他的手艺。",
               "En 1985 nuestro padre, Lee Heng Long, asumió la dirección de Penggarang Farms en Johor. Durante cuarenta años, hasta 2025, la dirigió con entrega, instalando él mismo la electricidad y construyendo la granja estanque a estanque. EDVert continúa su oficio."),
 "markets_p": T("Our focus is Malaysia and Singapore, with further markets planned once the brand is established. Tell us what you need and we will explore how we can support it.",
                "Fokus kami adalah Malaysia dan Singapura, dengan pasar lain direncanakan setelah merek mapan. Sampaikan kebutuhan Anda dan kami akan menjajaki cara mendukungnya.",
                "我们目前专注于马来西亚和新加坡，待品牌站稳脚跟后再拓展其他市场。请告诉我们您的需求，我们将探讨如何为您提供支持。",
                "Nos centramos en Malasia y Singapur, con más mercados previstos cuando la marca esté consolidada. Cuéntenos qué necesita y exploraremos cómo apoyarle."),
 "heritage_h": T("Seafood is in our family.", "Hasil laut ada dalam keluarga kami.", "海产，是我们的家族传承。", "El marisco está en nuestra familia."),
 "heritage_p": T("From a Singapore boatyard in the 1950s to a prawn farm in Johor, three generations have worked with the sea. EDVert is the next chapter.",
                 "Dari galangan kapal di Singapura pada 1950-an hingga tambak udang di Johor, tiga generasi telah berkarya bersama laut. EDVert adalah babak berikutnya.",
                 "从 20 世纪 50 年代新加坡的船坞，到柔佛的对虾养殖场，三代人与大海相伴。EDVert 是新的篇章。",
                 "Desde un astillero de Singapur en los años cincuenta hasta una granja de langostinos en Johor, tres generaciones han trabajado con el mar. EDVert es el siguiente capítulo."),
 "farm_h": T("Our farm in Johor", "Tambak kami di Johor", "我们位于柔佛的养殖场", "Nuestra granja en Johor"),
 "farm_p": T("Penggarang Farms, established in 1975, farms prawns in 12 large ponds, each about the size of a football field.",
             "Penggarang Farms, berdiri sejak 1975, membudidayakan udang di 12 kolam besar, masing-masing seluas lapangan sepak bola.",
             "Penggarang Farms 创立于 1975 年，在 12 个大型池塘中养殖对虾，每个池塘约有一个足球场大小。",
             "Penggarang Farms, fundada en 1975, cultiva langostinos en 12 grandes estanques, cada uno del tamaño aproximado de un campo de fútbol."),
 "species_h": T("Prawn species in Malaysian aquaculture", "Jenis udang dalam akuakultur Malaysia", "马来西亚水产养殖的对虾品种", "Especies de langostino en la acuicultura malasia"),
 "tiger_h": T("Tiger prawns", "Udang windu", "斑节对虾（虎虾）", "Langostinos tigre"),
 "tiger_p": T("Penaeus monodon. Large prawns with dark-banded shells and firm, sweet meat. They take longer to grow and are highly sought after for their quality.",
              "Penaeus monodon. Udang besar bercangkang belang gelap dengan daging kenyal dan manis. Pertumbuhannya lebih lama dan sangat dicari karena kualitasnya.",
              "Penaeus monodon。个头大，壳上有深色条纹，肉质紧实鲜甜。生长周期较长，因品质出众而备受青睐。",
              "Penaeus monodon. Langostinos grandes de caparazón con bandas oscuras y carne firme y dulce. Tardan más en crecer y son muy demandados por su calidad."),
 "vann_h": T("Whiteleg prawns (vannamei)", "Udang vaname", "南美白对虾", "Langostino blanco (vannamei)"),
 "vann_p": T("Penaeus vannamei, also called Pacific white shrimp and the most widely farmed prawn in the world.",
             "Penaeus vannamei, juga disebut udang putih Pasifik dan udang yang paling banyak dibudidayakan di dunia.",
             "Penaeus vannamei，又称太平洋白虾，是全球养殖最广泛的对虾品种。",
             "Penaeus vannamei, también llamado camarón blanco del Pacífico y el langostino más cultivado del mundo."),
 "ent_h": T("How the group works", "Cara kerja grup kami", "集团架构", "Cómo funciona el grupo"),
 "ent_r": T(["Producer", "Distribution", "Brand & go-to-market"], ["Produsen", "Distribusi", "Merek & strategi pasar"], ["生产", "分销", "品牌与市场拓展"], ["Productor", "Distribución", "Marca y salida al mercado"]),
 "ent_p": T(["Farms prawns in Johor. Established in 1975.", "Distributes Penggarang Farms prawns in Malaysia and Singapore from 2027.", "Leads marketing, rebranding and growth in the Singapore market. Established in 2025."],
            ["Membudidayakan udang di Johor. Berdiri sejak 1975.", "Mendistribusikan udang Penggarang Farms di Malaysia dan Singapura mulai 2027.", "Memimpin pemasaran, rebranding, dan pertumbuhan di pasar Singapura. Berdiri sejak 2025."],
            ["在柔佛养殖对虾，创立于 1975 年。", "自 2027 年起在马来西亚和新加坡分销 Penggarang Farms 的对虾。", "负责营销、品牌重塑及新加坡市场拓展。创立于 2025 年。"],
            ["Cultiva langostinos en Johor. Fundada en 1975.", "Distribuye los langostinos de Penggarang Farms en Malasia y Singapur desde 2027.", "Lidera el marketing, el rebranding y el crecimiento en el mercado de Singapur. Fundada en 2025."]),
 "road_h": T("Our roadmap", "Peta jalan kami", "发展路线图", "Nuestra hoja de ruta"),
 "road_note": T("Plans and timings are intentions and may change.", "Rencana dan jadwal adalah niat kami dan dapat berubah.", "计划与时间表为我们的意向，可能调整。", "Los planes y plazos son intenciones y pueden cambiar."),
 "road_t": T(["Q1 2027", "Q1 2028", "Q1 2029", "Q1 2032"], ["Q1 2027", "Q1 2028", "Q1 2029", "Q1 2032"], ["2027 年第一季度", "2028 年第一季度", "2029 年第一季度", "2032 年第一季度"], ["T1 2027", "T1 2028", "T1 2029", "T1 2032"]),
 "road_h4": T(["Build the brand", "Central kitchen & cold chain", "Singapore expansion", "Beyond Malaysia and Singapore"],
              ["Membangun merek", "Dapur pusat & rantai dingin", "Ekspansi ke Singapura", "Melampaui Malaysia dan Singapura"],
              ["打造品牌", "中央厨房与冷链", "拓展新加坡市场", "走向更多市场"],
              ["Construir la marca", "Cocina central y cadena de frío", "Expansión en Singapur", "Más allá de Malasia y Singapur"]),
 "road_p4": T(["Launch the new brand and this website, share our story, build presence in the market and seek wholesale and retail buyers.",
               "Set up a central kitchen and cold-chain processing centre in Johor Bahru, build our own cold storage and distribution capability, and open a retail and F&B concept selling frozen and live or fresh prawns and prepared prawn dishes.",
               "Obtain the licence to import frozen products into Singapore and serve consumers directly, farm to table, and retailers directly.",
               "Once the brand is established, open retail and F&B concept stores in target markets and export frozen prawns to markets outside Malaysia and Singapore."],
              ["Meluncurkan merek baru dan situs web ini, membagikan kisah kami, membangun kehadiran di pasar, serta mencari pembeli grosir dan ritel.",
               "Membangun dapur pusat dan pusat pengolahan rantai dingin di Johor Bahru, mengembangkan kemampuan penyimpanan dingin dan distribusi sendiri, serta membuka konsep ritel dan F&B yang menjual udang beku, hidup atau segar, dan hidangan udang matang.",
               "Memperoleh izin impor produk beku ke Singapura dan melayani konsumen secara langsung, dari tambak ke meja makan, serta peritel secara langsung.",
               "Setelah merek mapan, membuka toko konsep ritel dan F&B di pasar sasaran serta mengekspor udang beku ke pasar di luar Malaysia dan Singapura."],
              ["推出全新品牌与本网站，讲述我们的故事，建立市场影响力，并寻找批发和零售买家。",
               "在新山建立中央厨房与冷链加工中心，打造自有冷链仓储与配送能力，并开设零售兼餐饮概念店，销售冷冻、鲜活对虾及对虾熟食。",
               "取得向新加坡进口冷冻产品的执照，以“从农场到餐桌”的方式直达消费者，并直供零售商。",
               "品牌站稳脚跟后，在目标市场开设零售兼餐饮概念店，并向马来西亚和新加坡以外的市场出口冷冻对虾。"],
              ["Lanzar la nueva marca y este sitio web, contar nuestra historia, ganar presencia en el mercado y buscar compradores mayoristas y minoristas.",
               "Crear una cocina central y un centro de procesamiento de cadena de frío en Johor Bahru, desarrollar capacidad propia de almacenamiento y distribución en frío, y abrir un concepto de retail y restauración que venda langostinos congelados, vivos o frescos y platos preparados.",
               "Obtener la licencia para importar productos congelados a Singapur y atender directamente a consumidores, de la granja a la mesa, y a minoristas.",
               "Una vez consolidada la marca, abrir tiendas de concepto de retail y restauración en mercados objetivo y exportar langostinos congelados fuera de Malasia y Singapur."]),
 "plan": T("Planned", "Direncanakan", "计划中", "Previsto"),
}

# The six business divisions. 'kind' picks the placeholder artwork style.
DIVS = [
 {"slug": "aquaculture-farming", "kind": "pond",
  "name": T("Aquaculture & Farming", "Akuakultur & Budidaya", "水产养殖与养殖业务", "Acuicultura y cultivo"),
  "desc": T("Our foundation. Cultivating quality prawns while building opportunities across farming, live seafood and fresh seafood supply.",
            "Fondasi kami. Membudidayakan udang berkualitas sambil membangun peluang di budidaya, hasil laut hidup, dan pasokan hasil laut segar.",
            "我们的根基。养殖优质对虾，并拓展养殖、活鲜与鲜海鲜供应的机会。",
            "Nuestra base. Cultivamos langostinos de calidad y desarrollamos oportunidades en cultivo, marisco vivo y suministro de marisco fresco."),
  "items": T(["Prawn farming", "Aquaculture operations", "Harvesting", "Live seafood", "Fresh seafood supply", "Farming development"],
             ["Budidaya udang", "Operasi akuakultur", "Panen", "Hasil laut hidup", "Pasokan hasil laut segar", "Pengembangan budidaya"],
             ["对虾养殖", "水产养殖运营", "捕捞收获", "活鲜海鲜", "鲜海鲜供应", "养殖发展机会"],
             ["Cultivo de langostinos", "Operaciones acuícolas", "Cosecha", "Marisco vivo", "Suministro de marisco fresco", "Desarrollo del cultivo"])},
 {"slug": "fresh-frozen-seafood", "kind": "frozen",
  "name": T("Fresh & Frozen Seafood", "Hasil Laut Segar & Beku", "鲜活与冷冻海鲜", "Mariscos frescos y congelados"),
  "desc": T("Seafood in the formats and specifications customers need, from live and chilled to whole frozen, peeled, deveined and IQF prawns.",
            "Hasil laut dalam format dan spesifikasi yang dibutuhkan pelanggan, dari hidup dan dingin hingga beku utuh, kupas, buang usus, dan IQF.",
            "按客户所需规格提供海鲜，从活鲜、冰鲜到整只冷冻、去壳、去虾线及单体速冻（IQF）对虾。",
            "Mariscos en los formatos y especificaciones que el cliente necesita: vivos, refrigerados, congelados enteros, pelados, desvenados e IQF."),
  "items": T(["Live prawns", "Chilled prawns", "Whole frozen prawns", "Peeled prawns", "Deveined prawns", "IQF prawns"],
             ["Udang hidup", "Udang dingin", "Udang beku utuh", "Udang kupas", "Udang buang usus", "Udang IQF"],
             ["活虾", "冰鲜虾", "整只冷冻虾", "去壳虾", "去虾线虾", "IQF 速冻虾"],
             ["Langostinos vivos", "Langostinos refrigerados", "Langostinos enteros congelados", "Langostinos pelados", "Langostinos desvenados", "Langostinos IQF"])},
 {"slug": "value-added-foods", "kind": "food",
  "name": T("Value-Added Food Products", "Produk Pangan Bernilai Tambah", "增值食品", "Alimentos de valor añadido"),
  "desc": T("Turning seafood into convenient, versatile foods: breaded prawns, tempura, dumplings, patties, marinated products and ready-to-cook meals.",
            "Mengubah hasil laut menjadi makanan praktis dan serbaguna: udang tepung, tempura, dumpling, patty, produk marinasi, dan makanan siap masak.",
            "将海鲜转化为便捷多样的美食：裹粉虾、天妇罗、饺子、虾饼、腌制产品及即烹餐食。",
            "Transformamos el marisco en alimentos prácticos y versátiles: langostinos empanados, tempura, dumplings, hamburguesas, marinados y platos listos para cocinar."),
  "items": T(["Breaded prawns", "Tempura prawns", "Prawn dumplings", "Prawn patties", "Marinated seafood", "Ready-to-cook meals"],
             ["Udang tepung", "Udang tempura", "Dumpling udang", "Patty udang", "Hasil laut marinasi", "Makanan siap masak"],
             ["裹粉虾", "天妇罗虾", "虾饺", "虾饼", "腌制海鲜", "即烹餐食"],
             ["Langostinos empanados", "Langostinos en tempura", "Dumplings de langostino", "Hamburguesas de langostino", "Marisco marinado", "Platos listos para cocinar"])},
 {"slug": "ingredients-solutions", "kind": "ingredient",
  "name": T("Seafood Ingredients & Solutions", "Bahan & Solusi Hasil Laut", "海鲜原料与解决方案", "Ingredientes y soluciones del mar"),
  "desc": T("Unlocking seafood as an ingredient through prawn stocks, seasoning powders, pastes, sauces and flavour bases.",
            "Mengembangkan hasil laut sebagai bahan melalui kaldu udang, bumbu bubuk, pasta, saus, dan dasar rasa.",
            "通过虾高汤、调味粉、酱料、酱汁和风味基底，释放海鲜作为食品原料的潜力。",
            "Desarrollamos el marisco como ingrediente: caldos de langostino, sazonadores en polvo, pastas, salsas y bases de sabor."),
  "items": T(["Prawn stocks", "Seasoning powders", "Seafood pastes", "Sauces", "Flavour bases", "Specialised ingredients"],
             ["Kaldu udang", "Bumbu bubuk", "Pasta hasil laut", "Saus", "Dasar rasa", "Bahan khusus"],
             ["虾高汤", "调味粉", "海鲜酱", "酱汁", "风味基底", "特色食品原料"],
             ["Caldos de langostino", "Sazonadores en polvo", "Pastas de marisco", "Salsas", "Bases de sabor", "Ingredientes especializados"])},
 {"slug": "consumer-brands-retail", "kind": "brand",
  "name": T("Consumer Brands & Retail", "Merek Konsumen & Ritel", "消费品牌与零售", "Marcas de consumo y retail"),
  "desc": T("Distinctive product brands for retail, e-commerce and direct-to-consumer markets, bringing convenient seafood experiences to more people.",
            "Merek produk khas untuk ritel, e-commerce, dan pasar langsung ke konsumen, menghadirkan pengalaman hasil laut yang praktis bagi lebih banyak orang.",
            "为零售、电商及直面消费者市场打造独特的产品品牌，让更多人享受便捷的海鲜美食。",
            "Marcas distintivas para retail, comercio electrónico y venta directa al consumidor, llevando experiencias de marisco prácticas a más personas."),
  "items": T(["Consumer seafood brands", "Frozen retail products", "Convenient meals", "E-commerce", "Direct-to-consumer"],
             ["Merek hasil laut konsumen", "Produk beku ritel", "Makanan praktis", "E-commerce", "Langsung ke konsumen"],
             ["消费海鲜品牌", "冷冻零售产品", "便捷餐食", "电子商务", "直面消费者"],
             ["Marcas de marisco de consumo", "Productos congelados de retail", "Comidas prácticas", "Comercio electrónico", "Venta directa al consumidor"])},
 {"slug": "strategic-ventures", "kind": "network",
  "name": T("Strategic Ventures & Business Development", "Usaha Strategis & Pengembangan Bisnis", "战略投资与业务发展", "Proyectos estratégicos y desarrollo de negocios"),
  "desc": T("Exploring complementary opportunities in aquaculture, food production, processing, distribution, private-label manufacturing and partnerships.",
            "Menjajaki peluang pelengkap di akuakultur, produksi pangan, pengolahan, distribusi, manufaktur private label, dan kemitraan.",
            "探索水产养殖、食品生产、加工、分销、自有品牌制造及战略合作等互补机会。",
            "Exploramos oportunidades complementarias en acuicultura, producción de alimentos, procesamiento, distribución, marca privada y alianzas."),
  "items": T(["Strategic partnerships", "Joint ventures", "Private-label manufacturing", "OEM opportunities", "Processing capabilities", "Regional business development"],
             ["Kemitraan strategis", "Usaha patungan", "Manufaktur private label", "Peluang OEM", "Kapabilitas pengolahan", "Pengembangan bisnis regional"],
             ["战略合作", "合资企业", "自有品牌制造", "OEM 机会", "加工能力", "区域业务发展"],
             ["Alianzas estratégicas", "Empresas conjuntas", "Fabricación de marca privada", "Oportunidades OEM", "Capacidad de procesamiento", "Desarrollo regional"])},
]

NEWS = [
 {"slug": "introducing-edvert",
  "title": T("Introducing EDVert", "Memperkenalkan EDVert", "EDVert 品牌介绍", "Presentamos EDVert"),
  "ex": T("A Malaysian aquaculture and food products group built on prawn farming.", "Grup akuakultur dan produk pangan Malaysia yang berakar pada budidaya udang.", "一家以对虾养殖为根基的马来西亚水产与食品集团。", "Un grupo malasio de acuicultura y alimentos con raíces en el cultivo de langostinos.")},
 {"slug": "from-farm-to-product",
  "title": T("From farm to product: why value-added matters", "Dari tambak ke produk: mengapa nilai tambah penting", "从养殖到产品：增值为何重要", "De la granja al producto: por qué importa el valor añadido"),
  "ex": T("How processing and product development turn every harvest into more value.", "Bagaimana pengolahan dan pengembangan produk mengubah setiap panen menjadi nilai lebih.", "加工与产品研发如何让每一次收获创造更多价值。", "Cómo el procesamiento y el desarrollo de productos convierten cada cosecha en más valor.")},
 {"slug": "what-buyers-look-for",
  "title": T("Aquaculture insights: what buyers look for", "Wawasan akuakultur: yang dicari pembeli", "水产养殖洞察：买家关注什么", "Ideas sobre acuicultura: qué buscan los compradores"),
  "ex": T("Quality, consistency and traceable supply matter to modern seafood buyers.", "Mutu, konsistensi, dan pasokan yang dapat dilacak penting bagi pembeli hasil laut modern.", "品质、稳定性和可追溯的供应对现代海鲜买家至关重要。", "La calidad, la consistencia y el suministro trazable importan a los compradores modernos de mariscos.")},
]


# Planned items shown as notes on division pages (from the business plan)
DIVS[1]["plan"] = T("Advanced freezing technology, in collaboration with Agrifreeze.", "Teknologi pembekuan canggih, bekerja sama dengan Agrifreeze.", "与 Agrifreeze 合作，采用先进冷冻技术。", "Tecnología de congelación avanzada, en colaboración con Agrifreeze.")
DIVS[4]["plan"] = T("A retail and F&B concept in Malaysia, then in target markets.", "Konsep ritel dan F&B di Malaysia, lalu di pasar sasaran.", "先在马来西亚开设零售兼餐饮概念店，再拓展至目标市场。", "Un concepto de retail y restauración en Malasia y después en otros mercados.")
DIVS[5]["plan"] = T("A central kitchen and cold-chain processing centre in Johor Bahru.", "Dapur pusat dan pusat pengolahan rantai dingin di Johor Bahru.", "在新山设立中央厨房与冷链加工中心。", "Una cocina central y un centro de procesamiento de cadena de frío en Johor Bahru.")


# ================= BUILDER (settings are the first lines of this part) =================
#!/usr/bin/env python3
"""EDVert site builder. Run:  python3 build.py   -> creates the finished website in the 'site' folder."""
import os, glob, shutil, random, json, html

# ======================= SETTINGS (edit these) =======================
SITE_URL = "https://www.edvert.example"   # leave as is: the live website address is detected automatically
GA_ID = ""            # Google Analytics ID, e.g. "G-XXXXXXXXXX" (leave empty for none)
GSC_VERIFY = ""       # Google Search Console verification code (leave empty for none)
FORM_ENDPOINT = ""    # Contact form address, e.g. a Formspree link "https://formspree.io/f/xxxx"
CONTACT_EMAIL = ""    # optional: shown on the site only when filled in
PHONE = ""
ADDRESS = ""
SOCIAL = {"LinkedIn": "", "Facebook": "", "Instagram": ""}   # paste your page links; empty = hidden
# =====================================================================

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "_build")   # temporary; packed into the single file _worker.js
IMG = OUT
PHOTOS = ROOT
NAV = [("about", "about/"), ("portfolio", "portfolio/"), ("markets", "markets/"), ("sustain", "sustainability/"), ("innov", "innovation/"), ("news", "news/")]


def e(s): return html.escape(s, quote=True)
def tr(k, l): return S[k][l]
def P(l, p=""): return "/" + l + ("-" + p.strip("/").replace("/", "-") if p else "")   # flat URLs: /en-about


# ---------------- placeholder artwork (replaced automatically by files in /photos) ----------------
def art(kind, seed):
    r = random.Random(seed); G = ["#0b3a2f", "#123D32", "#1b5444", "#2a6b57", "#3a806a"]
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 800" preserveAspectRatio="xMidYMid slice"><rect width="1200" height="800" fill="#092C25"/>']
    if kind == "pond":
        for i in range(4):
            for j in range(3):
                x = 40 + i * 290 + r.randint(-8, 8); y = 40 + j * 250 + r.randint(-8, 8)
                o.append(f'<rect x="{x}" y="{y}" width="260" height="215" rx="14" fill="{r.choice(G)}" stroke="#A7B9A5" stroke-width="5"/>')
                for k in range(2):
                    cx, cy = x + 80 + k * 100, y + 105
                    o.append(f'<circle cx="{cx}" cy="{cy}" r="10" fill="#F7F5EF" opacity=".7"/><circle cx="{cx}" cy="{cy}" r="26" fill="none" stroke="#F7F5EF" opacity=".4" stroke-width="2"/><circle cx="{cx}" cy="{cy}" r="44" fill="none" stroke="#F7F5EF" opacity=".2" stroke-width="2"/>')
    elif kind == "frozen":
        for _ in range(70):
            x, y, s = r.randint(0, 1200), r.randint(0, 800), r.randint(20, 70); c = r.choice(["#A7B9A5", "#F7F5EF", "#D9D0BE"])
            for a in ((s, 0), (0, s), (s * .7, s * .7), (s * .7, -s * .7)):
                o.append(f'<line x1="{x-a[0]}" y1="{y-a[1]}" x2="{x+a[0]}" y2="{y+a[1]}" stroke="{c}" stroke-width="3" opacity=".5"/>')
    elif kind == "food":
        for _ in range(26):
            x, y, s = r.randint(60, 1140), r.randint(60, 740), r.randint(40, 110)
            o.append(f'<ellipse cx="{x}" cy="{y}" rx="{s}" ry="{s*.7:.0f}" fill="{r.choice(["#B88B5A","#D9D0BE","#1b5444"])}" opacity=".85" transform="rotate({r.randint(0,180)} {x} {y})"/>')
    elif kind == "ingredient":
        for _ in range(220):
            o.append(f'<circle cx="{r.randint(0,1200)}" cy="{r.randint(0,800)}" r="{r.randint(4,30)}" fill="{r.choice(["#B88B5A","#D9D0BE","#A7B9A5","#2a6b57"])}" opacity=".8"/>')
    elif kind == "brand":
        for i in range(5):
            x = 80 + i * 220; h = r.randint(300, 560)
            o.append(f'<rect x="{x}" y="{780-h}" width="170" height="{h}" rx="8" fill="{r.choice(G)}" stroke="#D9D0BE" stroke-width="3"/><rect x="{x}" y="{780-h+h*.35:.0f}" width="170" height="60" fill="#B88B5A"/>')
    else:
        pts = [(r.randint(80, 1120), r.randint(80, 720)) for _ in range(16)]
        for a in pts:
            for b in pts:
                if abs(a[0] - b[0]) + abs(a[1] - b[1]) < 380: o.append(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="#A7B9A5" opacity=".4" stroke-width="2"/>')
        for a in pts: o.append(f'<circle cx="{a[0]}" cy="{a[1]}" r="{r.randint(8,18)}" fill="#B88B5A"/>')
    o.append('<text x="24" y="776" font-size="22" fill="#F7F5EF" opacity=".6" font-family="sans-serif">Placeholder image</text></svg>')
    return "".join(o)


SLOTS = {"hero": ("pond", 1)}          # only 7 real image files are made; everything else re-uses them
for i, d in enumerate(DIVS): SLOTS[f"div{i+1}"] = (d["kind"], 20 + i)
ALIAS = {"intro": "div1", "phil": "div2", "growth": "div6", "about": "div1", "sus": "div1", "markets": "div5", "innov": "div3", "heritage": "div4", "farm": "div1",
         "ph-about": "hero", "ph-portfolio": "hero", "ph-markets": "hero", "ph-sus": "hero", "ph-innov": "hero", "ph-news": "hero", "ph-contact": "hero", "ph-legal": "hero",
         "news1": "div1", "news2": "div3", "news3": "div2"}
IMGFILE = {}
HERO_VIDEO = None


def make_images():
    global HERO_VIDEO
    os.makedirs(IMG, exist_ok=True)
    for slot, (kind, seed) in SLOTS.items():
        found = [f for ext in ("jpg", "jpeg", "png", "webp", "avif") for f in glob.glob(os.path.join(PHOTOS, f"photo-{slot}.{ext}"))]
        if found:
            IMGFILE[slot] = os.path.basename(found[0])
        else:
            name = f"img-{slot}.svg"; open(os.path.join(IMG, name), "w").write(art(kind, seed)); IMGFILE[slot] = name
    for a, tg in ALIAS.items(): IMGFILE[a] = IMGFILE[tg]
    if os.path.isfile(os.path.join(PHOTOS, "photo-hero.mp4")): HERO_VIDEO = "/photo-hero.mp4"


def img(slot, alt, lazy=True, cls=""):
    return f'<img src="/{IMGFILE[slot]}" alt="{e(alt)}" width="1200" height="800"{" loading=lazy decoding=async" if lazy else ""}{f" class={cls}" if cls else ""}>'


# ---------------- logo, favicon, social image ----------------
MARK = '<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M24 4c12 2 20 12 17 24-2 8-9 14-17 16 2-8 0-14-6-18 5 0 9-3 10-8-6 1-10-3-11-9 3-3 6-4 7-5z" fill="#B88B5A"/><path d="M24 44C12 42 6 34 7 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"/></svg>'


def logo(l): return f'<a class="logo" href="{P(l)}" aria-label="EDVert">{MARK}<span>EDVert</span></a>'


def make_brand():
    os.makedirs(OUT, exist_ok=True)
    fav = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><rect width="48" height="48" rx="10" fill="#123D32"/><g transform="translate(6 6) scale(.75)">' + MARK.split(">", 1)[1].replace("currentColor", "#F7F5EF").replace("</svg>", "") + "</g></svg>"
    open(os.path.join(OUT, "favicon.svg"), "w").write(fav)
    try:
        from PIL import Image, ImageDraw, ImageFont
        def font(sz):
            for f in ("DejaVuSerif-Bold.ttf", "DejaVuSerif.ttf"):
                try: return ImageFont.truetype(f, sz)
                except Exception: pass
            return ImageFont.load_default()
        def icon(n):
            im = Image.new("RGB", (n, n), "#123D32"); d = ImageDraw.Draw(im)
            d.ellipse((n*.22, n*.18, n*.78, n*.74), fill="#B88B5A"); d.text((n*.5, n*.5), "E", fill="#F7F5EF", font=font(int(n*.5)), anchor="mm"); return im
        icon(64).save(os.path.join(OUT, "favicon.ico"), sizes=[(32, 32), (48, 48)])
        og = Image.new("RGB", (1200, 630), "#092C25"); d = ImageDraw.Draw(og)
        d.rectangle((0, 0, 14, 630), fill="#B88B5A"); d.text((80, 250), "EDVert", fill="#F7F5EF", font=font(130), anchor="lm")
        d.text((80, 380), S["tagline"]["en"], fill="#D9D0BE", font=font(40), anchor="lm"); d.text((80, 450), S["group"]["en"], fill="#A7B9A5", font=font(28), anchor="lm")
        og.save(os.path.join(OUT, "og-image.png"))
    except Exception as ex:
        print("Note: PNG icons skipped (", ex, ")")


# ---------------- page shell ----------------
def head(l, path, title, desc):
    alts = "".join(f'<link rel="alternate" hreflang="{HL[x]}" href="{SITE_URL}{P(x, path)}">' for x in L) + f'<link rel="alternate" hreflang="x-default" href="{SITE_URL}{P("en", path)}">'
    ga = f'<script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag("js",new Date());gtag("config","{GA_ID}")</script>' if GA_ID else ""
    gsc = f'<meta name="google-site-verification" content="{e(GSC_VERIFY)}">' if GSC_VERIFY else ""
    u = SITE_URL + P(l, path)
    return (f'<!doctype html><html lang="{HL[l]}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{e(title)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{u}">{alts}<meta name="theme-color" content="#092C25">'
            '<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon.ico" sizes="any">'
            f'<meta property="og:type" content="website"><meta property="og:site_name" content="EDVert"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">'
            f'<meta property="og:url" content="{u}"><meta property="og:image" content="{SITE_URL}/og-image.png"><meta property="og:locale" content="{OG[l]}">'
            f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(title)}"><meta name="twitter:description" content="{e(desc)}"><meta name="twitter:image" content="{SITE_URL}/og-image.png">'
            f'{gsc}{ga}<link rel="stylesheet" href="/style.css"><script>document.documentElement.classList.add("js")</script>')


def header(l, path):
    items = "".join(f'<li><a href="{P(l, p)}"{" aria-current=page" if path.startswith(p) else ""}>{e(tr(k, l))}</a></li>' for k, p in NAV)
    langs = "".join(f'<li><a href="{P(x, path)}" hreflang="{HL[x]}" lang="{HL[x]}"{" aria-current=true" if x == l else ""}>{NATIVE[x]}</a></li>' for x in L)
    return (f'<a class="skip" href="#main">{e(tr("skip", l))}</a><header class="hdr"><div class="wrap">{logo(l)}'
            f'<nav id="nav" aria-label="Main"><ul>{items}</ul></nav>'
            f'<details class="lang"><summary aria-label="{e(tr("lang", l))}">&#127760; {SHORT[l]}</summary><ul>{langs}</ul></details>'
            f'<a class="btn" href="{P(l, "contact/")}">{e(tr("contact", l))}</a>'
            f'<button class="menu-btn" aria-expanded="false" aria-controls="nav">{e(tr("menu", l))}</button></div></header>')


def footer(l):
    divs = "".join(f'<li><a href="{P(l, "portfolio/") + "#" + d["slug"]}">{e(d["name"][l])}</a></li>' for d in DIVS)
    comp = "".join(f'<li><a href="{P(l, p)}">{e(tr(k, l))}</a></li>' for k, p in NAV + [("contact", "contact/")])
    soc = "".join(f'<li><a href="{u}" rel="noopener" target="_blank">{n}</a></li>' for n, u in SOCIAL.items() if u) or ''
    langs = "".join(f'<a href="{P(x, "")}" hreflang="{HL[x]}" lang="{HL[x]}">{NATIVE[x]}</a>' for x in L)
    return (f'<footer class="ftr"><div class="wrap"><div class="g"><div>{logo(l)}<p>{e(tr("tagline", l))}</p><p style="margin-top:.8rem;opacity:.8">{e(tr("group", l))}</p></div>'
            f'<div><h4>EDVert</h4><ul>{comp}</ul></div><div><h4>{e(tr("portfolio", l))}</h4><ul>{divs}</ul></div>'
            f'<div><h4>{e(tr("contact", l))}</h4><ul>{"".join(f"<li>{e(v)}</li>" for v in (CONTACT_EMAIL, PHONE, ADDRESS) if v)}{soc}</ul></div></div>'
            f'<div class="bar"><span>&copy; EDVert. {e(tr("rights", l))}</span><span class="langs">{langs}</span>'
            f'<span><a href="{P(l, "legal/") + "#privacy"}">{e(tr("privacy", l))}</a> &nbsp; <a href="{P(l, "legal/") + "#terms"}">{e(tr("terms", l))}</a></span></div></div></footer>')


def modal(l):
    return (f'<dialog id="enquiry" aria-labelledby="mh"><button class="x" data-close aria-label="{e(tr("close", l))}">&times;</button>'
            f'<h2 id="mh">{e(tr("pop_h", l))}</h2><p>{e(tr("pop_p", l))}</p><a class="btn" href="{P(l, "contact/")}">{e(tr("pop_cta", l))}</a></dialog>')


def page(l, path, title, desc, body, crumbs=(), home=False):
    ld = [{"@context": "https://schema.org", "@type": "Organization", "name": "EDVert", "url": SITE_URL + "/", "logo": SITE_URL + "/favicon.svg",
           "slogan": S["tagline"]["en"], "description": S["intro_p"]["en"], "areaServed": ["SG", "MY"]}]
    if crumbs:
        ld.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE_URL + P(l, p)} for i, (n, p) in enumerate([(tr("home", l), "")] + list(crumbs))]})
    cfg = f'<script>window.EDV={{formEndpoint:{json.dumps(FORM_ENDPOINT or "/api/contact")}}}</script>'
    fab = "" if path.startswith("contact") else f'<a class="btn fab" href="{P(l, "contact/")}">{e(tr("contact", l))}</a>'
    out = (head(l, path, title, desc) + f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head><body{" data-home=1" if home else ""}>'
           + header(l, path) + f'<main id="main">{body}</main>' + footer(l) + fab + modal(l) + cfg + '<script src="/main.js" defer></script></body></html>')
    open(os.path.join(OUT, P(l, path).lstrip("/") + ".html"), "w", encoding="utf-8").write(out)
    SITEMAP.append(path)


def phero(l, slot, title, lead, crumbs):
    c = "".join(f'<li>{"<a href=" + P(l, p) + ">" + e(n) + "</a>" if p is not None else e(n)}</li>' for n, p in [(tr("home", l), "")] + list(crumbs))
    return (f'<header class="phero">{img(slot, "", lazy=False)}<div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><ol>{c}</ol></nav>'
            f'<h1>{e(title)}</h1><p class="lead">{e(lead)}</p></div></header>')


def cta(l):
    return (f'<section class="sand"><div class="wrap cta"><h2>{e(tr("partner_h", l))}</h2><p>{e(tr("partner_p", l))}</p>'
            f'<div class="btns"><a class="btn" href="{P(l, "contact/")}" style="background:var(--g);border-color:var(--g);color:var(--iv)">{e(tr("cta_conv", l))}</a>'
            f'<button class="btn ghost" data-modal style="color:var(--g)">{e(tr("pop_cta", l))}</button></div></div></section>')


def split(l, slot, h, ps, rev=False, extra="", cls="", alt=""):
    return (f'<section class="{cls}"><div class="wrap split{" rev" if rev else ""}"><div class="media" data-reveal>{img(slot, alt or h)}</div>'
            f'<div><h2>{e(h)}</h2>{"".join(f"<p>{e(p)}</p>" for p in ps)}{extra}</div></div></section>')


def plist(items): return '<ul class="pts">' + "".join(f"<li>{e(i)}</li>" for i in items) + "</ul>"
def title(l, name): return f"{name} | EDVert"


SITEMAP = []


def roadmap(l):
    c = "".join(f'<li><span class="when">{e(tr("road_t", l)[i])}</span><div><h3>{e(tr("road_h4", l)[i])}</h3><p>{e(tr("road_p4", l)[i])}</p></div></li>' for i in range(4))
    return f'<section><div class="wrap"><h2>{e(tr("road_h", l))}</h2><p class="note">{e(tr("road_note", l))}</p><ol class="road">{c}</ol></div></section>'


def ents(l):
    names = ["Penggarang Farms Sdn Bhd", "Repromax Sdn Bhd", "EDVert Pte Ltd"]
    c = "".join(f'<div><span class="tag" style="margin:0">{e(tr("ent_r", l)[i])}</span><h3>{names[i]}</h3><p>{e(tr("ent_p", l)[i])}</p></div>' for i in range(3))
    return f'<section class="dark"><div class="wrap"><h2>{e(tr("ent_h", l))}</h2><div class="ents">{c}</div></div></section>'


def build_lang(l):
    t = lambda k: tr(k, l)
    # ---- home ----
    eco_rows = "".join(f'<a class="eco-row" href="{P(l, "portfolio/") + "#" + d["slug"]}"><h3>{e(d["name"][l])}</h3><p>{e(d["desc"][l])}</p>'
                       f'<span class="go">{e(t("explore_div"))} &rarr;</span><div class="m">{img(f"div{i+1}", d["name"][l])}</div></a>' for i, d in enumerate(DIVS))
    stage = "".join(img(f"div{i+1}", d["name"][l]) for i, d in enumerate(DIVS))
    chain = "".join(f'<li style="--i:{i}">{e(s)}</li>' for i, s in enumerate(t("chain")))
    mk = "".join(f"<li>{e(m)}</li>" for m in t("mk"))
    vid = f'<video autoplay muted loop playsinline poster="/{IMGFILE["hero"]}"><source src="{HERO_VIDEO}" type="video/mp4"></video>' if HERO_VIDEO else ""
    body = (f'<section class="hero" aria-labelledby="h1">{img("hero", t("hero_h"), lazy=False, cls="hero-bg")}{vid}<div class="wrap"><h1 id="h1"><span><i>{e(t("hero_h"))}</i></span></h1>'
            f'<p>{e(t("hero_p"))}</p><div class="btns"><a class="btn" href="{P(l, "portfolio/")}">{e(t("cta_explore"))}</a><a class="btn ghost" href="{P(l, "contact/")}">{e(t("cta_partner"))}</a></div></div>'
            f'<a class="scroll" href="#intro"><span>{e(t("scroll"))}</span><b></b></a></section>'
            f'<section id="intro"><div class="wrap split"><div><h2>{e(t("intro_h"))}</h2><p class="lead">{e(t("intro_p"))}</p><div class="btns"><a class="link" href="{P(l, "about/")}">{e(t("cta_discover"))} &rarr;</a></div></div>'
            f'<div class="media" data-reveal>{img("intro", t("intro_h"))}</div></div></section>'
            + split(l, "heritage", t("heritage_h"), [t("heritage_p")], rev=True, cls="sand", extra=f'<div class="btns"><a class="link" href="{P(l, "about/")}">{e(t("story_h"))} &rarr;</a></div>') +
            f'<section class="dark"><div class="wrap"><h2>{e(t("eco_h"))}</h2><div class="eco"><div class="eco-list">{eco_rows}</div><div class="eco-stage" aria-hidden="true">{stage}</div></div></div></section>'
            f'<section><div class="wrap"><h2>{e(t("chain_h"))}</h2><p class="lead">{e(t("chain_p"))}</p><ol class="chain" data-reveal>{chain}</ol></div></section>'
            f'<section class="green phil"><div class="wrap split"><div><h2 class="big">{e(t("phil_h"))}</h2><p>{e(t("phil_p"))}</p></div><div class="media" data-reveal>{img("phil", t("phil_h"))}</div></div></section>'
            f'<section><div class="wrap cols"><div><h2>{e(t("markets_h"))}</h2><p class="lead">{e(t("markets_p"))}</p><div class="btns"><a class="link" href="{P(l, "markets/")}">{e(t("mk_page_h"))} &rarr;</a></div></div><ul class="rows">{mk}</ul></div></section>'
            + split(l, "growth", t("growth_h"), [t("growth_p")], rev=True, cls="sand", extra=f'<div class="btns"><a class="link" href="{P(l, "innovation/")}">{e(t("cta_vision"))} &rarr;</a></div>') + cta(l))
    page(l, "", f'EDVert | {t("group")}', t("intro_p"), body, home=True)

    # ---- about ----
    vm = (f'<section class="green"><div class="wrap cols even"><div><h2>{e(t("vision_h"))}</h2><p>{e(t("vision_p"))}</p></div><div><h2>{e(t("mission_h"))}</h2><p>{e(t("mission_p"))}</p></div></div></section>')
    body = (phero(l, "ph-about", t("about_h"), t("tagline"), [(t("about_h"), None)]) + split(l, "about", t("who_h"), [t("intro_p"), t("hero_p")]) + split(l, "ph-about", t("story_h"), [t("story_p"), t("story2_p")], rev=True, cls="sand") + ents(l)
            + vm + split(l, "phil", t("phil_h"), [t("phil_p")]) + f'<section class="sand"><div class="wrap cols"><div><h2>{e(t("approach_h"))}</h2></div><p class="lead" style="margin-top:0">{e(t("approach_p"))}</p></div></section>'
            + split(l, "growth", t("growth_h"), [t("growth_p")], rev=True) + f'<section class="dark"><div class="wrap cols"><h2>{e(t("leader_h"))}</h2><p class="lead" style="margin-top:0">{e(t("leader_p"))}</p></div></section>' + cta(l))
    page(l, "about/", title(l, t("about_h")), t("intro_p"), body, [(t("about_h"), "about/")])

    # ---- portfolio (all six divisions on one page) ----
    farm = split(l, "farm", t("farm_h"), [t("farm_p")], rev=True, cls="sand", extra=f'<h3 style="margin-top:2rem">{e(t("species_h"))}</h3><ul class="pts"><li><b>{e(t("tiger_h"))}.</b> {e(t("tiger_p"))}</li><li><b>{e(t("vann_h"))}.</b> {e(t("vann_p"))}</li></ul>')
    secs = ""
    for i, d in enumerate(DIVS):
        note = f'<p class="note">{e(t("concept_note"))}</p>' if d["slug"] == "consumer-brands-retail" else ""
        if "plan" in d: note += f'<p class="note"><b>{e(t("plan"))}:</b> {e(d["plan"][l])}</p>'
        secs += split(l, f"div{i+1}", d["name"][l], [d["desc"][l]], rev=i % 2 == 1, cls="sand" if i % 2 else "", extra=plist(d["items"][l]) + note).replace('<section class="', f'<section id="{d["slug"]}" class="', 1)
        if i == 0: secs += farm
    body = phero(l, "ph-portfolio", t("port_h"), t("group"), [(t("portfolio"), None)]) + secs + cta(l)
    page(l, "portfolio/", title(l, t("port_h")), f'{t("group")}. {t("eco_h")}.', body, [(t("portfolio"), "portfolio/")])

    # ---- markets ----
    body = (phero(l, "ph-markets", t("mk_page_h"), t("markets_h"), [(t("markets"), None)]) + f'<section><div class="wrap cols"><div><h2>{e(t("markets_h"))}</h2><p class="lead">{e(t("markets_p"))}</p></div><ul class="rows">{mk}</ul></div></section>' + cta(l))
    page(l, "markets/", title(l, t("mk_page_h")), t("markets_p"), body, [(t("markets"), "markets/")])

    # ---- sustainability ----
    items = "".join(f'<li>{e(s)}<span class="tag">{e(t("aspiration"))}</span></li>' for s in t("sus_items"))
    body = (phero(l, "ph-sus", t("sus_h"), t("sus_p"), [(t("sustain"), None)]) + f'<section><div class="wrap split"><div><h2>{e(t("sus_h"))}</h2><ul class="pts">{items}</ul></div><div class="media" data-reveal>{img("sus", t("sus_h"))}</div></div></section>' + cta(l))
    page(l, "sustainability/", title(l, t("sus_h")), t("sus_p"), body, [(t("sustain"), "sustainability/")])

    # ---- innovation ----
    steps = "".join(f'<li style="--i:{i}">{e(s)}</li>' for i, s in enumerate(t("innov_items")))
    body = (phero(l, "ph-innov", t("innov_h"), t("growth_p"), [(t("innov"), None)]) + f'<section><div class="wrap"><h2>{e(t("chain_h"))}</h2><p class="lead">{e(t("chain_p"))}</p><ol class="chain" data-reveal>{"".join(f"<li style=--i:{i}>{e(s)}</li>" for i, s in enumerate(t("chain")))}</ol></div></section>'
            + f'<section class="green"><div class="wrap"><h2>{e(t("innov_h"))}</h2><ol class="chain light" data-reveal style="grid-template-columns:none">{steps}</ol></div></section>'.replace('style="grid-template-columns:none"', "") + roadmap(l) + cta(l))
    page(l, "innovation/", title(l, t("innov_h")), t("growth_p"), body, [(t("innov"), "innovation/")])

    # ---- news ----
    cards = "".join(f'<article class="post"><div class="media">{img(f"news{i+1}", n["title"][l])}</div><span class="tag" style="margin:1rem 0 0">{e(t("sample"))}</span><h3>{e(n["title"][l])}</h3><p>{e(n["ex"][l])}</p></article>' for i, n in enumerate(NEWS))
    body = phero(l, "ph-news", t("news_h"), t("news_p"), [(t("news"), None)]) + f'<section><div class="wrap"><div class="grid3">{cards}</div><p class="note">{e(t("sample_note"))}</p></div></section>' + cta(l)
    page(l, "news/", title(l, t("news_h")), t("news_p"), body, [(t("news"), "news/")])

    # ---- contact ----
    opts = "".join(f"<option>{e(c)}</option>" for c in t("cats"))
    fld = lambda k, name, typ="text", req=True: f'<div><label for="f-{name}">{e(t(k))}{" *" if req else ""}</label><input id="f-{name}" name="{name}" type="{typ}"{" required" if req else ""} autocomplete="{ {"name":"name","company":"organization","email":"email","country":"country-name","phone":"tel"}[name] }"><div class="err" aria-live="polite"></div></div>'
    form = (f'<form id="contact-form" novalidate data-req="{e(t("e_req"))}" data-email="{e(t("e_email"))}" data-ok="{e(t("e_ok"))}" data-fail="{e(t("e_fail"))}">'
            f'<div class="row2">{fld("f_name", "name")}{fld("f_company", "company")}</div><div class="row2">{fld("f_email", "email", "email")}{fld("f_country", "country")}</div>'
            f'<div class="row2">{fld("f_phone", "phone", "tel", False)}<div><label for="f-category">{e(t("f_cat"))}</label><select id="f-category" name="category">{opts}</select></div></div>'
            f'<div><label for="f-message">{e(t("f_msg"))} *</label><textarea id="f-message" name="message" required></textarea><div class="err" aria-live="polite"></div></div>'
            f'<div><div class="chk"><input id="f-consent" name="consent" type="checkbox"><label for="f-consent">{e(t("f_consent"))}</label></div><div class="err" aria-live="polite"></div></div>'
            f'<input class="hp" name="website" tabindex="-1" autocomplete="off" aria-hidden="true"><button class="btn" type="submit">{e(t("f_send"))}</button><div class="status" role="status"></div></form>')
    rows = [(t("c_email"), CONTACT_EMAIL), (t("c_tel"), PHONE), (t("c_addr"), ADDRESS)]
    info = '<dl class="info">' + "".join(f"<dt>{e(k)}</dt><dd>{e(v)}</dd>" for k, v in rows if v) + "</dl>" if any(v for _, v in rows) else f'<p>{e(t("partner_p"))}</p>'
    body = phero(l, "ph-contact", t("contact_h"), t("partner_p"), [(t("contact"), None)]) + f'<section><div class="wrap cols"><div><h2>{e(t("contact"))}</h2>{info}</div>{form}</div></section>'
    page(l, "contact/", title(l, t("contact")), t("partner_p"), body, [(t("contact"), "contact/")])

    # ---- legal (privacy + terms on one page) ----
    secs = "".join(f'<section id="{k}"><div class="wrap prose"><h2>{e(t(k))}</h2><p>{e(t("legal_ph"))}</p></div></section>' for k in ("privacy", "terms"))
    page(l, "legal/", title(l, f'{t("privacy")} & {t("terms")}'), t("tagline"), phero(l, "ph-legal", f'{t("privacy")} & {t("terms")}', t("tagline"), [(t("privacy"), None)]) + secs, [(t("privacy"), "legal/")])


def finish():
    paths = sorted(set(SITEMAP), key=lambda p: (p != "", p))
    urls = ""
    for p in paths:
        for l in L:
            alts = "".join(f'<xhtml:link rel="alternate" hreflang="{HL[x]}" href="{SITE_URL}{P(x, p)}"/>' for x in L) + f'<xhtml:link rel="alternate" hreflang="x-default" href="{SITE_URL}{P("en", p)}"/>'
            urls += f"<url><loc>{SITE_URL}{P(l, p)}</loc>{alts}</url>"
    open(os.path.join(OUT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">' + urls + "</urlset>")
    open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n")
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(
        f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>EDVert</title><meta name="viewport" content="width=device-width,initial-scale=1"><link rel="canonical" href="{SITE_URL}/en">'
        f'<meta name="description" content="{e(S["intro_p"]["en"])}"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><meta http-equiv="refresh" content="0;url=/en">'
        '<script>var m={id:"id",zh:"zh",es:"es"},c=(navigator.language||"en").slice(0,2);location.replace("/"+(m[c]||"en"))</script></head><body><a href="/en">EDVert</a></body></html>')
    open(os.path.join(OUT, "style.css"), "w", encoding="utf-8").write(CSS); open(os.path.join(OUT, "main.js"), "w", encoding="utf-8").write(JS)
    open(os.path.join(OUT, "404.html"), "w", encoding="utf-8").write('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex"><meta name="viewport" content="width=device-width,initial-scale=1"><title>404 | EDVert</title></head><body style="font-family:system-ui;padding:4rem"><h1>404</h1><p><a href="/en">EDVert</a></p></body></html>')


TYPES = {".html": "text/html; charset=utf-8", ".css": "text/css; charset=utf-8", ".js": "text/javascript; charset=utf-8", ".svg": "image/svg+xml", ".xml": "application/xml", ".txt": "text/plain; charset=utf-8", ".png": "image/png", ".ico": "image/x-icon"}


def pack():
    """Put the whole website into ONE file, _worker.js, which Cloudflare Pages runs."""
    import base64
    files = {}
    for f in sorted(os.listdir(OUT)):
        ext = os.path.splitext(f)[1]; data = open(os.path.join(OUT, f), "rb").read()
        key = "/" if f == "index.html" else "/" + (f[:-5] if ext == ".html" else f)
        binary = ext in (".png", ".ico")
        files[key] = [TYPES[ext], base64.b64encode(data).decode() if binary else data.decode("utf-8"), 1 if binary else 0]
    js = json.dumps(files, ensure_ascii=False).replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")
    worker = """// EDVert website - generated by build.py. Contains every page, style and image. Do not edit by hand.
const FILES = %s;
const TOKEN = %s;   // placeholder address in the pages, swapped for the real live address on each request
const SEC = {"X-Content-Type-Options": "nosniff", "Referrer-Policy": "strict-origin-when-cross-origin", "X-Frame-Options": "SAMEORIGIN"};
function body(f) { if (!f[2]) return f[1]; const s = atob(f[1]), u = new Uint8Array(s.length); for (let i = 0; i < s.length; i++) u[i] = s.charCodeAt(i); return u; }
async function enquiry(request, env) {
  const J = {"Content-Type": "application/json"};
  try {
    const d = await request.json();
    if (!d.name || !d.email || !d.message || String(d.message).length > 5000) return new Response('{"ok":false}', {status: 400, headers: J});
    const rec = {time: new Date().toISOString(), name: d.name, company: d.company, email: d.email, country: d.country, phone: d.phone, category: d.category, message: d.message, language: d.language};
    console.log("ENQUIRY " + JSON.stringify(rec));   // visible in Cloudflare > your project > Observability > Logs
    if (env && env.ENQUIRIES) await env.ENQUIRIES.put("enquiry-" + Date.now(), JSON.stringify(rec));
    return new Response('{"ok":true}', {headers: J});
  } catch (e) { return new Response('{"ok":false}', {status: 400, headers: J}); }
}
export default {
  async fetch(request, env) {
    let p; try { p = decodeURIComponent(new URL(request.url).pathname); } catch (e) { p = "/"; }
    if (p.length > 1 && p.endsWith("/")) p = p.slice(0, -1);
    if (p.endsWith(".html")) p = p.slice(0, -5);
    if (p === "/api/contact" && request.method === "POST") return enquiry(request, env);
    const f = FILES[p];
    if (f && p !== "/404") {
      const page = f[0].startsWith("text/html");
      const origin = new URL(request.url).origin;
      const txt = !f[2] && f[0] !== "text/javascript; charset=utf-8" && f[0] !== "text/css; charset=utf-8";
      return new Response(request.method === "HEAD" ? null : (txt ? f[1].split(TOKEN).join(origin) : body(f)), {headers: Object.assign({"Content-Type": f[0], "Cache-Control": page ? "public, max-age=300" : "public, max-age=86400"}, SEC)});
    }
    if (env && env.ASSETS && p.startsWith("/photo-")) { const r = await env.ASSETS.fetch(request); if (r.status !== 404) return r; }   // your own photos, if you add any
    return new Response(FILES["/404"][1], {status: 404, headers: Object.assign({"Content-Type": FILES["/404"][0]}, SEC)});
  }
};
""" % (js, json.dumps(SITE_URL))
    open(os.path.join(ROOT, "_worker.js"), "w", encoding="utf-8").write(worker)




# ================= STYLES (CSS) =================
CSS = r''':root{--g:#123D32;--ev:#092C25;--iv:#F7F5EF;--sg:#A7B9A5;--sd:#D9D0BE;--ch:#252B28;--cu:#B88B5A;
--serif:"Iowan Old Style","Palatino Linotype",Palatino,Georgia,"Songti SC","Noto Serif SC","Source Han Serif SC",serif;
--sans:system-ui,-apple-system,"Segoe UI",Roboto,"PingFang SC","Microsoft YaHei","Noto Sans SC",sans-serif}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth}
body{font:400 1.0625rem/1.65 var(--sans);color:var(--ch);background:var(--iv);-webkit-font-smoothing:antialiased}
body.lock{overflow:hidden}
img,svg{display:block;max-width:100%}
a{color:inherit}
ul,ol{list-style:none}
h1,h2,h3{font-family:var(--serif);font-weight:500;line-height:1.08;letter-spacing:-.015em}
h1{font-size:clamp(2.5rem,7.2vw,5.8rem)}
h2{font-size:clamp(1.9rem,4.6vw,3.5rem)}
h3{font-size:1.4rem;line-height:1.2}
:lang(zh-Hans) h1,:lang(zh-Hans) h2,:lang(zh-Hans) h3{letter-spacing:0;line-height:1.25}
p{max-width:62ch}
.wrap{width:min(1200px,100% - 2.5rem);margin-inline:auto}
section{padding:clamp(4rem,9vw,8rem) 0}
.dark{background:var(--ev);color:var(--iv)}
.green{background:var(--g);color:var(--iv)}
.sand{background:var(--sd)}
.lead{font-size:clamp(1.1rem,2vw,1.35rem);margin-top:1.4rem}
:focus-visible{outline:3px solid var(--cu);outline-offset:3px}
.skip{position:absolute;left:-999px;top:0;background:var(--cu);color:var(--ev);padding:.6rem 1rem;z-index:99}
.skip:focus{left:0}
.btn{display:inline-block;text-decoration:none;font-weight:600;padding:.95rem 1.7rem;border-radius:3px;background:var(--cu);color:var(--ev);border:2px solid var(--cu);transition:background .25s,color .25s,transform .25s;cursor:pointer;font-family:inherit;font-size:1rem}
.btn:hover{background:transparent;color:var(--cu)}
.btn.ghost{background:transparent;color:inherit;border-color:currentColor}
.btn.ghost:hover{background:var(--iv);color:var(--ev)}
.link{font-weight:600;text-decoration:none;border-bottom:2px solid var(--cu);padding-bottom:2px}
.link:hover{color:var(--cu)}
.btns{display:flex;gap:1rem;flex-wrap:wrap;margin-top:2rem}
/* header */
.hdr{position:fixed;inset:0 0 auto;z-index:50;color:var(--iv);transition:background .3s,box-shadow .3s}
.hdr.scrolled,.hdr.open{background:rgba(9,44,37,.96);backdrop-filter:blur(8px)}
.hdr .wrap{display:flex;align-items:center;gap:1.5rem;height:4.5rem}
.logo{display:flex;align-items:center;gap:.6rem;text-decoration:none;font:600 1.5rem var(--serif);margin-right:auto}
.logo svg{width:2.1rem;height:2.1rem}
#nav ul{display:flex;gap:1.6rem;align-items:center}
#nav a{text-decoration:none;font-size:.95rem;opacity:.85;padding:.3rem 0;border-bottom:2px solid transparent}
#nav a:hover,#nav a[aria-current]{opacity:1;border-color:var(--cu)}
.hdr .btn{padding:.6rem 1.1rem;font-size:.9rem}
.lang{position:relative}
.lang summary{cursor:pointer;list-style:none;font-size:.9rem;padding:.4rem .7rem;border:1px solid rgba(247,245,239,.4);border-radius:3px}
.lang summary::-webkit-details-marker{display:none}
.lang ul{position:absolute;right:0;top:calc(100% + .4rem);background:var(--iv);color:var(--ch);border-radius:4px;min-width:11rem;padding:.4rem;box-shadow:0 10px 30px rgba(0,0,0,.25)}
.lang li a{display:block;padding:.5rem .7rem;text-decoration:none;border-radius:3px}
.lang li a:hover,.lang li a[aria-current]{background:var(--sd)}
.menu-btn{display:none;background:none;border:0;color:inherit;font:inherit;cursor:pointer;padding:.5rem}
@media(max-width:980px){
 .menu-btn{display:block}
 #nav{position:fixed;inset:4.5rem 0 0;background:var(--ev);padding:2rem 1.5rem;transform:translateX(100%);transition:transform .35s;overflow:auto}
 .hdr.open #nav{transform:none}
 #nav ul{flex-direction:column;align-items:flex-start;gap:1.2rem}
 #nav a{font:500 1.8rem var(--serif);opacity:1}
 .hdr .wrap>.btn{display:none}
}
/* hero */
.hero{position:relative;min-height:100svh;display:flex;align-items:flex-end;color:var(--iv);overflow:hidden;padding:8rem 0 clamp(4.5rem,11vh,7rem);background:var(--ev)}
.hero-bg,.hero video{position:absolute;inset:-6%;width:112%;height:112%;object-fit:cover;animation:drift 45s ease-in-out infinite alternate}
.hero::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(9,44,37,.55) 0%,rgba(9,44,37,.35) 40%,rgba(9,44,37,.9) 100%)}
.hero .wrap{position:relative;z-index:1}
.hero h1{max-width:15ch}
:lang(zh-Hans) .hero h1,:lang(zh-Hans) .phero h1{max-width:14em}
.hero h1 span{display:block;overflow:hidden;padding-bottom:.1em}
.hero h1 i{display:block;font-style:normal;transform:translateY(105%);animation:up 1.1s .15s cubic-bezier(.2,.7,.2,1) forwards}
.hero p{font-size:clamp(1.05rem,2vw,1.35rem);margin-top:1.6rem;max-width:46ch;opacity:0;animation:fade 1s .9s forwards}
.hero .btns{opacity:0;animation:fade 1s 1.15s forwards}
.scroll{position:absolute;right:max(1.25rem,calc(50% - 600px));bottom:2rem;z-index:1;display:flex;flex-direction:column;align-items:center;gap:.6rem;font-size:.8rem;color:var(--iv);text-decoration:none}
.scroll b{width:1px;height:3.5rem;background:rgba(247,245,239,.3);position:relative;overflow:hidden}
.scroll b::after{content:"";position:absolute;inset:0;background:var(--cu);animation:line 2s infinite}
@keyframes up{to{transform:none}}
@keyframes fade{to{opacity:1}}
@keyframes drift{from{transform:scale(1) translate(0,0)}to{transform:scale(1.08) translate(-2%,-1.5%)}}
@keyframes line{0%{transform:translateY(-100%)}100%{transform:translateY(100%)}}
/* page hero */
.phero{position:relative;background:var(--ev);color:var(--iv);padding:10rem 0 clamp(3rem,7vw,5.5rem);overflow:hidden}
.phero img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.28}
.phero .wrap{position:relative}
.phero h1{font-size:clamp(2.2rem,6vw,4.6rem);max-width:18ch}
.phero .lead{max-width:56ch;opacity:.9}
.crumbs{font-size:.88rem;margin-bottom:1.6rem;opacity:.8}
.crumbs ol{display:flex;flex-wrap:wrap;gap:.5rem}
.crumbs li+li::before{content:"/";margin-right:.5rem;opacity:.6}
.crumbs a{text-decoration:none;border-bottom:1px solid rgba(247,245,239,.4)}
/* splits */
.split{display:grid;gap:clamp(2rem,6vw,5rem);align-items:center}
@media(min-width:900px){.split{grid-template-columns:1fr 1fr}.split.rev .media{order:2}.split.wide{grid-template-columns:5fr 6fr}}
.split p+p,.split h2+p{margin-top:1.2rem}
.media{overflow:hidden;border-radius:2px;aspect-ratio:4/3;background:var(--g)}
.media img{width:100%;height:100%;object-fit:cover}
.js [data-reveal].media{clip-path:inset(0 100% 0 0);transition:clip-path 1.1s cubic-bezier(.2,.7,.2,1)}
.js [data-reveal].media img{transform:scale(1.15);transition:transform 1.6s cubic-bezier(.2,.7,.2,1)}
.js [data-reveal].media.in{clip-path:inset(0 0 0 0)}
.js [data-reveal].media.in img{transform:none}
/* ecosystem */
.eco{display:grid;gap:3rem;margin-top:3rem}
.eco-row{display:block;text-decoration:none;border-top:1px solid rgba(247,245,239,.25);padding:1.6rem 0;transition:padding .35s}
.eco-row:last-child{border-bottom:1px solid rgba(247,245,239,.25)}
.eco-row h3{font-size:clamp(1.4rem,3vw,2.1rem);transition:color .3s}
.eco-row p{margin-top:.6rem;opacity:.8;max-width:46ch}
.eco-row .go{display:inline-block;margin-top:.9rem;font-size:.95rem;color:var(--cu);font-weight:600}
.eco-row .m{margin-top:1.2rem;aspect-ratio:16/9;overflow:hidden;border-radius:2px}
.eco-row .m img{width:100%;height:100%;object-fit:cover}
.eco-stage{display:none}
@media(min-width:900px){
 .eco{grid-template-columns:1fr 1fr;align-items:start}
 .eco-row .m{display:none}
 .eco-row{opacity:.55}.eco-row.on,.eco-row:hover{opacity:1;padding-left:1rem}
 .eco-row.on h3,.eco-row:hover h3{color:var(--cu)}
 .eco-stage{display:block;position:sticky;top:6rem;aspect-ratio:4/3;overflow:hidden;border-radius:2px}
 .eco-stage img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0;transform:scale(1.06);transition:opacity .6s,transform 1.2s}
 .eco-stage img.on{opacity:1;transform:none}
}
/* chain */
.chain{display:grid;gap:1.6rem;margin-top:3.5rem;position:relative}
.chain li{position:relative;padding-left:2.2rem;font:500 1.35rem var(--serif)}
.chain li::before{content:"";position:absolute;left:0;top:.45em;width:.9rem;height:.9rem;border-radius:50%;background:var(--cu);transform:scale(0);transition:transform .5s calc(var(--i)*.18s)}
.chain::before{content:"";position:absolute;left:.42rem;top:.8rem;bottom:.8rem;width:2px;background:var(--cu);transform:scaleY(0);transform-origin:top;transition:transform 1.4s}
.chain.in::before{transform:none}
.chain.in li::before{transform:none}
.js .chain:not(.in) li{opacity:.3}
.chain li{transition:opacity .6s calc(var(--i)*.18s)}
@media(min-width:900px){
 .chain{grid-template-columns:repeat(7,1fr);gap:.8rem}
 .chain li{padding:2.2rem 0 0;font-size:1.1rem;line-height:1.25}
 .chain li::before{left:0;top:0}
 .chain::before{left:0;right:0;top:.42rem;bottom:auto;width:auto;height:2px;transform:scaleX(0);transform-origin:left}
 .chain.in::before{transform:none}
}
.chain.light li{color:var(--iv)}
/* philosophy */
.big{font-size:clamp(2.2rem,6.2vw,5rem);max-width:16ch}
.phil p{margin-top:1.6rem;font-size:1.15rem}
/* markets list */
.rows li{border-top:1px solid rgba(37,43,40,.25);padding:1.1rem 0;font:500 clamp(1.3rem,3vw,2rem) var(--serif);display:flex;align-items:center;gap:1rem;transition:padding .3s}
.rows li:last-child{border-bottom:1px solid rgba(37,43,40,.25)}
.rows li:hover{padding-left:1rem;color:var(--g)}
.rows li::before{content:"";width:.6rem;height:.6rem;border-radius:50%;background:var(--cu);flex:none}
.cols{display:grid;gap:2.5rem}
@media(min-width:900px){.cols{grid-template-columns:1fr 1.3fr;gap:5rem}.cols.even{grid-template-columns:1fr 1fr}}
.cols h2+p{margin-top:1.2rem}
/* lists */
.pts{display:grid;gap:.2rem;margin-top:1.4rem}
.pts li{padding:.8rem 0;border-bottom:1px solid rgba(37,43,40,.2);font-weight:500}
.tag{display:inline-block;font-size:.8rem;border:1px solid var(--cu);color:var(--cu);border-radius:99px;padding:.1rem .7rem;margin-left:.6rem;font-weight:400;vertical-align:middle}
.green .tag,.dark .tag{color:var(--sg);border-color:var(--sg)}
.note{font-size:.9rem;opacity:.75;margin-top:1.2rem;border-left:3px solid var(--cu);padding-left:.8rem}
.divs{display:flex;flex-wrap:wrap;gap:.6rem 1.4rem;margin-top:1.2rem}
/* news */
.grid3{display:grid;gap:2rem}
@media(min-width:760px){.grid3{grid-template-columns:repeat(3,1fr)}}
.post a{text-decoration:none;display:block}
.post .media{aspect-ratio:3/2}
.post h3{margin-top:1rem}
.post p{margin-top:.5rem;opacity:.85}
.post:hover h3{color:var(--g);text-decoration:underline;text-decoration-color:var(--cu);text-underline-offset:4px}
.prose p{margin-top:1.2rem}
/* cta band */
.cta{text-align:left}
.cta h2{max-width:16ch}
.cta p{margin-top:1.2rem}
/* form */
form{display:grid;gap:1.1rem}
.row2{display:grid;gap:1.1rem}
@media(min-width:640px){.row2{grid-template-columns:1fr 1fr}}
label{display:block;font-weight:600;font-size:.92rem;margin-bottom:.3rem}
input,select,textarea{width:100%;font:inherit;padding:.8rem .9rem;border:1px solid rgba(37,43,40,.4);border-radius:3px;background:#fff;color:var(--ch)}
textarea{min-height:9rem;resize:vertical}
.err{color:#9b2c1f;font-size:.85rem;min-height:1.1em;margin-top:.2rem}
.chk{display:flex;gap:.7rem;align-items:flex-start}
.chk input{width:1.3rem;height:1.3rem;margin-top:.2rem;flex:none}
.chk label{font-weight:400;margin:0}
.hp{position:absolute;left:-9999px}
.status{padding:1rem;border-radius:3px;display:none}
.status.ok{display:block;background:#dfeadd;color:var(--g)}
.status.bad{display:block;background:#f3d9d4;color:#7d2418}
.info dt{font-weight:600;margin-top:1.2rem}
.info dd{opacity:.85}
/* group + roadmap */
.ents{display:grid;gap:2rem;margin-top:2.5rem}
.ents>div{border-top:2px solid var(--cu);padding-top:1.2rem}
.ents h3{margin:.8rem 0 .5rem}
@media(min-width:900px){.ents{grid-template-columns:repeat(3,1fr)}}
.road{margin-top:2.5rem}
.road li{display:grid;gap:.6rem;padding:1.8rem 0;border-top:1px solid rgba(37,43,40,.25)}
.road li:last-child{border-bottom:1px solid rgba(37,43,40,.25)}
.road .when{font:500 1.3rem var(--serif);color:var(--cu)}
.road p{margin-top:.5rem}
@media(min-width:900px){.road li{grid-template-columns:14rem 1fr;gap:3rem}}
/* footer */
.ftr{background:var(--ev);color:var(--iv);padding:4.5rem 0 2rem;font-size:.95rem}
.ftr .g{display:grid;gap:2.2rem}
@media(min-width:900px){.ftr .g{grid-template-columns:1.4fr 1fr 1.3fr 1fr}}
.ftr h4{font:600 1rem var(--sans);margin-bottom:.8rem;color:var(--sg)}
.ftr li{margin:.35rem 0}
.ftr a{text-decoration:none;opacity:.85}.ftr a:hover{opacity:1;color:var(--cu)}
.ftr .logo{margin-bottom:1rem}
.ftr .bar{margin-top:3rem;padding-top:1.5rem;border-top:1px solid rgba(247,245,239,.2);display:flex;flex-wrap:wrap;gap:1rem 2rem;justify-content:space-between;opacity:.8;font-size:.85rem}
.ftr .langs{display:flex;gap:1rem;flex-wrap:wrap}
/* floating cta + modal */
.fab{position:fixed;right:1.1rem;bottom:1.1rem;z-index:40;box-shadow:0 8px 24px rgba(0,0,0,.3);transform:translateY(150%);transition:transform .4s}
.fab.show{transform:none}
dialog{border:0;border-radius:4px;padding:2.2rem;width:min(30rem,calc(100% - 2rem));margin:auto;background:var(--iv);color:var(--ch);box-shadow:0 30px 80px rgba(0,0,0,.4)}
dialog[open]{animation:pop .4s cubic-bezier(.2,.7,.2,1)}
dialog::backdrop{background:rgba(9,44,37,.7);backdrop-filter:blur(3px)}
dialog h2{font-size:1.9rem}
dialog p{margin:.8rem 0 1.4rem}
dialog .x{position:absolute;right:.8rem;top:.6rem;background:none;border:0;font-size:1.8rem;cursor:pointer;line-height:1;color:var(--ch);padding:.3rem .6rem}
@keyframes pop{from{opacity:0;transform:translateY(20px) scale(.97)}}
@media(prefers-reduced-motion:reduce){
 *,*::before,*::after{animation:none!important;transition:none!important;scroll-behavior:auto!important}
 .hero h1 i{transform:none}.hero p,.hero .btns{opacity:1}
 .js [data-reveal].media{clip-path:none}.js [data-reveal].media img{transform:none}
 .chain::before,.chain li::before{transform:none}.js .chain:not(.in) li{opacity:1}
}

section[id]{scroll-margin-top:4.5rem}
'''

# ================= SCRIPT (JS) =================
JS = r'''(function () {
  var d = document, rm = matchMedia("(prefers-reduced-motion: reduce)").matches;
  var $ = function (s, r) { return (r || d).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || d).querySelectorAll(s)); };

  // header: solid background after scrolling, mobile menu
  var hdr = $(".hdr"), btn = $(".menu-btn");
  function onScroll() { hdr.classList.toggle("scrolled", scrollY > 30); }
  onScroll(); addEventListener("scroll", onScroll, { passive: true });
  if (btn) btn.addEventListener("click", function () {
    var o = hdr.classList.toggle("open");
    btn.setAttribute("aria-expanded", o); d.body.classList.toggle("lock", o);
  });
  $$("#nav a").forEach(function (a) { a.addEventListener("click", function () { hdr.classList.remove("open"); d.body.classList.remove("lock"); }); });

  // reveal on scroll (images wipe in, supply chain draws)
  var els = $$("[data-reveal]");
  if ("IntersectionObserver" in window && !rm) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } });
    }, { threshold: 0.25 });
    els.forEach(function (el) { io.observe(el); });
  } else { els.forEach(function (el) { el.classList.add("in"); }); }

  // business ecosystem: swap the stage image on hover / focus
  var rows = $$(".eco-row"), stage = $$(".eco-stage img");
  function pick(i) {
    rows.forEach(function (r, n) { r.classList.toggle("on", n === i); });
    stage.forEach(function (s, n) { s.classList.toggle("on", n === i); });
  }
  rows.forEach(function (r, i) { ["mouseenter", "focus"].forEach(function (ev) { r.addEventListener(ev, function () { pick(i); }); }); });
  if (rows.length) pick(0);

  // gentle hero parallax
  var hb = $(".hero-bg");
  if (hb && !rm) addEventListener("scroll", function () { if (scrollY < innerHeight) hb.style.marginTop = (scrollY * 0.12) + "px"; }, { passive: true });

  // floating contact button
  var fab = $(".fab");
  if (fab) addEventListener("scroll", function () { fab.classList.toggle("show", scrollY > 600); }, { passive: true });

  // partnership pop-up: opens from any [data-modal] button, and once per visit on the homepage after 35s
  var dlg = $("#enquiry");
  if (dlg && dlg.showModal) {
    $$("[data-modal]").forEach(function (b) { b.addEventListener("click", function () { dlg.showModal(); }); });
    $$("[data-close]", dlg).forEach(function (b) { b.addEventListener("click", function () { dlg.close(); }); });
    dlg.addEventListener("click", function (e) { if (e.target === dlg) dlg.close(); });
    if (d.body.dataset.home) {
      var seen = false; try { seen = sessionStorage.getItem("edv_pop"); } catch (e) {}
      if (!seen) setTimeout(function () {
        if (!d.querySelector("dialog[open]")) { dlg.showModal(); try { sessionStorage.setItem("edv_pop", "1"); } catch (e) {} }
      }, 35000);
    }
  }

  // contact form
  var f = $("#contact-form");
  if (f) {
    var cfg = window.EDV || {}, t0 = Date.now();
    var m = location.search.match(/[?&]c=(\d)/); if (m && f.category) f.category.selectedIndex = +m[1];
    var status = $(".status", f);
    function bad(el, msg) { var e = el.closest("div").querySelector(".err"); if (e) e.textContent = msg; el.setAttribute("aria-invalid", msg ? "true" : "false"); return !msg; }
    f.addEventListener("submit", function (ev) {
      ev.preventDefault(); status.className = "status"; status.textContent = "";
      var ok = true;
      ["name", "company", "email", "country", "message"].forEach(function (n) {
        var el = f[n], v = el.value.trim(), msg = "";
        if (!v) msg = f.dataset.req; else if (n === "email" && !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(v)) msg = f.dataset.email;
        if (!bad(el, msg)) ok = false;
      });
      if (!f.consent.checked) { bad(f.consent, f.dataset.req); ok = false; } else bad(f.consent, "");
      if (!ok) return;
      if (f.website.value || Date.now() - t0 < 2500) { status.className = "status ok"; status.textContent = f.dataset.ok; return; } // bots: pretend success
      var data = {}; ["name", "company", "email", "country", "phone", "category", "message"].forEach(function (n) { data[n] = f[n].value; });
      data.language = d.documentElement.lang; data.page = location.href;
      if (!cfg.formEndpoint) { status.className = "status bad"; status.textContent = f.dataset.fail; console.warn("EDVert: set FORM_ENDPOINT in build.py"); return; }
      fetch(cfg.formEndpoint, { method: "POST", headers: { "Content-Type": "application/json", "Accept": "application/json" }, body: JSON.stringify(data) })
        .then(function (r) { if (!r.ok) throw 0; status.className = "status ok"; status.textContent = f.dataset.ok; f.reset(); })
        .catch(function () { status.className = "status bad"; status.textContent = f.dataset.fail; });
    });
  }
})();
'''


if __name__ == "__main__":
    shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT)
    make_images(); make_brand()
    for lang in L: build_lang(lang)
    finish()
    pack(); shutil.rmtree(OUT, ignore_errors=True)
    print("Done. Website written to _worker.js | pages:", len(set(SITEMAP)) * len(L))

