"""Builds the static Blackfield site. Edit the content here, then run: python3 build.py"""
from html import escape, unescape
import json, pathlib

OUT = pathlib.Path(__file__).parent
SITE = "https://theblackfield.com"
EMAIL = "info@theblackfield.com"   # TODO: confirm this mailbox exists before publishing
TAGLINE = "The Future of Investment"
ADDRESS = "Office 52-902, National General<br>Insurance Co. building<br>Port Saeed, Deira<br>Dubai, United Arab Emirates"
MAP = "https://www.google.com/maps/search/?api=1&query=National+General+Insurance+Building+Port+Saeed+Deira+Dubai"

# ---------------------------------------------------------------- icons
def icon(name):
    paths = {
        "founder": '<path d="M12 54h40M18 54V20l14-8 14 8v34"/><path d="M26 28h4M34 28h4M26 37h4M34 37h4"/><path class="g" d="M28 54v-9h8v9"/>',
        "family": '<circle cx="22" cy="20" r="7"/><circle cx="43" cy="23" r="6"/><path d="M9 52c0-10 6-16 13-16s13 6 13 16"/><path class="g" d="M36 38c2-2 4-3 7-3 7 0 12 6 12 15"/>',
        "sme": '<path d="M10 54h44M15 54V38h9v16M28 54V28h9v26M41 54V18h9v36"/><path class="g" d="M13 28l14-12 9 6 15-13"/>',
        "deal": '<path d="M10 22h30l-7-7M54 42H24l7 7"/><circle class="g" cx="32" cy="32" r="4"/>',
        "structure": '<path d="M24 10h16v12H24zM8 42h14v12H8zM42 42h14v12H42z"/><path class="g" d="M32 22v10M15 42V32h34v10"/>',
        "finance": '<path d="M16 8h24l10 10v38H16zM40 8v10h10"/><path class="g" d="M23 44l7-8 6 5 8-11"/>',
        "value": '<path d="M32 10v44M18 54h28M14 18h36"/><path d="M14 18 6 36h16zM50 18l-8 18h16z"/><circle class="g" cx="32" cy="18" r="3"/>',
        "people": '<circle cx="32" cy="18" r="8"/><path d="M18 52c0-12 6-19 14-19s14 7 14 19"/><path class="g" d="M8 52c0-8 3-13 9-14M56 52c0-8-3-13-9-14"/>',
        "search": '<circle cx="28" cy="28" r="17"/><path class="g" d="M41 41l13 13"/>',
        "shield": '<path d="M32 8 52 16v16c0 13-9 20-20 24-11-4-20-11-20-24V16z"/><path class="g" d="m23 31 7 7 12-13"/>',
    }
    return f'<svg class="icon" viewBox="0 0 64 64" aria-hidden="true">{paths[name]}</svg>'

CHEV = '<svg viewBox="0 0 10 10" aria-hidden="true"><path d="M1 3l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.5"/></svg>'

# ---------------------------------------------------------------- data
ADVISE = [  # slug, title, icon, photo, short line, hero line
    ("founder-led-businesses", "Founder-led businesses", "founder", "who-founders",
     "When the business still runs through you, structure is what lets it grow past you."),
    ("family-businesses", "Family businesses", "family", "who-family",
     "Clear roles, decision rights and succession, so the business and the family can both move forward."),
    ("smes", "Small and medium enterprises", "sme", "who-sme",
     "Senior finance and governance support, scoped to the size you are today."),
    ("owners-preparing-a-transaction", "Owners preparing a transaction", "deal", "who-transaction",
     "Get your numbers, your documents and your story ready before a buyer or investor asks."),
]

TEAM = [  # slug, initials, name, role, paragraphs
    ("yasser-al-mulla", "YA", "Yasser Al Mulla", "Founder and Board Member",
     ["Yasser founded Blackfield and sits on its board.",
      "He works with the Co-Founder on the direction of the firm, its governance and the standards every mandate is held to."]),
    ("asma-saeed", "AS", "Asma Saeed", "Co-Founder and Board Member",
     ["Asma co-founded Blackfield and sits on its board.",
      "She works with the Founder on the direction of the firm, its governance and the standards every mandate is held to."]),
    ("mohamed-qadoumi", "MQ", "Mohamed Qadoumi", "Chief Executive Officer",
     ["Mohamed leads Blackfield day to day as Chief Executive Officer.",
      "He is responsible for the consulting launch, the delivery of client mandates and the specialist panel that supports them."]),
    ("yousuf-ridwan", "YR", "Yousuf Ridwan", "CIO",
     ["Yousuf works across the firm while the team is small.",
      "He maintains Blackfield's operating system, document control and AI workflows."]),
]

