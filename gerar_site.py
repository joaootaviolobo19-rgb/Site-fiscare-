# -*- coding: utf-8 -*-
"""Gera o site estático da Fiscare a partir do conteúdo da landing publicada."""
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent

PHONE_DISPLAY = "(51) 98616-5920"
PHONE_WA = "5551986165920"
WA_TEXT = "Olá! Vim pelo site da Fiscare e quero conversar sobre a minha empresa."
WA = f"https://wa.me/{PHONE_WA}?text={quote(WA_TEXT)}"
CNPJ = "69.194.376/0001-80"
GOOGLE = "https://www.google.com/maps?cid=12620472802316981306"
SOCIALS = [
    ("Facebook", "https://www.facebook.com/people/Fiscare-Assessoria-Empresarial/61578118387165/", "Fb"),
    ("LinkedIn", "https://www.linkedin.com/company/fiscare_assessoria_tributaria/", "In"),
    ("Instagram", "https://www.instagram.com/fiscare.assessoria/", "Ig"),
]

SERVICES = [
    {
        "slug": "bpo-financeiro.html",
        "num": "01",
        "title": "BPO Financeiro (Assessoria Financeira)",
        "short": "Saiba para onde vai o seu dinheiro.",
        "points": [
            ("Saiba para onde vai o seu dinheiro", "O fluxo de caixa vira um mapa claro de entradas, saídas e do que fica disponível."),
            ("Organize contas a pagar e receber", "A rotina de vencimentos e recebimentos deixa de depender da memória."),
            ("Planeje suas retiradas com segurança", "O pró-labore — o seu salário como dono — passa a caber no caixa de verdade."),
        ],
        "lead": "A Fiscare assume com você a rotina do caixa: contas a pagar e a receber, conciliação bancária, fluxo de caixa e apoio nas retiradas.",
        "body": "O BPO Financeiro organiza o dia a dia do dinheiro. A empresa não precisa montar um financeiro interno para saber o que entra, o que sai e o que pode ser retirado. A definição do escopo acontece no diagnóstico, de acordo com o volume de movimento.",
        "note": "Fluxo de caixa, em bom português: o mapa de quando o dinheiro entra e sai.",
    },
    {
        "slug": "contabilidade.html",
        "num": "02",
        "title": "Contabilidade e Gestão Tributária",
        "short": "Pague os impostos certos, sem surpresas.",
        "points": [
            ("Pague os impostos certos, sem surpresas", "A apuração acompanha o que a empresa realmente faturou."),
            ("Encontre o melhor regime tributário", "O regime é o jeito como a empresa paga imposto. A escolha é feita no diagnóstico, com base nos números."),
            ("Mantenha suas obrigações em dia", "Guias, declarações e prazos deixam de ser uma surpresa no fim do mês."),
        ],
        "lead": "Acompanhamos a apuração dos impostos, mantemos as obrigações em dia e avaliamos com você se o regime tributário atual ainda faz sentido.",
        "body": "A definição do regime acontece no diagnóstico. Para quem é MEI, a Fiscare ajuda a cumprir as obrigações e a entender o que muda quando o negócio cresce — inclusive o desenquadramento, quando o MEI vira microempresa.",
        "note": "DAS do Simples Nacional, em bom português: a guia única do imposto do mês.",
    },
    {
        "slug": "departamento-pessoal.html",
        "num": "03",
        "title": "Departamento Pessoal",
        "short": "Contratar com segurança na parte trabalhista.",
        "points": [
            ("Admissões, férias e rescisões", "Cada movimento de gente na empresa segue um caminho combinado."),
            ("Folha de pagamento e eSocial", "O eSocial é o sistema do governo que recebe as informações dos funcionários."),
            ("Segurança nas relações de trabalho", "Menos improviso na hora de admitir, pagar ou desligar."),
        ],
        "lead": "O Departamento Pessoal apoia folha de pagamento, admissões, férias, rescisões e obrigações do eSocial.",
        "body": "Quem quer contratar e tem medo da parte trabalhista encontra aqui a rotina que tira essa decisão do escuro: o que informar, quando informar e como a folha se encaixa no caixa.",
        "note": "eSocial, em bom português: o sistema que recebe as informações dos seus funcionários.",
    },
    {
        "slug": "recursos-humanos.html",
        "num": "04",
        "title": "RH (Recursos Humanos)",
        "short": "Gente, desenvolvimento e clima no mesmo cuidado.",
        "points": [
            ("Recrutamento e seleção", "A vaga certa começa pelo que a empresa precisa de fato."),
            ("Treinamento e desenvolvimento", "Quem já está no time também precisa de caminho para evoluir."),
            ("Clima e cultura organizacional", "O jeito de trabalhar no dia a dia entra na conversa, não fica só no discurso."),
        ],
        "lead": "O RH da Fiscare olha para quem entra, para quem fica e para o clima em que o trabalho acontece.",
        "body": "É uma frente que pode ser contratada sozinha ou junto com o Departamento Pessoal. O escopo — vagas, desenvolvimento ou cultura — é definido no diagnóstico, conforme o momento da empresa.",
        "note": "Você não precisa contratar todas as áreas. Dá para começar pelo que a empresa precisa hoje.",
    },
    {
        "slug": "marketing-digital.html",
        "num": "05",
        "title": "Marketing Digital",
        "short": "Presença digital que faz sentido para o seu cliente.",
        "points": [
            ("Presença digital que faz sentido", "O que a empresa mostra precisa combinar com o que ela vende."),
            ("Anúncios para alcançar seus clientes", "Tráfego pago é anúncio mostrado para quem tem interesse no que você vende."),
            ("Estratégia para fortalecer sua marca", "Canal, mensagem e oferta caminham juntos, sem campanha solta."),
        ],
        "lead": "Para a empresa que é boa, mas pouca gente conhece. A Fiscare cuida da presença digital, dos anúncios e da estratégia da marca.",
        "body": "Marketing aqui não substitui o financeiro nem a contabilidade: ele entra como mais uma frente da mesma equipe. Assim a promessa feita no anúncio cabe no que a empresa consegue entregar.",
        "note": "Tráfego pago, em bom português: anúncios na internet para colocar a empresa na frente de quem pode comprar.",
    },
    {
        "slug": "abertura-e-legalizacao.html",
        "num": "06",
        "title": "Abertura e Legalização",
        "short": "Tire a ideia do papel com um caminho combinado.",
        "points": [
            ("Tire sua ideia do papel", "Quem ainda não abriu a empresa também pode começar por aqui."),
            ("Abra ou regularize sua empresa", "Da abertura do CNPJ à organização de pendências e documentos."),
            ("Conte com apoio em cada etapa", "O passo a passo é combinado antes de começar."),
        ],
        "lead": "Apoiamos desde o planejamento e a abertura do CNPJ até a regularização de pendências e a organização dos documentos.",
        "body": "O CNPJ é opcional no diagnóstico: quem ainda não abriu a empresa informa essa condição e segue a conversa. O primeiro passo continua sendo gratuito e sem compromisso de contratação.",
        "note": "O conteúdo do site é informativo. A abertura e a regularização dependem da análise do seu caso.",
    },
    {
        "slug": "consultoria.html",
        "num": "07",
        "title": "Consultoria e Planejamento",
        "short": "Decisões apoiadas em números, com um plano que cabe no negócio.",
        "points": [
            ("Decisões apoiadas em números", "Faturamento é tudo que você vende. Lucro é o que sobra depois dos custos."),
            ("Metas e planejamento para crescer", "O próximo passo fica escrito, com o que a empresa aguenta fazer agora."),
            ("Visão completa do seu negócio", "Financeiro, impostos, gente e marketing entram na mesma leitura."),
        ],
        "lead": "A consultoria junta as frentes da empresa numa conversa só: onde está o dinheiro, o que o imposto consome e qual meta faz sentido.",
        "body": "Ela pode acompanhar quem já tem contador e quer apoio no financeiro, no marketing ou no planejamento. O que muda de um cliente para outro é o escopo, definido no diagnóstico.",
        "note": "Não há garantia de resultado financeiro nesta página. O plano nasce da análise do seu negócio.",
    },
]

