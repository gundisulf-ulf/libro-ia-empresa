"""Recursos verificados (página abierta) el 21-11-2026. (capítulo, tipo, título, autor/editor, año, url)
url=None para libros citados sin enlace."""
R = [
# Cap 1
(1, "Curso", "Elements of AI (versión España)", "Universidad de Helsinki y MinnaLearn", "s. f.", "https://www.elementsofai.com/es/"),
(1, "Curso", "Anthropic Academy: cursos sobre Claude, MCP y fluidez en IA", "Anthropic", "2026", "https://anthropic.skilljar.com/"),
(1, "Documentación", "What is the Model Context Protocol (MCP)?", "Proyecto MCP", "2026", "https://modelcontextprotocol.io/"),
(1, "Libro", "Artificial Intelligence: A Guide for Thinking Humans", "Melanie Mitchell (Farrar, Straus and Giroux)", "2019", None),
(1, "Libro", "Co-Intelligence: Living and Working with AI", "Ethan Mollick (Portfolio)", "2024", None),
# Cap 2
(2, "Informe", "The state of AI in 2026: On the road to ROI", "McKinsey & Company", "2026", "https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai"),
(2, "Informe", "The 2026 AI Index Report", "Stanford HAI", "2026", "https://hai.stanford.edu/ai-index/2026-ai-index-report"),
(2, "Estadística", "Encuesta sobre el uso de TIC y del comercio electrónico en las empresas", "INE", "2026", "https://www.ine.es/dyngs/INEbase/es/operacion.htm?c=estadistica_C&cid=1254736176743&menu=ultiDatos&idp=1254735576799"),
(2, "Norma", "Reglamento (UE) 2024/1689 de Inteligencia Artificial", "Unión Europea (EUR-Lex)", "2024", "https://eur-lex.europa.eu/eli/reg/2024/1689/oj"),
(2, "Informe", "The Future of Jobs Report 2025", "World Economic Forum", "2025", "https://www.weforum.org/publications/the-future-of-jobs-report-2025/"),
(2, "Libro", "Competing in the Age of AI", "Marco Iansiti y Karim R. Lakhani (Harvard Business Review Press)", "2020", None),
# Cap 3
(3, "Libro", "Prediction Machines (edición ampliada) y Power and Prediction", "Ajay Agrawal, Joshua Gans y Avi Goldfarb (Harvard Business Review Press)", "2022", None),
# Cap 9
(4, "Libro", "The AI Advantage", "Thomas H. Davenport (MIT Press)", "2018", None),
# Cap 14
(14, "Marco", "AI Risk Management Framework", "NIST", "2026", "https://www.nist.gov/itl/ai-risk-management-framework"),
# Cap 16
(20, "Norma", "Reglamento (UE) 2026/1744 (Ómnibus digital sobre IA)", "Unión Europea (EUR-Lex)", "2026", "https://eur-lex.europa.eu/eli/reg/2026/1744/oj/eng"),
(20, "Norma", "Reglamento (UE) 2024/1689 de Inteligencia Artificial", "Unión Europea (EUR-Lex)", "2024", "https://eur-lex.europa.eu/eli/reg/2024/1689/oj"),
(20, "Institución", "Agencia Española de Supervisión de la Inteligencia Artificial (AESIA)", "Gobierno de España", "2026", "https://aesia.digital.gob.es/es"),
(20, "Marco", "AI Risk Management Framework", "NIST", "2026", "https://www.nist.gov/itl/ai-risk-management-framework"),
(20, "Documentación", "Linux Foundation anuncia la Agentic AI Foundation", "Linux Foundation", "2025", "https://www.linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation"),
(8, "Norma", "Ley 10/2025, de 26 de diciembre, de servicios de atención a la clientela", "BOE", "2025", "https://www.boe.es/eli/es/l/2025/12/26/10/con"),
(10, "Lista", "Artificial Intelligence-Enabled Medical Devices", "FDA", "2026", "https://www.fda.gov/medical-devices/software-medical-device-samd/artificial-intelligence-enabled-medical-devices"),
(10, "Guía", "Ethics and governance of artificial intelligence for health: guidance on large multi-modal models", "OMS", "2024", "https://www.who.int/publications-detail-redirect/9789240084759"),
(12, "Guía", "OWASP Top 10 for LLM Applications 2025", "OWASP GenAI Security Project", "2024", "https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/"),
(12, "Guía", "OWASP Top 10 for Agentic Applications", "OWASP GenAI Security Project", "2025", "https://genai.owasp.org/2025/12/09/owasp-genai-security-project-releases-top-10-risks-and-mitigations-for-agentic-ai-security/"),
(14, "Norma", "ISO/IEC 42001:2023. Sistemas de gestión de la inteligencia artificial", "ISO", "2023", "https://www.iso.org/standard/42001"),
(15, "Guía", "Guidance for generative AI in education and research", "UNESCO", "2023", None),
(16, "Estudio", "Análisis del modelo de Destinos Turísticos Inteligentes. La perspectiva de los destinos", "SEGITTUR", "2026", "https://www.destinosinteligentes.es/wp-content/uploads/2026/07/Analisis-del-modelo-de-Destinos-Turisticos-Inteligentes.-La-perspectiva-de-los-destinos.pdf"),
(18, "Informe", "Energy and AI", "Agencia Internacional de la Energía", "2025", "https://www.iea.org/reports/energy-and-ai/executive-summary"),
(18, "Información oficial", "Cuaderno digital de explotación agrícola", "Ministerio de Agricultura, Pesca y Alimentación", "2025", "https://www.mapa.gob.es/dam/mapa/contenido/reforma-de-la-pac/postura-espanola/informacion-sobre-cuaderno-digital.pdf"),
(19, "Norma", "Ley Orgánica 1/2025, de 2 de enero, de medidas en materia de eficiencia del Servicio Público de Justicia", "BOE", "2025", None),
(19, "Resolución", "Decision and Order: DoNotPay", "Federal Trade Commission", "2025", "https://ftc.gov/system/files/ftc_gov/pdf/2323042_donotpay_decision_and_order_0.pdf"),
]
PENDIENTES = """oecd.ai, WHO 9789240084759, UNESCO guidance genAI, coursera ai-for-everyone(-es), grow.google/ai-essentials, INE nota ETICCE20251T2026, y todos los enlaces 2024 (lista B)"""