DISCIPLINES = [
    ("search", "Think like an asset manager", "We look forward: business quality, management, value creation, valuation, downside and returns."),
    ("shield", "Be compliant like a law firm", "We verify identity, ownership and authority, check conflicts first, and refer specialist questions to counsel."),
    ("finance", "Think like an accountant", "We reconcile records, test cash flow and assumptions, and investigate exceptions."),
    ("structure", "Operate like a bank", "Complete files, separate preparation and approval, and an audit trail for every decision."),
]

SERVICES = [
    ("structure", "structure-and-governance", "Structure and governance", "Organisation and holding-structure options, governance policies, decision rights and a succession roadmap."),
    ("finance", "cfo-and-finance", "CFO and finance support", "Cash-flow forecasts, budgets, management reporting, financing readiness and business analysis."),
    ("value", "valuation-and-readiness", "Valuation and transaction readiness", "Valuation model and assumptions, information memorandum and diligence preparation, within permitted scope."),
    ("people", "people-and-organisation", "People and organisation", "Role descriptions, HR policies, workforce planning and leadership processes."),
]

ARTICLES = [  # slug, photo, category, title, minutes, body html
    ("four-questions-before-we-advise", "ins-diligence", "How we work", "Four questions we ask before we advise", 3,
     "<p>Good advice starts before the first recommendation. Every client and opportunity at Blackfield is examined from four perspectives.</p><h2>Is the business good, and can it get better?</h2><p>We look at quality, management, value creation, valuation and the downside, and we write down what would make us pursue, hold or pass.</p><h2>Who are we dealing with?</h2><p>Identity, beneficial ownership and authority to act are verified, and conflicts are checked before a mandate is accepted.</p><h2>Do the numbers hold?</h2><p>Records are reconciled and cash flow and assumptions are tested. Exceptions are investigated, not explained away.</p><h2>Could someone else follow the file?</h2><p>Complete files, separate preparation and approval, and an audit trail mean a decision can be understood long after it was made.</p>"),
    ("governance-for-founder-led-businesses", "ins-governance", "Governance", "Governance that a founder-led business can actually use", 3,
     "<p>Governance is often treated as paperwork for large companies. For a growing business it is simply a clear answer to three questions.</p><h2>Who decides?</h2><p>Write down which decisions belong to shareholders, the board and management. Start with capital, budget, borrowing and related-party transactions.</p><h2>Who can sign?</h2><p>Document signing authority and its limits. Banks, partners and buyers will ask.</p><h2>How do we remember?</h2><p>Keep a decision register with owners and dates, and review it every quarter.</p><p>Three short documents done well are worth more than a manual nobody opens.</p>"),
    ("getting-your-numbers-ready", "ins-cashflow", "Finance", "Getting your numbers ready before someone asks", 3,
     "<p>Lenders, buyers and investors all start in the same place: can the financial story be traced to evidence?</p><h2>Close the books on a schedule</h2><p>A monthly close with reconciliations is the base for everything else.</p><h2>Forecast cash, not only profit</h2><p>A rolling cash-flow forecast shows pressure early enough to act.</p><h2>Keep assumptions visible</h2><p>List each assumption, its source and its date. It makes a valuation discussion far shorter.</p>"),
    ("what-to-expect-from-a-diagnostic", "tab-consulting", "Consulting", "What to expect from your first diagnostic", 2,
     "<p>Every consulting mandate starts with a diagnostic and ends with a prioritised implementation plan.</p><ul><li>We agree scope, purpose and who has authority to instruct us.</li><li>We complete onboarding and conflict checks.</li><li>We review the business through our four disciplines.</li><li>An independent reviewer challenges the findings.</li><li>You receive merits, evidence reviewed, open risks and next steps, with named owners and dates.</li></ul>"),
    ("preparing-a-business-for-sale", "who-transaction", "Transactions", "Preparing a business for sale starts a year early", 3,
     "<p>The best time to organise a business for sale is before there is a buyer.</p><h2>Confirm ownership and authority</h2><p>Make sure share records, licences and signing authority agree with each other.</p><h2>Separate the owner from the operation</h2><p>Document roles and processes so value does not leave with one person.</p><h2>Build the data room early</h2><p>Collect contracts, accounts and policies in one place, with access controlled and recorded.</p>"),
    ("why-independent-review-matters", "tab-investments", "How we work", "Why a second reviewer matters", 2,
     "<p>The person who builds a case is the person least likely to see its gaps.</p><p>Every Blackfield mandate has a case owner and an independent reviewer. The owner gathers evidence and recommends. The reviewer challenges assumptions. The approver records whether the case proceeds, holds or is declined, and why.</p><p>It takes a little longer, and it is how unresolved issues stay visible.</p>"),
]