MINI = [
    ("Pró-labore", "O seu salário como dono."),
    ("DAS do Simples Nacional", "A guia única do imposto do mês."),
    ("Desenquadramento do MEI", "Quando o MEI cresce e vira microempresa."),
    ("Fluxo de caixa", "O mapa de quando o dinheiro entra e sai."),
    ("Regime tributário", "O jeito como sua empresa paga imposto."),
    ("eSocial", "O sistema que recebe as informações dos seus funcionários."),
    ("Tráfego pago", "Anúncios mostrados para quem tem interesse no que você vende."),
]

GLOSSARY = [
    ("DAS", "A guia única que reúne os impostos que a sua empresa precisa pagar."),
    ("Regime tributário", "A forma como a sua empresa calcula e paga impostos. Escolher a certa pode significar economia todo mês."),
    ("Fluxo de caixa", "O mapa do dinheiro que entra, sai e fica disponível. É como a saúde financeira do seu negócio."),
    ("eSocial", "O sistema do governo que recebe as informações dos seus funcionários, como admissões, férias e folha."),
    ("Tráfego pago", "Anúncios na internet para colocar sua empresa na frente de quem pode comprar de você."),
    ("Faturamento x lucro", "Faturamento é tudo que você vende. Lucro é o que sobra depois de pagar todos os custos."),
]

PAINS = [
    "Fatura bem, mas o dinheiro some antes do fim do mês.",
    "Será que estou pagando imposto demais?",
    "Meu MEI está crescendo. E agora, o que muda?",
    "Não sei quanto posso tirar da empresa para mim.",
    "Quero contratar, mas tenho medo da parte trabalhista.",
    "Minha empresa é boa, mas pouca gente conhece.",
]

FAQS = [
    ("Sobre a Fiscare", [
        ("A Fiscare atende MEI?", "Sim. Ajudamos o MEI a se organizar, cumprir suas obrigações e entender os próximos passos quando o negócio cresce."),
        ("A Fiscare atende empresas de qualquer porte?", "Sim. Atendemos desde quem está abrindo o primeiro CNPJ até empresas com funcionários e várias frentes para organizar. O que muda é o escopo do trabalho, definido no diagnóstico."),
        ("Ainda não abri minha empresa. Podem me ajudar?", "Sim. Podemos orientar o planejamento, a abertura do CNPJ e os primeiros passos para começar de forma organizada."),
        ("Já tenho contador. Posso contratar a Fiscare?", "Sim. Podemos apoiar o financeiro, o marketing e o planejamento, complementando o trabalho que você já tem."),
    ]),
    ("Serviços", [
        ("Preciso contratar todas as áreas?", "Não. Você pode contar com a Fiscare apenas nas áreas de que precisa hoje e ampliar o apoio conforme sua empresa cresce."),
        ("Como funciona o BPO Financeiro?", "O BPO Financeiro organiza o dia a dia do caixa: contas a pagar e a receber, conciliação bancária, acompanhamento do fluxo de caixa e apoio nas retiradas. A Fiscare assume essa rotina com você, sem que a empresa precise montar um financeiro interno."),
        ("Vocês cuidam da folha dos meus funcionários?", "Sim. O Departamento Pessoal apoia folha de pagamento, admissões, férias, rescisões e obrigações do eSocial."),
        ("Como funciona a gestão tributária?", "Acompanhamos a apuração dos impostos, mantemos as obrigações em dia e avaliamos com você se o regime tributário atual ainda faz sentido para o momento da empresa. A definição do regime acontece no diagnóstico, com base nos seus números."),
        ("Vocês ajudam na abertura e regularização da empresa?", "Sim. Apoiamos desde o planejamento e a abertura do CNPJ até a regularização de pendências e a organização dos documentos. O passo a passo é combinado com você antes de começar."),
    ]),
    ("Contratação", [
        ("Como funciona o diagnóstico gratuito?", "É uma conversa em três etapas: você conta sobre a empresa, aponta as áreas em que precisa de ajuda e a gente analisa o momento do negócio. O diagnóstico é gratuito e sem compromisso — qualquer serviço depois é combinado antes."),
        ("Como funciona a contratação?", "Depois do diagnóstico, apresentamos uma proposta com o escopo das áreas escolhidas. Você aprova, a gente define o início do trabalho e passa a acompanhar sua empresa pelas frentes contratadas."),
        ("Quanto custa a assessoria?", "Depende do escopo: quais áreas você precisa, o volume de trabalho e o momento da empresa. O diagnóstico gratuito existe para entender isso e apresentar uma proposta clara antes de qualquer contratação — sem compromisso."),
        ("Como vocês vão entrar em contato?", "Após receber seu cadastro, nossa equipe entra em contato pelo WhatsApp ou pelo e-mail informado para conversar sobre seu negócio."),
    ]),
]

REVIEWS = [
    ("André Valvassori", "AV", "Atendimento excelente! A equipe da Fiscare foi super atenciosa, tirou todas as minhas dúvidas e me ajudou a organizar a parte fiscal da minha empresa com muita clareza e profissionalismo. Me senti seguro do início ao fim! Recomendo demais para quem busca seriedade e resultado!"),
    ("Caleandra Martins Velho", "CV", "Excelente empresa de contabilidade, com atendimento ágil, transparente e extremamente profissional. Demonstram domínio técnico, comprometimento com prazos e total clareza nas orientações. Recomendo com confiança!"),
    ("Thamyres Pereira", "TP", "Recomendo. Atendimento excelente, com ótimos profissionais à disposição."),
    ("Pedro", "P", "Incrível, atendimento excelente e o profissionalismo é impecável, valores dentro do possível."),
]

NAV = [
    ("solucoes.html", "Soluções", "solucoes"),
    ("como-funciona.html", "Como funciona", "como"),
    ("sobre.html", "Sobre", "sobre"),
    ("duvidas.html", "Dúvidas", "duvidas"),
]


def esc(text):
    return (text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;"))


def wa_icon():
    return """<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20.5 3.5A11 11 0 0 0 2.1 16.8L1 23l6.4-1.1A11 11 0 0 0 20.5 3.5zM12 20.2a8.2 8.2 0 0 1-4.2-1.1l-.3-.2-3.8.6.6-3.7-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.4-.7-1.6-.8s-.4-.1-.5.1-.6.8-.7.9-.3.2-.5.1a6.7 6.7 0 0 1-2-1.2 7.4 7.4 0 0 1-1.4-1.7c-.1-.2 0-.4.1-.5l.4-.4.2-.3a.5.5 0 0 0 0-.5c0-.1-.5-1.2-.7-1.6s-.4-.4-.5-.4h-.4a.8.8 0 0 0-.6.3 2.4 2.4 0 0 0-.8 1.8 4.2 4.2 0 0 0 .9 2.2 9.6 9.6 0 0 0 3.7 3.3 4.2 4.2 0 0 0 2.5.7 2.1 2.1 0 0 0 1.4-.7 1.7 1.7 0 0 0 .4-1.2c0-.1 0-.3-.2-.4z"/></svg>"""


def header(active):
    links = []
    for href, label, key in NAV:
        current = ' aria-current="page"' if key == active else ""
        links.append(f'<a href="{href}"{current}>{label}</a>')
    return f"""
<header class="site-header">
  <div class="container header-inner">
    <a class="logo" href="index.html" aria-label="Fiscare, início"><img src="assets/logo-fiscare.png" alt="Fiscare Assessoria Empresarial"></a>
    <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="nav" aria-label="Abrir menu"><span></span><span></span><span></span></button>
    <nav class="nav" id="nav" aria-label="Navegação principal">
      {''.join(links)}
      <a class="btn btn-cta header-cta" href="contato.html">Quero meu diagnóstico</a>
    </nav>
  </div>
</header>"""


def footer():
    services = "\n".join(f'<li><a href="{s["slug"]}">{esc(s["title"].split("(")[0].strip())}</a></li>' for s in SERVICES)
    social = "\n".join(f'<a href="{url}" aria-label="{name} da Fiscare">{mark}</a>' for name, url, mark in SOCIALS)
    return f"""
<footer class="site-footer">
  <div class="container footer-grid">
    <div>
      <img class="footer-logo" src="assets/logo-fiscare.png" alt="">
      <p class="tagline">Cuidar da sua empresa. Simplificar o seu dia.</p>
      <p><a href="{WA}">Falar no WhatsApp {PHONE_DISPLAY}</a></p>
      <div class="socials">{social}</div>
    </div>
    <div>
      <h2>Soluções</h2>
      <ul>{services}</ul>
    </div>
    <div>
      <h2>A Fiscare</h2>
      <ul>
        <li><a href="sobre.html">Sobre</a></li>
        <li><a href="como-funciona.html">Como funciona</a></li>
        <li><a href="glossario.html">Sem juridiquês</a></li>
        <li><a href="duvidas.html">Dúvidas</a></li>
        <li><a href="contato.html">Diagnóstico gratuito</a></li>
      </ul>
    </div>
    <div>
      <h2>Contato</h2>
      <ul>
        <li><a href="{WA}">{PHONE_DISPLAY}</a></li>
        <li><a href="{GOOGLE}">Avaliações no Google</a></li>
        <li><a href="privacidade.html">Política de Privacidade</a></li>
        <li><a href="termos.html">Termos de Uso</a></li>
      </ul>
    </div>
  </div>
  <div class="container legal">
    <span>© 2026 Fiscare Assessoria Empresarial. Todos os direitos reservados.</span>
    <span>CNPJ {CNPJ}</span>
  </div>
</footer>
<a class="wa-float" href="{WA}" aria-label="Falar com a Fiscare no WhatsApp">{wa_icon()}</a>
"""


def layout(filename, title, description, active, body):
    html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(description)}">
  <link rel="icon" href="assets/favicon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@500;600;700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="assets/css/site.css">