# ---------------------------------------------------------------- shared layout
NAV = [("consulting", "Consulting"), ("deal-finder", "Deal Finder"), ("investments", "Investments"),
       ("index.html#advise", "Who we advise"), ("about", "About"), ("insights", "Insights"), ("contact", "Contact")]
SEARCH = []

def header(active):
    links = ""
    for slug, label in NAV:
        href = slug if ".html" in slug else slug + ".html"
        here = (slug == active or (slug == "about" and active.startswith(("team-", "careers")))
                or (slug == "insights" and active.startswith("insight-")) or (slug.startswith("index") and active.startswith("advise-")))
        cur = ' aria-current="page"' if here else ""
        links += f'<a href="{href}"{cur}>{label}</a>'
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="header"><div class="bar">
<a class="brand" href="index.html"><img src="assets/logo-white.svg" alt="Blackfield home" width="220" height="40"></a>
<nav class="nav" aria-label="Main">{links}</nav>
<div class="tools">
<button type="button" class="iconbtn theme-btn" aria-label="Switch to dark theme">
<svg class="moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"><path d="M20 14.5A8.5 8.5 0 0 1 9.5 4a8.5 8.5 0 1 0 10.5 10.5z"/></svg>
<svg class="sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="12" cy="12" r="4.5"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M19.1 4.9l-1.4 1.4M6.3 17.7l-1.4 1.4"/></svg></button>
<button type="button" class="iconbtn search-btn" aria-label="Search the site"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="10.5" cy="10.5" r="6.5"/><path d="m15.5 15.5 5 5"/></svg></button>
</div></div></header>
<div class="search" role="dialog" aria-modal="true" aria-label="Search" hidden>
<button type="button" class="iconbtn close" aria-label="Close search"><svg viewBox="0 0 24 24" stroke="currentColor" stroke-width="2"><path d="M5 5l14 14M19 5 5 19"/></svg></button>
<div class="search-inner"><label for="q">Search Blackfield</label><input id="q" type="search" autocomplete="off"><ul id="results" aria-live="polite"></ul></div></div>'''

def field(label, typ="text", full=False, required=True):
    fid = label.lower().replace(" ", "-")
    cls = "field full" if full else "field"
    req = " required" if required else ""
    if typ == "textarea":
        ctl = f'<textarea id="{fid}" name="{label}"{req}></textarea>'
    else:
        ctl = f'<input id="{fid}" name="{label}" type="{typ}"{req}>'
    return f'<div class="{cls}"><label for="{fid}">{label}</label>{ctl}</div>'

FOOTER = f'''<footer class="footer"><div class="wrap">
<div class="footer-top"><img src="assets/logo-white.svg" alt="Blackfield" width="300" height="55">
<p>Blackfield is a management consultancy in Dubai for founder-led businesses, family businesses and selected SMEs.</p></div>
<div class="footer-mid">
<div class="contact-cols"><div><h4>Contact information</h4><address>{ADDRESS}</address><p style="margin-top:12px"><a href="{MAP}" target="_blank" rel="noopener">Get directions</a></p></div>
<div><h4>Write to us</h4><p><a href="mailto:{EMAIL}">{EMAIL}</a></p></div></div>
<div class="news"><h3>Get insights that help you prepare for what comes next.</h3><p>Ask to receive our notes on governance, finance and transaction readiness.</p>
<form data-mail="Insights sign-up"><div class="fields">{field("First name")}{field("Last name")}{field("Email address", "email", True)}</div>
<button class="btn light" style="margin-top:18px">Sign up</button><p class="note" role="status"></p></form></div></div>
<p class="disclaimer">Blackfield Management &amp; Advisory L.L.C is licensed by the Dubai Department of Economy and Tourism for management consultancy (Commercial Licence No. 1673847). It is not authorised as a financial services or investment firm. It does not hold client or investor money, and nothing on this website is investment, legal or tax advice, or an offer or solicitation to buy or sell any security or interest in a fund.</p>
<div class="legal"><span>© 2026 Blackfield Management &amp; Advisory L.L.C. All rights reserved.</span><span><a href="careers.html">Careers</a><a href="about.html">Our team</a><a href="privacy.html">Privacy policy</a><a href="terms.html">Terms of use</a></span></div>
</div></footer>
<button type="button" class="totop" aria-label="Back to top" hidden><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2.5c3.2 2.3 4.8 5.6 4.8 9.3L15.5 16h-7l-1.3-4.2c0-3.7 1.6-7 4.8-9.3z"/><circle cx="12" cy="9.5" r="1.8"/><path d="M7.4 12.5 4.5 15.5V19l4-2M16.6 12.5l2.9 3V19l-4-2"/><path class="flame" d="M10.3 18.5 12 22l1.7-3.5"/></svg></button>'''

def cta(text="Let’s start with what you are trying to achieve.", button="Let’s get started"):
    return f'<section class="cta"><div class="wrap"><p>{text}</p><a class="btn" href="contact.html">{button}</a></div></section>'

def hero(photo, title, text, label, href, pos="50% 35%"):
    return f'''<section class="hero"><img src="assets/img/{photo}.jpg" alt="" style="object-position:{pos}" fetchpriority="high">
<div class="wrap"><div class="hero-copy"><h1>{title}</h1><p>{text}</p><a class="btn" href="{href}">{label}</a></div></div></section>'''

PAGES = []
def page(slug, title, desc, body, keywords=""):
    PAGES.append((slug, title, desc, body))
    SEARCH.append({"u": slug + ".html", "t": title, "k": desc + " " + keywords})

def card(a):
    slug, photo, cat, title, mins, _ = a
    return f'<a class="card" href="insight-{slug}.html"><figure><img src="assets/img/{photo}.jpg" alt="" loading="lazy"></figure><span class="cat">{cat}</span><h3>{title}</h3><span class="meta">{mins} min read</span></a>'

def person(t):
    slug, ini, name, role, _ = t
    return f'<a class="person" href="team-{slug}.html"><div class="avatar" aria-hidden="true">{ini}</div><h3>{name}</h3><p>{role}</p></a>'

def why(items):
    return '<div class="why">' + "".join(f"<div><h3>{h}</h3><p>{p}</p></div>" for h, p in items) + "</div>"

def service_grid(items, link=False):
    out = ""
    for ic, anchor, t, p in items:
        ident = f' id="{anchor}"' if anchor else ""
        out += f'<div class="service"{ident}>{icon(ic)}<h3>{t}</h3><p>{p}</p></div>'
    return out

# ---------------------------------------------------------------- home
tiles = "".join(f'<a class="tile" href="advise-{s}.html">{icon(i)}<span>{t}</span></a>' for s, t, i, _, _ in ADVISE)
OFFER = [  # title, status, line, photo, link
    ("Consulting", "Open from 1 January 2027", "A diagnostic first, then a prioritised plan with named owners.", "hero-consulting", "consulting.html"),
    ("Deal Finder", "In preparation", "Business sales and equity opportunities, screened before they are shared.", "hero-dealfinder", "deal-finder.html"),
    ("Investment opportunities", "Planned", "Fund and project opportunities with suitably licensed managers.", "hero-investments", "investments.html"),
    ("Asset management", "Long-term ambition", "We are building the track record to seek authorisation as a regulated asset manager.", "hero-about", "investments.html"),
    ("CFO and finance support", "Consulting service", "Cash-flow forecasts, budgets, reporting and financing readiness.", "ins-cashflow", "consulting.html#cfo-and-finance"),
    ("Structure and governance", "Consulting service", "Decision rights, governance policies and a succession roadmap.", "who-founders", "consulting.html#structure-and-governance"),
    ("Valuation and readiness", "Consulting service", "A valuation model, memorandum and diligence pack before anyone asks.", "who-transaction", "consulting.html#valuation-and-readiness"),
]
offer = "".join(f'''<a class="slide" href="{u}"><img src="assets/img/{ph}.jpg" alt="" draggable="false"><span class="slide-text"><span class="tag">{st}</span><strong>{t}</strong><span>{tx}</span></span></a>''' for t, st, tx, ph, u in OFFER)


SHOW = f'''<section class="section center tint show" id="what-we-do" aria-roledescription="carousel" aria-label="What we do">
<div class="wrap" data-reveal><h2>What we do</h2><p class="lead">Advice today, with more opening in stages.</p></div>
<div class="stagebox" data-rotate="2500">{offer}</div>
<div class="controls"><button type="button" class="ctl prev" aria-label="Previous"><svg viewBox="0 0 16 16"><path d="M10 3 5 8l5 5" fill="none" stroke="currentColor" stroke-width="2"/></svg></button><div class="dots"></div>
<button type="button" class="ctl next" aria-label="Next"><svg viewBox="0 0 16 16"><path d="m6 3 5 5-5 5" fill="none" stroke="currentColor" stroke-width="2"/></svg></button></div></section>'''