</head>
<body>
  <a class="skip" href="#conteudo">Ir para o conteúdo</a>
  {header(active)}
  <main id="conteudo">
    {body}
  </main>
  {footer()}
  <script src="assets/js/site.js"></script>
</body>
</html>
"""
    (ROOT / filename).write_text(html, encoding="utf-8")


def service_cards(extra_class=""):
    cards = []
    for service in SERVICES:
        items = "".join(f"<li>{esc(point[0])}</li>" for point in service["points"])
        cards.append(f"""
<a class="service-card" href="{service["slug"]}">
  <span class="num">{service["num"]}</span>
  <h3>{esc(service["title"])}</h3>
  <ul>{items}</ul>
  <span class="more">Ver esta solução</span>
</a>""")
    return f'<div class="cards seven {extra_class}">{"".join(cards)}</div>'


def faq_html(groups, open_first=False):
    parts = []
    first = open_first
    for title, items in groups:
        blocks = []
        for question, answer in items:
            opened = " open" if first else ""
            first = False
            blocks.append(f'<details class="faq"{opened}><summary>{esc(question)}</summary><p>{esc(answer)}</p></details>')
        parts.append(f'<section class="faq-group"><h3>{esc(title)}</h3>{"".join(blocks)}</section>')
    return "".join(parts)


def page_hero(crumb, title, lead):
    return f"""
<section class="page-hero">
  <div class="container">
    <p class="crumbs"><a href="index.html">Início</a> · {crumb}</p>
    <h1>{title}</h1>
    <p class="lead">{lead}</p>
  </div>
</section>"""


def cta_band():
    return f"""
<div class="container" style="padding-bottom:88px">
  <div class="cta-band">
    <div>
      <h2>Descubra o que a sua empresa precisa para crescer organizada.</h2>
      <p>Leva menos de dois minutos. Gratuito e sem compromisso.</p>
    </div>
    <a class="btn btn-cta" href="contato.html">Quero meu diagnóstico</a>
  </div>
</div>"""


def build_home():
    pains = "".join(f'<article class="pain"><q>{esc(p)}</q></article>' for p in PAINS)
    reviews = "".join(
        f'''<article class="review"><p>{esc(text)}</p><div class="who"><span class="avatar">{initials}</span><div><strong>{esc(name)}</strong><span>Avaliação no Google</span></div></div></article>'''
        for name, initials, text in REVIEWS
    )
    tabs = []
    for index, (term, plain) in enumerate(GLOSSARY, start=1):
        selected = "true" if index == 1 else "false"
        tabs.append(
            f'<button type="button" data-tab data-term="{esc(term)}" data-plain="{esc(plain)}" data-index="0{index}" aria-selected="{selected}">{esc(term)}</button>'
        )
    mini = ",".join(
        '{"tecnico":"%s","traducao":"%s"}' % (t.replace('"', '\\"'), p.replace('"', '\\"')) for t, p in MINI
    )
    body = f"""
<section class="hero">
  <div class="container hero-inner">
    <div>
      <p class="eyebrow"><span class="eyebrow-line"></span> CUIDADO COMPLETO. CONVERSA SIMPLES.</p>
      <h1>Sua empresa inteira cuidada por uma só equipe, explicada do jeito que <em>você entende.</em></h1>
      <p class="hero-lead">Assessoria financeira, contábil, empresarial e marketing digital para empresas que querem crescer com organização, controle e planejamento.</p>
      <div class="dictionary-mini" data-rotator='[{mini}]'>
        <div class="meta"><span>DO COMPLICADO AO SIMPLES</span><span data-count>01 / 07</span></div>
        <div class="term-tech" data-tech>{esc(MINI[0][0])}</div>
        <p class="term-plain">Em bom português: <strong data-plain>{esc(MINI[0][1])}</strong></p>
      </div>
      <div class="hero-checks"><span>Todas as áreas, uma equipe</span><span>Sem complicação</span></div>
    </div>
    <div class="form-card" id="diagnostico">
      <p class="kicker"><i></i> UM PRIMEIRO PASSO, SEM COMPROMISSO</p>
      <h2>Peça seu diagnóstico gratuito.</h2>
      <p class="caption">Vamos entender seu negócio e encontrar o melhor caminho para você. São três etapas rápidas.</p>
      <form id="hero-lead" style="margin-top:18px">
        <div class="field"><label for="nome">Seu nome</label><input id="nome" name="nome" required placeholder="Nome e sobrenome" autocomplete="name"></div>
        <div class="field"><label for="whatsapp">WhatsApp</label><input id="whatsapp" name="whatsapp" required placeholder="(00) 00000-0000" autocomplete="tel"></div>
        <div class="field"><label for="email">E-mail</label><input id="email" name="email" type="email" required placeholder="voce@suaempresa.com.br" autocomplete="email"></div>
        <button class="btn btn-primary btn-block" type="submit">Próximo</button>
        <p class="fine">Seus dados protegidos. Sem compromisso.</p>
      </form>
    </div>
  </div>
</section>
<section class="section">
  <div class="container">
    <div class="center">
      <p class="section-label">A GENTE ENTENDE VOCÊ</p>
      <h2 class="section-title">Algum desses pensamentos já passou pela sua cabeça?</h2>
    </div>
    <div class="pains">{pains}</div>
    <p class="help-line">Se você se identificou com pelo menos um, <span>a gente pode ajudar.</span></p>
    <div class="actions"><a class="btn btn-cta" href="contato.html">Quero meu diagnóstico</a></div>
  </div>
</section>
<section class="section alt">
  <div class="container split" data-tabs>
    <div>
      <p class="section-label">CONVERSA DE GENTE PARA GENTE</p>
      <h2 class="section-title">Sem juridiquês.<br>A gente traduz.</h2>
      <p class="section-copy">Você não precisa decorar termos difíceis para entender sua empresa. Precisa de alguém que explique e resolva.</p>
      <div class="tabs" role="tablist">{''.join(tabs)}</div>
      <p style="margin-top:18px"><a href="glossario.html">Ver o glossário completo</a></p>
    </div>
    <div class="dict-card" data-panel>
      <div class="dict-index" data-index>01</div>
      <h3>{esc(GLOSSARY[0][0])}</h3>
      <p>{esc(GLOSSARY[0][1])}</p>
    </div>
  </div>
</section>
<section class="section">
  <div class="container">
    <div class="reviews-head">
      <div>
        <p class="section-label">QUEM JÁ CONFIA</p>
        <h2 class="section-title">Quem já confia na Fiscare.</h2>
      </div>
      <div class="score"><span class="stars" aria-hidden="true">★★★★★</span> 5,0 · 12 avaliações <a href="{GOOGLE}">Ver todas no Google</a></div>
    </div>
    <div class="reviews">{reviews}</div>
  </div>
</section>
<section class="section alt" id="solucoes">
  <div class="container">
    <p class="section-label">UM NEGÓCIO. TODAS AS FRENTES.</p>
    <h2 class="section-title">Uma assessoria para todas as frentes da sua empresa.</h2>
    <p class="section-copy">Do dia a dia ao próximo grande passo, você tem com quem contar.</p>
    {service_cards()}
  </div>
</section>
<section class="section navy">
  <div class="container">
    <p class="section-label">SIMPLES, DO COMEÇO AO FIM</p>
    <h2 class="section-title">Como funciona o diagnóstico gratuito.</h2>
    <p class="section-copy" style="color:var(--on-dark-muted)">Três passos, nenhuma burocracia. O primeiro é só contar o que você precisa.</p>
    <div class="steps">
      <article class="step"><div class="num">PASSO UM</div><h3>Você se cadastra.</h3><p>Preencha o formulário e conte um pouco sobre sua empresa. É rápido, simples e sem compromisso.</p></article>
      <article class="step"><div class="num">PASSO DOIS</div><h3>A gente analisa.</h3><p>Nossa equipe olha para o seu momento e identifica onde podemos ajudar de verdade.</p></article>
      <article class="step"><div class="num">PASSO TRÊS</div><h3>Você recebe um plano.</h3><p>Conversamos com você sobre os próximos passos, de um jeito claro e que faça sentido para o seu negócio.</p></article>
    </div>
    <div class="actions" style="justify-content:flex-start"><a class="btn btn-cta" href="como-funciona.html">Entender o caminho</a></div>
  </div>
</section>
<section class="section">
  <div class="container" style="max-width:860px">
    <p class="section-label">PODE PERGUNTAR</p>
    <h2 class="section-title">Dúvidas comuns.</h2>
    <p class="section-copy">Uma boa parceria começa com clareza. Se a sua pergunta não estiver aqui, o botão verde do WhatsApp acompanha você pela página.</p>
    {faq_html([(FAQS[0][0], FAQS[0][1][:2]), (FAQS[2][0], FAQS[2][1][:2])], open_first=True)}
    <div class="actions" style="justify-content:flex-start"><a class="btn btn-primary" href="duvidas.html">Ver todas as dúvidas</a></div>
  </div>