QUESTIONS = [
    ("What do you have?", ["A profitable business", "Growing revenue", "Numbers you don’t fully trust", "Roles that are informal", "Family in the business", "An offer or approach"]),
    ("What do you want?", ["To grow with control", "To raise financing", "To bring in a partner", "To sell one day", "To hand over well", "A stronger team"]),
    ("What do you need to get there?", ["Structure and governance", "CFO and finance support", "A valuation", "Transaction readiness", "People and organisation", "A succession roadmap"]),
]
def lane(i, q, opts):
    half = "".join(f"<li>{o}</li>" for o in opts * 2)
    return (f'<div class="ask{" back" if i == 1 else ""}{" answer" if i == 2 else ""}"><h3>{q}</h3>'
            f'<ul class="sr">{"".join(f"<li>{o}</li>" for o in opts)}</ul>'
            f'<div class="lane" aria-hidden="true"><div class="belt" style="--t:{(46, 52, 42)[i]}s"><ul>{half}</ul><ul>{half}</ul></div></div></div>')

lanes = "".join(lane(i, q, o) for i, (q, o) in enumerate(QUESTIONS))
JOURNEY = f'''<section class="journey" aria-label="Three questions">{lanes}
<div class="asks-foot"><a class="btn gold" href="contact.html">Talk it through with us</a></div></section>'''

TICKER = "".join(f"<li>{t}</li>" for t in ["Structure and governance", "CFO and finance support", "Valuation", "Transaction readiness", "People and organisation", "Succession", "Management reporting", "Cash-flow forecasting"])

page("index", "Home", "Management consultancy in Dubai: structure, finance, transaction readiness and people.",
 f'''<section class="hero home"><img src="assets/img/hero-home.jpg" alt="" style="object-position:60% 50%" fetchpriority="high">
<div class="wrap"><div class="hero-copy"><h1><span>Assess.</span><span>Structure.</span><span>Advance.</span></h1>
<p>We help business owners make clearer decisions and prepare for their next step.</p>
<div class="hero-actions"><a class="btn gold" href="about.html">Learn more about us</a><a class="textlink" href="#journey">Find your starting point</a></div></div></div></section>
<div class="ticker"><div class="track"><ul>{TICKER}</ul><ul aria-hidden="true">{TICKER}</ul></div></div>
{SHOW}
<section class="section" id="advise"><div class="wrap advise"><div data-reveal><h2>Who we advise</h2><p>We help you plan what comes next for your business.</p>
<p>By getting to know your circumstances, goals and constraints, we build a prioritised plan with practical advice and clear owners, so you know what to do first and why.</p></div>
<div class="tiles" data-reveal style="--d:.12s">{tiles}</div></div></section>
<div id="journey">{JOURNEY}</div>
<section class="section center" id="insights"><div class="wrap"><div data-reveal><h2>Insights</h2><p class="lead">Practical notes on running, reviewing and preparing a business.</p></div>
<div class="cards" data-reveal style="--d:.1s">{"".join(card(a) for a in ARTICLES)}</div><div class="pager"></div></div></section>'''
 + cta())

# ---------------------------------------------------------------- who we advise
for slug, title, ic, photo, line in ADVISE:
    page("advise-" + slug, title, line,
     hero(photo, title, line, "Book a meeting", "contact.html", "50% 40%")
     + '<section class="section center"><div class="wrap"><h2>Why choose us?</h2>' + why([
         ("Focused expertise", "Structure, finance, transaction readiness and people, handled together rather than in separate silos."),
         ("Independent thinking", "A second reviewer challenges every recommendation before it reaches you."),
         ("Whole-business view", "We look at ownership, cash, people and risk before we suggest a change."),
         ("Working partner", "We work alongside your accountant and lawyer, and bring in specialists when the question needs one."),
     ]) + '</div></section>'
     + f'<section class="section center tint"><div class="wrap"><h2>How we can help</h2><div class="services" style="grid-template-columns:repeat(auto-fit,minmax(240px,1fr))">{service_grid([(i, "", t, p) for i, _, t, p in SERVICES])}</div><p style="margin-top:40px"><a class="btn" href="consulting.html">Explore consulting</a></p></div></section>'
     + f'<section class="section center"><div class="wrap"><h2>Explore topics that matter to you</h2><div class="cards">{"".join(card(a) for a in ARTICLES[1:4])}</div></div></section>'
     + cta("Let’s start planning your next step."), "who we advise")

# ---------------------------------------------------------------- about, team, careers
page("about", "About us", "Who Blackfield is and the four disciplines behind every mandate.",
 hero("hero-about", "About us", "An advisory business in Dubai that helps clients assess opportunities, structure their next steps and connect with relevant expertise and capital relationships.", "Meet with us", "contact.html", "50% 60%")
 + f'''<section class="section"><div class="wrap split"><img src="assets/img/who-sme.jpg" alt="" loading="lazy"><div><h2>Who we are</h2><p style="margin-top:18px">Blackfield applies the discipline of an institutional asset manager to business consultancy.</p>
<p>You should see that in documented diligence, independent challenge, consistent reporting and clear accountability on every mandate.</p></div></div></section>
<section class="section center tint"><div class="wrap"><h2>Four disciplines behind every mandate</h2>{why([(t, p) for _, t, p in DISCIPLINES])}</div></section>
<section class="section center"><div class="wrap"><h2>Our team</h2><div class="team">{"".join(person(t) for t in TEAM)}</div></div></section>''' + cta(),
 "team disciplines values")

for slug, ini, name, role, paras in TEAM:
    page("team-" + slug, name, role + " at Blackfield.",
     f'''<section class="section"><div class="wrap bio-head"><div class="avatar" aria-hidden="true">{ini}</div>
<div class="bio-card"><h1>{name}</h1><p>{role}</p><a class="btn" href="mailto:{EMAIL}?subject=For%20{name.replace(" ", "%20")}">Email</a></div></div></section>
<section class="section" style="padding-top:0"><div class="wrap about-me"><h2>About</h2><div>{"".join(f"<p>{p}</p>" for p in paras)}</div></div></section>
<section class="section center tint"><div class="wrap"><h2>The rest of the team</h2><div class="team" style="grid-template-columns:repeat(auto-fit,minmax(200px,1fr))">{"".join(person(t) for t in TEAM if t[0] != slug)}</div></div></section>''' + cta(), "team")

page("careers", "Careers", "Working at Blackfield and joining our specialist panel.",
 hero("hero-careers", "Careers", "We are a small team building carefully. We look for people who like evidence, clear writing and finishing what they start.", "Introduce yourself", f"mailto:{EMAIL}?subject=Careers", "50% 30%")
 + '<section class="section center"><div class="wrap"><h2>Where you might fit</h2>' + why([
     ("Specialist panel", "CFO, accounting, HR, valuation, legal and tax specialists who work with us mandate by mandate."),
     ("Advisors", "Experienced people who can challenge our diagnoses and delivery plans."),
     ("Core team", "Roles open as client mandates grow. Tell us what you do well."),
     ("How we assess", "Experience, references and independence, plus how you would challenge a sample file."),
 ]) + '</div></section>' + cta("Think you would work well with us?", "Get in touch"), "jobs hiring")

# ---------------------------------------------------------------- what we do
def anchors(items):
    return '<nav class="anchors" aria-label="On this page"><div class="wrap"><ul>' + "".join(f'<li><a href="#{a}">{t}</a></li>' for a, t in items) + "</ul></div></nav>"

def process(title, intro, steps):
    lis = "".join(f"<li><h3>{h}</h3><p>{p}</p></li>" for h, p in steps)
    return f'<section class="section center dark" id="process"><div class="wrap"><h2>{title}</h2><p class="lead">{intro}</p><ol class="steps">{lis}</ol></div></section>'

def checklist(ident, title, sub, intro, items, photo):
    return f'''<section class="section" id="{ident}"><div class="wrap split" style="align-items:start"><div><h2>{title}</h2><h3 style="margin-top:24px">{sub}</h3><p>{intro}</p>
<ul class="checks">{"".join(f"<li>{i}</li>" for i in items)}</ul></div><img src="assets/img/{photo}.jpg" alt="" loading="lazy" style="aspect-ratio:4/5"></div></section>'''