</section>
{cta_band()}
"""
    layout(
        "index.html",
        "Fiscare | Sua empresa inteira cuidada por uma só equipe",
        "Assessoria financeira, contábil, empresarial e marketing digital para empresas que querem crescer com organização, controle e planejamento.",
        "home",
        body,
    )


def build_services_index():
    body = page_hero(
        "Soluções",
        "Uma assessoria para todas as frentes da sua empresa.",
        "Do dia a dia ao próximo grande passo, você escolhe as áreas de que precisa hoje. Dá para ampliar depois.",
    ) + f'<section class="section"><div class="container">{service_cards()}</div></section>' + cta_band()
    layout("solucoes.html", "Soluções | Fiscare Assessoria Empresarial", "BPO financeiro, contabilidade, departamento pessoal, RH, marketing, abertura e consultoria numa só equipe.", "solucoes", body)


def build_service_pages():
    for service in SERVICES:
        points = "".join(f"<li>{esc(title)}<span>{esc(text)}</span></li>" for title, text in service["points"])
        others = "".join(
            f'<a class="service-card" href="{item["slug"]}"><span class="num">{item["num"]}</span><h3>{esc(item["title"])}</h3><span class="more">Ver esta solução</span></a>'
            for item in SERVICES if item["slug"] != service["slug"]
        )
        body = page_hero("Soluções", esc(service["title"]), esc(service["lead"])) + f"""
<section class="section">
  <div class="container grid-2">
    <div class="prose">
      <p>{esc(service["body"])}</p>
      <ul class="feature-list">{points}</ul>
      <p class="note">{esc(service["note"])}</p>
    </div>
    <aside class="side-card">
      <h2>Quer esta frente no diagnóstico?</h2>
      <p class="caption">Você pode contratar só esta área ou combiná-la com outras. O escopo e o valor saem da proposta, depois da conversa.</p>
      <div class="actions" style="justify-content:flex-start"><a class="btn btn-cta" href="contato.html">Quero meu diagnóstico</a></div>
      <p class="fine">Sem compromisso. A equipe responde pelo WhatsApp {PHONE_DISPLAY} ou pelo e-mail informado.</p>
    </aside>
  </div>
</section>
<section class="section alt">
  <div class="container">
    <p class="section-label">OUTRAS FRENTES</p>
    <h2 class="section-title">A mesma equipe, nas outras áreas.</h2>
    <div class="cards">{others}</div>
  </div>
</section>
"""
        layout(service["slug"], f"{service['title']} | Fiscare", service["lead"], "solucoes", body)


def build_how():
    body = page_hero(
        "Como funciona",
        "Três passos, nenhuma burocracia.",
        "O diagnóstico é gratuito e sem compromisso de contratação. Os serviços, o escopo e os valores dependem de uma proposta específica.",
    ) + f"""
<section class="section navy">
  <div class="container">
    <div class="steps">
      <article class="step"><div class="num">01 · PASSO UM</div><h3>Você se cadastra.</h3><p>Preencha o formulário e conte um pouco sobre sua empresa. É rápido, simples e sem compromisso.</p></article>
      <article class="step"><div class="num">02 · PASSO DOIS</div><h3>A gente analisa.</h3><p>Nossa equipe olha para o seu momento e identifica onde podemos ajudar de verdade.</p></article>
      <article class="step"><div class="num">03 · PASSO TRÊS</div><h3>Você recebe um plano.</h3><p>Conversamos sobre os próximos passos, de um jeito claro e que faça sentido para o seu negócio.</p></article>
    </div>
  </div>
</section>
<section class="section">
  <div class="container prose">
    <h2>O que acontece depois</h2>
    <p>Depois do diagnóstico, apresentamos uma proposta com o escopo das áreas escolhidas. Você aprova, a gente define o início do trabalho e passa a acompanhar sua empresa pelas frentes contratadas.</p>
    <p>O valor depende das áreas, do volume de trabalho e do momento da empresa. A proposta vem antes de qualquer contratação.</p>
    <p>Após o cadastro, a equipe entra em contato pelo WhatsApp ou pelo e-mail informado.</p>
    <div class="actions" style="justify-content:flex-start"><a class="btn btn-cta" href="contato.html">Começar o diagnóstico</a></div>
  </div>
</section>
"""
    layout("como-funciona.html", "Como funciona | Fiscare Assessoria Empresarial", "O diagnóstico gratuito da Fiscare tem três etapas: cadastro, análise e um plano claro para a empresa.", "como", body)


def build_about():
    body = page_hero(
        "Sobre",
        "Cuidar da sua empresa. Simplificar o seu dia.",
        "Assessoria financeira, contábil, empresarial e marketing digital, explicada do jeito que você entende.",
    ) + f"""