page("consulting", "Consulting", "Structure and governance, CFO support, valuation readiness, people and organisation.",
 hero("hero-consulting", "Consulting", "Whether you are organising a growing business, tightening its finances or preparing for a transaction, we build a plan around your goals.", "Meet with an advisor", "contact.html", "70% 40%")
 + anchors([(s[1], s[2]) for s in SERVICES] + [("diagnostic", "Diagnostic"), ("process", "Our process")])
 + f'<section class="section center tint"><div class="wrap"><h2>How we can help</h2><div class="services" style="grid-template-columns:repeat(auto-fit,minmax(240px,1fr))">{service_grid(SERVICES)}</div></div></section>'
 + checklist("diagnostic", "The four-discipline diagnostic", "Where does your business stand today?",
             "Every mandate starts here. It is the right place to begin if you are:",
             ["Growing faster than your structure", "Preparing for financing, investment or a sale", "Planning succession or a change of roles", "Unsure what to fix first"], "who-founders")
 + process("Our process includes", "One case record from first contact to closure.", [
     ("Intake and authority", "We capture scope, purpose and who has authority to instruct us."),
     ("Onboarding and conflicts", "Identity, beneficial ownership and conflicts are checked before we proceed."),
     ("Assessment", "Your business is reviewed through our four disciplines, linked to dated evidence."),
     ("Review and approval", "An independent reviewer challenges gaps. We record proceed, hold or decline."),
     ("Delivery and monitoring", "You get a prioritised plan with owners and dates, and we track actions."),
     ("Close and learn", "The approved record is archived and feedback improves the next mandate."),
 ]) + cta("Ready to put a plan into action?", "Get started"), "cfo valuation governance hr")

page("deal-finder", "Deal Finder", "A curated marketplace for business sales and equity opportunities, in preparation.",
 hero("hero-dealfinder", "Deal Finder", "A curated marketplace for business sales and equity opportunities, with documented screening before anything is shared. In preparation.", "Register your interest", "contact.html", "70% 30%")
 + anchors([("what", "What it is"), ("screening", "Screening"), ("process", "How it will work")])
 + '<section class="section center" id="what"><div class="wrap"><h2>What we are building</h2><p class="lead">Deal Finder is not open yet. It starts as a private pilot only after written legal classification of the platform and its activities.</p>' + why([
     ("For owners", "A structured way to prepare an opportunity and have it reviewed before anyone sees it."),
     ("For counterparties", "A dated brief that states the checks completed, the limits of the evidence and the open items."),
     ("Controlled access", "Eligibility checks, terms and confidentiality before any data-room access."),
     ("Licensed routes", "Regulated advice, placement or execution goes to properly authorised providers."),
 ]) + '</div></section>'
 + checklist("screening", "Documented screening", "What we check before an opportunity is shared", "Each submission is reviewed for:",
             ["The owner, beneficial owners and any introducer", "Signed authority and existing agent or fee mandates", "Investment merits and downside", "Financial evidence and material gaps"], "tab-dealfinder")
 + process("How it will work", "Planned flow, subject to legal confirmation.", [
     ("Submission", "The opportunity and the introduction are registered."),
     ("Review", "Merits, ownership and financial evidence are tested."),
     ("Publication", "An approved, dated brief is shared, with risks stated."),
     ("Access", "Eligible users accept terms and an NDA, with an audit trail."),
     ("Execution", "Regulated activity is handled by authorised providers."),
     ("Closure", "Completion evidence is recorded and fees are invoiced."),
 ]) + cta("Have an opportunity to discuss?", "Register your interest"), "marketplace sale equity deals")

page("investments", "Investment opportunities", "Planned fund and project opportunities with licensed managers.",
 hero("hero-investments", "Investment opportunities", "A planned pillar: fund and project-specific opportunities developed with suitably licensed managers.", "Talk to us", "contact.html", "70% 50%")
 + '<section class="section center"><div class="wrap"><h2>How we intend to work</h2><p class="lead">Blackfield is not offering any fund or investment product today. No launch is announced until the structure, licensed manager, documentation and approvals are in place.</p>' + why([
     ("Assessment first", "Each opportunity is assessed through our four disciplines before any referral."),
     ("Licensed manager", "The manager performs its own diligence and keeps the regulated investment decisions."),
     ("Separate money", "Subscription funds move only through authorised arrangements, never through Blackfield."),
     ("Clear boundaries", "Investor class, sectors, ticket size, term and exit policy are set before anything proceeds."),
 ]) + '</div></section>' + cta("Want to know when this opens?", "Stay in touch"), "funds spv")

# ---------------------------------------------------------------- insights
page("insights", "Insights", "Practical notes on governance, finance and transaction readiness.",
 f'''<section class="section center"><div class="wrap"><h1>Insights</h1><p class="lead">Practical notes on running, reviewing and preparing a business.</p>
<div class="cards">{"".join(card(a) for a in ARTICLES)}</div><div class="pager"></div></div></section>''' + cta(), "articles news")