<section class="section">
  <div class="container grid-2">
    <div class="prose">
      <p>A Fiscare cuida da empresa inteira com uma só equipe: financeiro, contabilidade, departamento pessoal, RH, marketing, abertura e planejamento.</p>
      <p>A conversa fica em bom português. Termo técnico entra quando precisa, e sai traduzido. O trabalho pode começar por uma área só e crescer junto com o negócio.</p>
      <p>Atendemos desde quem está abrindo o primeiro CNPJ até empresas com funcionários e várias frentes para organizar. Quem já tem contador pode contratar o financeiro, o marketing e o planejamento para complementar o que já existe.</p>
      <p>O conteúdo deste site é informativo e não substitui uma análise individual do negócio.</p>
    </div>
    <aside class="side-card">
      <h2>Dados da Fiscare</h2>
      <ul class="meta-list">
        <li><strong>CNPJ</strong><br>{CNPJ}</li>
        <li><strong>WhatsApp</strong><br><a href="{WA}">{PHONE_DISPLAY}</a></li>
        <li><strong>Google</strong><br>5,0 · 12 avaliações · <a href="{GOOGLE}">ver no Google</a></li>
      </ul>
    </aside>
  </div>
</section>
<section class="section alt">
  <div class="container">
    <p class="section-label">PARA QUEM</p>
    <h2 class="section-title">O porte muda o escopo, não a clareza.</h2>
    <div class="pains">
      <article class="pain"><q>MEI que precisa se organizar e entender o próximo passo.</q></article>
      <article class="pain"><q>Quem ainda não abriu a empresa e quer começar com caminho.</q></article>
      <article class="pain"><q>Empresa com funcionários e várias frentes ao mesmo tempo.</q></article>
    </div>
  </div>
</section>
{cta_band()}
"""
    layout("sobre.html", "Sobre a Fiscare | Assessoria Empresarial", "A Fiscare é uma assessoria empresarial que reúne financeiro, contabilidade, gente, marketing e abertura numa só equipe.", "sobre", body)


def build_glossary():
    articles = "".join(
        f"<article><h2>{esc(term)}</h2><p>{esc(plain)}</p></article>" for term, plain in list(MINI) + [GLOSSARY[-1]]
    )
    # Avoid duplicating terms that appear in both lists with different wording.
    # MINI has the hero translations. GLOSSARY has the longer dictionary.
    # Show both groups with headings instead of mixing the last item only.
    hero_bits = "".join(f"<article><h2>{esc(term)}</h2><p>Em bom português: {esc(plain)}</p></article>" for term, plain in MINI)
    long_bits = "".join(f"<article><h2>{esc(term)}</h2><p>{esc(plain)}</p></article>" for term, plain in GLOSSARY)
    body = page_hero(
        "Sem juridiquês",
        "A gente traduz.",
        "Você não precisa decorar termos difíceis para entender sua empresa. Precisa de alguém que explique e resolva.",
    ) + f"""
<section class="section">
  <div class="container">
    <p class="section-label">DO COMPLICADO AO SIMPLES</p>
    <h2 class="section-title">O termo técnico, em bom português.</h2>
    <div class="glossary" style="margin-top:24px">{hero_bits}</div>
    <h2 class="section-title" style="margin-top:48px">Um pouco mais de contexto.</h2>
    <div class="glossary" style="margin-top:24px">{long_bits}</div>
  </div>
</section>
{cta_band()}
"""
    layout("glossario.html", "Glossário | Fiscare Assessoria Empresarial", "Pró-labore, DAS, fluxo de caixa, eSocial e outros termos traduzidos do jeito que a Fiscare explica.", "sobre", body)
    del articles


def build_faq():
    body = page_hero(
        "Dúvidas",
        "Pode perguntar.",
        "Uma boa parceria começa com clareza. Se a sua pergunta não estiver aqui, fale com a equipe no WhatsApp.",
    ) + f'<section class="section"><div class="container" style="max-width:860px">{faq_html(FAQS, open_first=True)}</div></section>' + cta_band()
    layout("duvidas.html", "Dúvidas | Fiscare Assessoria Empresarial", "Respostas sobre MEI, porte, BPO financeiro, folha, gestão tributária, abertura e contratação da Fiscare.", "duvidas", body)


def build_contact():
    areas = "".join(
        f'<label class="check"><input type="checkbox" name="area" value="{esc(service["title"])}"> {esc(service["title"])}</label>'
        for service in SERVICES
    )
    body = page_hero(
        "Diagnóstico",
        "Peça seu diagnóstico gratuito.",
        "Vamos entender seu negócio e encontrar o melhor caminho para você. São três etapas rápidas.",
    ) + f"""