for i, (slug, photo, cat, title, mins, body) in enumerate(ARTICLES):
    more = [ARTICLES[(i + n) % len(ARTICLES)] for n in (1, 2, 3)]
    page("insight-" + slug, title, cat + ". " + title,
     f'''<article class="section"><div class="wrap prose"><h1>{title}</h1><p class="meta">{cat}. {mins} min read.</p><img src="assets/img/{photo}.jpg" alt="">{body}
<p><em>General information only, not advice on your circumstances.</em></p></div></article>
<section class="section center tint"><div class="wrap"><h2>Keep reading</h2><div class="cards">{"".join(card(a) for a in more)}</div></div></section>''' + cta())

# ---------------------------------------------------------------- contact, login, legal
page("contact", "Meet with us", "Contact Blackfield in Dubai.",
 hero("hero-contact", "Meet with us", "Tell us what you are trying to achieve. We will start by getting to know each other and answering your questions.", "Send a message", "#message", "60% 30%")
 + f'''<section class="section center" id="message"><div class="wrap"><h2>Send us a message</h2><p class="lead">Please don’t include confidential documents or account details.</p>
<div class="form-wrap"><form data-mail="Website enquiry"><div class="fields">{field("Full name")}{field("Company", required=False)}{field("Email", "email")}{field("Phone", "tel", required=False)}{field("How can we help?", "textarea", True)}</div>
<button class="btn">Prepare email</button><p class="note" role="status"></p></form></div></div></section>''', "contact address email meeting")

DRAFT = "<p class='meta'>Draft for legal review before publication.</p>"
page("privacy", "Privacy policy", "How Blackfield handles personal information.",
 f'''<article class="section"><div class="wrap prose"><h1>Privacy policy</h1>{DRAFT}
<h2>What we receive</h2><p>If you email us or use a form on this site, we receive the details you choose to send, such as your name, company, email address and message. The forms open your own email app, so nothing is sent until you send it.</p>
<h2>How we use it</h2><p>We use it to reply to you, to run onboarding and conflict checks if you ask us to act, and to send insights if you sign up.</p>
<h2>Your choices</h2><p>You can ask to see, correct or delete your information, or stop receiving insights, by writing to <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>Third parties</h2><p>We do not sell personal information. This site does not use advertising or analytics cookies.</p></div></article>''')
page("terms", "Terms of use", "Terms for using this website.",
 f'''<article class="section"><div class="wrap prose"><h1>Terms of use</h1>{DRAFT}
<h2>General information</h2><p>The content of this website is general information. It is not investment, legal, tax or accounting advice.</p>
<h2>No offer</h2><p>Nothing here is an offer or solicitation to buy or sell any security, fund interest or business. Services described as planned or in preparation are not yet available.</p>
<h2>Engagements</h2><p>Blackfield acts for a client only under a written engagement agreed after onboarding and conflict checks.</p>
<h2>Ownership</h2><p>The Blackfield name, logo and content belong to Blackfield Management &amp; Advisory L.L.C. Photography is from Unsplash under the Unsplash Licence.</p></div></article>''')

# ---------------------------------------------------------------- write
data = f"<script>window.EMAIL={json.dumps(EMAIL)};window.PAGES={json.dumps(SEARCH)}</script>"
for slug, title, desc, body in PAGES:
    full = f"Blackfield | {TAGLINE}" if slug == "index" else f"{title} | Blackfield"
    # link previews (WhatsApp, LinkedIn, X) read these from the served HTML
    url = SITE + "/" + ("" if slug == "index" else slug)
    share = "\n".join(f'<meta {k}="{n}" content="{escape(unescape(v))}">' for k, n, v in [
        ("property", "og:title", full), ("property", "og:description", desc), ("property", "og:url", url),
        ("property", "og:type", "website"), ("property", "og:site_name", "Blackfield"),
        ("property", "og:image", SITE + "/assets/img/share-preview.png"),
        ("property", "og:image:width", "1200"), ("property", "og:image:height", "630"),
        ("property", "og:image:alt", "Blackfield logo"), ("name", "twitter:card", "summary_large_image")])
    html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full}</title>
<meta name="description" content="{desc}">
{share}
<link rel="icon" href="assets/monogram-white.svg" type="image/svg+xml">
<script>(function(){{var d=document.documentElement,t;try{{t=localStorage.getItem("bf-theme")}}catch(e){{}}d.dataset.theme=t||(matchMedia("(prefers-color-scheme: dark)").matches?"dark":"light");d.classList.add("js")}})()</script>
<link rel="stylesheet" href="assets/styles.css">
</head>
<body>
{header(slug)}
<main id="main">
{body}
</main>
{FOOTER}
{data}
<script src="assets/site.js"></script>
</body>
</html>
'''
    (OUT / f"{slug}.html").write_text(html, encoding="utf-8")
print(len(PAGES), "pages")