<section class="section">
  <div class="container" style="max-width:720px">
    <form class="panel" id="diagnostico">
      <p class="kicker"><i></i> SEM COMPROMISSO</p>
      <div class="wizard-steps" aria-hidden="true"><span class="on"></span><span></span><span></span></div>
      <p class="caption"><strong data-step-label>01 / 03</strong> · seus dados ficam com a equipe da Fiscare</p>
      <p class="error" role="alert"></p>
      <div class="hp" aria-hidden="true"><label>Não preencha<input name="empresa_extra" tabindex="-1" autocomplete="off"></label></div>
      <div data-step>
        <div class="field"><label for="nome">Seu nome</label><input id="nome" name="nome" required placeholder="Nome e sobrenome" autocomplete="name"></div>
        <div class="field"><label for="whatsapp">WhatsApp</label><input id="whatsapp" name="whatsapp" required placeholder="(00) 00000-0000" autocomplete="tel"></div>
        <div class="field"><label for="email">E-mail</label><input id="email" name="email" type="email" required placeholder="voce@suaempresa.com.br" autocomplete="email"></div>
        <button class="btn btn-primary" type="button" data-next>Próximo</button>
      </div>
      <div data-step hidden>
        <div class="field"><label for="empresa">Empresa ou projeto</label><input id="empresa" name="empresa" placeholder="Nome da empresa"></div>
        <div class="field"><label for="cnpj">CNPJ, se já tiver</label><input id="cnpj" name="cnpj" placeholder="Opcional"></div>
        <div class="field"><label for="ramo">Ramo de atuação</label><input id="ramo" name="ramo" placeholder="O que a empresa faz"></div>
        <div class="row-actions"><button class="btn btn-ghost" style="color:var(--navy);border-color:var(--line)" type="button" data-prev>Voltar</button><button class="btn btn-primary" type="button" data-next>Próximo</button></div>
      </div>
      <div data-step hidden>
        <fieldset class="checks"><legend>Onde você busca ajuda?</legend>{areas}</fieldset>
        <label class="check"><input type="checkbox" name="consent"> Autorizo a Fiscare a usar estes dados para responder ao meu pedido de diagnóstico.</label>
        <div class="row-actions"><button class="btn btn-ghost" style="color:var(--navy);border-color:var(--line)" type="button" data-prev>Voltar</button><button class="btn btn-cta" type="submit">Enviar pelo WhatsApp</button></div>
        <p class="fine">O envio abre uma conversa no WhatsApp da Fiscare, no {PHONE_DISPLAY}. Evite mandar senhas ou documentos por aqui.</p>
      </div>
    </form>
  </div>
</section>
"""
    layout("contato.html", "Diagnóstico gratuito | Fiscare", "Peça o diagnóstico gratuito da Fiscare. Nome, WhatsApp, e-mail e as áreas em que você precisa de ajuda.", "contato", body)


def build_privacy():
    body = page_hero("Privacidade", "Política de Privacidade", "Texto preliminar para revisão jurídica antes da publicação definitiva.") + """
<section class="section"><div class="container prose">
  <h2>Dados e finalidade</h2>
  <p>O formulário solicita nome, WhatsApp, e-mail, nome da empresa, CNPJ (quando houver), ramo de atuação e áreas em que você busca ajuda. Esses dados são usados apenas para responder ao seu pedido de diagnóstico, mediante sua autorização. O CNPJ é opcional: quem ainda não abriu a empresa pode enviar o formulário informando essa condição.</p>
  <p>Nesta versão do site, o formulário abre uma conversa no WhatsApp da Fiscare com os dados que você preencheu. Não há outro destino de envio nesta página.</p>
  <h2>Contato pelo WhatsApp</h2>
  <p>Os botões de WhatsApp deste site abrem uma conversa em wa.me, serviço de terceiros. Ao clicar, você sai deste site e o atendimento passa a ser regido pelos termos e pela política de privacidade do WhatsApp. Recomendamos não enviar dados sensíveis (senhas, documentos completos ou informações de saúde) antes de falar com um integrante da equipe.</p>
  <h2>Consentimento e seus direitos</h2>
  <p>A autorização é solicitada antes do envio. Você poderá solicitar acesso, correção ou exclusão dos seus dados e revogar o consentimento, conforme a LGPD, usando o formulário deste site, o WhatsApp ou as redes sociais oficiais da Fiscare.</p>
  <h2>Segurança e conservação</h2>
  <p>Aplicamos as medidas razoáveis para proteger seus dados contra acesso não autorizado e limitamos sua conservação ao necessário para o atendimento.</p>
</div></section>
"""
    layout("privacidade.html", "Política de Privacidade | Fiscare", "Como a Fiscare usa os dados do formulário de diagnóstico e do contato pelo WhatsApp.", "", body)


def build_terms():
    body = page_hero("Termos", "Termos de Uso", "Texto preliminar sujeito à revisão jurídica antes da publicação definitiva.") + """
<section class="section"><div class="container prose">
  <h2>Diagnóstico gratuito</h2>
  <p>O diagnóstico inicial é gratuito e sem compromisso de contratação. Os serviços de assessoria, escopo e valores dependem de proposta específica e aprovação do cliente.</p>
  <h2>Informações fornecidas</h2>
  <p>Ao solicitar atendimento, informe dados corretos e apenas informações que você está autorizado a compartilhar. Evite enviar documentos, senhas ou dados sensíveis pelo formulário.</p>
  <h2>Canais de atendimento</h2>
  <p>O formulário deste site e a conversa pelo WhatsApp são os canais de contato da Fiscare. A conversa iniciada pelo WhatsApp começa com a mensagem sugerida pela página, que pode ser editada antes do envio. As mesmas recomendações de cuidado com dados sensíveis valem para o WhatsApp.</p>
  <h2>Limites das informações</h2>
  <p>O conteúdo do site é informativo e não substitui uma análise individual do seu negócio. Não há garantia de resultado financeiro ou prazo de atendimento definido nesta página.</p>
</div></section>
"""
    layout("termos.html", "Termos de Uso | Fiscare", "Condições do diagnóstico gratuito, dos canais de atendimento e dos limites das informações publicadas pela Fiscare.", "", body)


def main():
    build_home()
    build_services_index()
    build_service_pages()
    build_how()
    build_about()
    build_glossary()
    build_faq()
    build_contact()
    build_privacy()
    build_terms()
    print("ok")


if __name__ == "__main__":
    main()
