#!/usr/bin/env python3
"""Generate the DeceasedCraft independent guide site into ./site (no deps)."""
import html, json, os, shutil, urllib.request

BASE = "https://deceasedcraft.pages.dev"
CF = "https://www.curseforge.com/minecraft/modpacks/deceasedcraft"
# Direct file download (official CurseForge CDN). Auto-refreshed at build time
# from api.cfwidget.com; fallback below is the last verified file (31 Dec 2026).
DL = {"name": "DeceasedCraft_Beta_5.11.24.zip", "size_mb": "172.1",
      "url": "https://mediafilez.forgecdn.net/files/10763/254/DeceasedCraft_Beta_5.11.24.zip"}
try:
    _d = json.load(urllib.request.urlopen("https://api.cfwidget.com/minecraft/modpacks/deceasedcraft", timeout=15))["download"]
    _fid = str(_d["id"])
    DL = {"name": _d["name"], "size_mb": f"{_d['filesize']/1e6:.1f}",
          "url": f"https://mediafilez.forgecdn.net/files/{_fid[:-3]}/{_fid[-3:]}/{_d['name']}"}
except Exception:
    pass
CHECKED = "31 Dec 2026"
ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "site")

CSS = """
:root{--bg:#0b0e0a;--panel:#151a13;--panel2:#1c2319;--line:#2e3a28;--txt:#e8ead9;--mut:#a9b39a;--acc:#9acd32;--acc2:#c6e265;--warn:#e0a526;--danger:#d95436}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--txt);font:16px/1.65 system-ui,-apple-system,Segoe UI,Roboto,Arial,sans-serif}
a{color:var(--acc2)}a:hover{text-decoration:underline}
header{position:sticky;top:0;z-index:9;background:rgba(11,14,10,.96);border-bottom:1px solid var(--line)}
.nav{max-width:1080px;margin:auto;display:flex;flex-wrap:wrap;gap:6px 16px;align-items:center;padding:12px 18px}
.logo{font-weight:900;font-size:20px;color:#fff;text-decoration:none;letter-spacing:.4px;margin-right:auto}
.logo span{color:var(--acc)}
.nav a{color:var(--mut);text-decoration:none;font-size:14.5px;font-weight:600}
.nav a:hover,.nav a.on{color:#fff}
.wrap{max-width:1080px;margin:auto;padding:0 18px 56px}
.hero{padding:44px 0 8px;background:radial-gradient(700px 300px at 15% 0%,rgba(154,205,50,.16),transparent 60%),radial-gradient(600px 260px at 90% 10%,rgba(217,84,54,.12),transparent 60%)}
.skyline{display:block;width:100%;height:74px;margin:18px 0 0;opacity:.9}
h1{font-size:clamp(30px,5.4vw,50px);line-height:1.12;margin:8px 0 14px;color:#fff}
h2{font-size:clamp(22px,3.4vw,30px);color:#fff;margin:38px 0 10px;line-height:1.25}
h3{font-size:19px;color:#fff;margin:26px 0 8px}
p,li{color:var(--txt)} .mut{color:var(--mut)} .lead{font-size:18.5px;color:#d6dbc4;max-width:760px}
.kicker{color:var(--acc);font-weight:800;letter-spacing:2px;text-transform:uppercase;font-size:12.5px}
.btn{display:inline-block;background:var(--acc);color:#10150a;font-weight:900;font-size:18px;padding:15px 28px;border-radius:10px;text-decoration:none;box-shadow:0 6px 24px rgba(154,205,50,.25)}
.btn:hover{background:var(--acc2);text-decoration:none}
.btn2{display:inline-block;border:1px solid var(--line);color:#fff;font-weight:700;padding:14px 22px;border-radius:10px;text-decoration:none;background:var(--panel)}
.cta{display:flex;flex-wrap:wrap;gap:12px;margin:22px 0 10px}
.meta{font-size:14px;color:var(--mut)}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:14px;margin:18px 0}
.card{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:18px}
.card h3{margin-top:0}.card p{color:var(--mut);margin-bottom:0}
table{width:100%;border-collapse:collapse;margin:16px 0;background:var(--panel);border:1px solid var(--line);border-radius:10px;overflow:hidden;display:block;overflow-x:auto}
th,td{padding:11px 14px;text-align:left;border-bottom:1px solid var(--line);vertical-align:top;min-width:130px}
th{color:#fff;background:var(--panel2)}
code{background:#222b1d;padding:2px 7px;border-radius:6px;font-size:.92em;color:var(--acc2);word-break:break-all}
pre{background:#0f130d;border:1px solid var(--line);border-radius:10px;padding:16px;overflow-x:auto}
pre code{background:none;padding:0;color:#d6dbc4}
.note{border-left:4px solid var(--warn);background:#211c10;padding:14px 18px;border-radius:0 10px 10px 0;margin:18px 0}
.tip{border-left:4px solid var(--acc);background:#16200f;padding:14px 18px;border-radius:0 10px 10px 0;margin:18px 0}
ol.steps>li{margin-bottom:12px}
details{background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:14px 18px;margin:10px 0}
summary{cursor:pointer;font-weight:700;color:#fff}
footer{border-top:1px solid var(--line);background:#090c08}
.foot{max-width:1080px;margin:auto;padding:28px 18px;color:var(--mut);font-size:14px}
.foot a{color:var(--mut)} .foot nav{display:flex;flex-wrap:wrap;gap:8px 18px;margin-bottom:14px}
@media(max-width:640px){.btn,.btn2{width:100%;text-align:center}.hero{padding-top:28px}}
"""

SKYLINE = """<svg class="skyline" viewBox="0 0 1080 74" preserveAspectRatio="none" aria-hidden="true"><path fill="#1c2319" d="M0 74V38h46V18h30v20h24V8h38l8 14h30v16h42V24h34v14h28V12h40v26h36V20h30v18h44V6h36v32h30V16h38v22h34V26h40v12h36V10h34v28h42V22h32v16h38V14h36v24h40V28h34v10h36V18h38v20h34V74z"/><g fill="#c6e265" opacity=".75"><rect x="58" y="26" width="6" height="8"/><rect x="132" y="18" width="6" height="8"/><rect x="238" y="30" width="6" height="8"/><rect x="352" y="22" width="6" height="8"/><rect x="470" y="16" width="6" height="8"/><rect x="590" y="28" width="6" height="8"/><rect x="706" y="20" width="6" height="8"/><rect x="824" y="30" width="6" height="8"/><rect x="940" y="24" width="6" height="8"/></g></svg>"""

FAVICON = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='12' fill='%23151a13'/%3E%3Cpath d='M14 52V26h10v-8h8v8h6V14h12v38z' fill='%239acd32'/%3E%3Crect x='24' y='30' width='6' height='7' fill='%230b0e0a'/%3E%3Crect x='42' y='24' width='5' height='6' fill='%230b0e0a'/%3E%3C/svg%3E"

NAV = [("/", "Home"), ("/download/", "Download"), ("/install/", "Install"),
       ("/server/", "Server"), ("/versions/", "Versions"), ("/quests/", "Guide"),
       ("/crash-fix/", "Crash Fix"), ("/faq/", "FAQ")]

def faq_ld(pairs):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in pairs]}

def page(slug, title, desc, body, faq=None):
    url = BASE + slug
    nav = "".join(f'<a href="{h}"{" class=on" if h == slug else ""}>{t}</a>' for h, t in NAV)
    ld = [{"@context": "https://schema.org", "@type": "WebSite", "name": "DeceasedCraft Guide",
           "url": BASE + "/"}]
    if faq:
        ld.append(faq_ld(faq))
    scripts = "".join(f'<script type="application/ld+json">{json.dumps(x)}</script>' for x in ld)
    doc = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:type" content="website"><meta property="og:url" content="{url}">
<link rel="icon" href="{FAVICON}"><style>{CSS}</style>{scripts}</head>
<body><header><div class="nav"><a class="logo" href="/">DECEASED<span>CRAFT</span></a>{nav}</div></header>
<main class="wrap">{body}</main>
<footer><div class="foot"><nav>
<a href="/download/">Download</a><a href="/install/">Install</a><a href="/server/">Server</a>
<a href="/curseforge/">CurseForge</a><a href="/versions/">Versions</a><a href="/quests/">Quests &amp; Guide</a>
<a href="/crash-fix/">Crash Fix</a><a href="/bedrock/">Bedrock</a><a href="/vs-cursed-walking/">Vs Cursed Walking</a>
<a href="/faq/">FAQ</a><a href="/about/">About</a><a href="/privacy/">Privacy</a><a href="/contact/">Contact</a></nav>
<p>Independent fan guide, checked {CHECKED}. Not affiliated with Mojang, Microsoft, CurseForge, or the DeceasedCraft authors. Minecraft is a trademark of Mojang AB. All downloads go to the authors' CurseForge page — this site hosts no game files.</p>
</div></footer></body></html>"""
    path = os.path.join(OUT, slug.strip("/"), "index.html") if slug != "/" else os.path.join(OUT, "index.html")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(doc)
    return slug

def hero(kicker, h1, lead):
    return f"""<section class="hero"><p class="kicker">{kicker}</p><h1>{h1}</h1>
<p class="lead">{lead}</p>
<div class="cta"><a class="btn" href="{DL['url']}" rel="noopener" download>⬇ Download DeceasedCraft Beta 5.11.24 ({DL['size_mb']} MB)</a>
<a class="btn2" href="/install/">How to install →</a></div>
<p class="meta">Direct file download from the official CurseForge CDN — click and the zip downloads.</p>
<p class="meta">Latest: <strong>Beta 5.11.24</strong> (31 Dec 2026) · Minecraft 1.20.1 · Forge · 172.1 MB · 10.7M downloads · checked {CHECKED}</p>
{SKYLINE}</section>"""

PAGES = []
def add(*a, **k):
    PAGES.append(page(*a, **k))

def build():
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)

    # ---------- HOME ----------
    add("/", "DeceasedCraft Download — Urban Zombie Apocalypse Modpack (1.20.1)",
        "Download DeceasedCraft, the urban zombie apocalypse Minecraft modpack for 1.20.1 Forge. Latest Beta 5.11.24, install steps, server setup, RAM and crash fixes.",
        hero("Minecraft zombie apocalypse modpack", "DeceasedCraft Download",
             "Loot ruined cities, survive the infected, climb a Create + Immersive Engineering tech tree and brave the radioactive Wasteland to find the cure. DeceasedCraft is a handcrafted urban zombie survival modpack inspired by Project Zomboid and 7 Days to Die — get it free from the authors' CurseForge page.") + """
<h2>What is DeceasedCraft?</h2>
<p>Instead of a peaceful overworld, you spawn in a vast procedurally generated city built with The Lost Cities and split into five custom districts. Over 70 buildings were hand-crafted by _C70_, a professional architect, with 1,000+ loot tables across them. You claim a building, establish a base, and prepare — because horde waves based on your individual playtime grow stronger as the days pass.</p>
<div class="grid">
<div class="card"><h3>🧟 20+ special zombies</h3><p>Unique infected types across every district, plus a custom horde system that scales with playtime and difficulty (Easy, Normal, Hard, and an /apocalypseMode for the truly brave).</p></div>
<div class="card"><h3>🔫 150+ weapons &amp; guns</h3><p>A huge arsenal balanced for different playstyles, 20+ armour sets across four progression tiers, and vehicles you can restore or build from scratch.</p></div>
<div class="card"><h3>⚙️ Real tech progression</h3><p>A tech system built around Create and Immersive Engineering rewards exploration and scavenging — automate almost everything once you master it.</p></div>
<div class="card"><h3>📜 Quests, NPCs &amp; story</h3><p>10+ custom NPCs with their own quests and story; finish a quest to unlock trading. A fully realised quest line and backstory drives you toward the cure.</p></div>
<div class="card"><h3>🦠 Infection &amp; survival</h3><p>Get bitten and you may become infected — cure yourself with a golden apple or succumb and turn. Body-part damage, thirst, temperature, seasons, diet-based hearts and a custom skill tree.</p></div>
<div class="card"><h3>🏙️ Five districts</h3><p>Progress from suburb residential blocks through high-rises to the radioactive Wasteland. Parkour, decoration and furniture mods round out base life.</p></div>
</div>
<h2>Which version should you download?</h2>
<table><tr><th>Version</th><th>Minecraft</th><th>Status</th><th>Pick it if…</th></tr>
<tr><td><strong>Beta 5.11.24</strong> (31 Dec 2026)</td><td>1.20.1 Forge</td><td>Open beta of v6.0</td><td>You want the newest districts, guns and zombies. Cure chapter can be completed and the Wasteland is present, but the Abyss district and final-tier gear are not in yet.</td></tr>
<tr><td><strong>v5.5.5</strong> (12 Jul 2024)</td><td>1.18.2 Forge</td><td>Complete release</td><td>You want a finished playthrough with an ending while v6.0 is in development.</td></tr>
<tr><td><strong>DH Edition</strong></td><td>1.20.1 Forge</td><td>Alpha variant</td><td>You have a powerful PC and want Distant Horizons long view distance. Needs more RAM — see below.</td></tr></table>
<p>Full history on the <a href="/versions/">versions page</a>. Note: 5.10 saves are incompatible with 5.11, and v6.0 will not be compatible with 5.11 due to large worldgen changes, so start a fresh world for each line.</p>
<h2>System requirements (RAM allocation)</h2>
<table><tr><th></th><th>Singleplayer</th><th>Client</th><th>Server</th></tr>
<tr><td>Minimum</td><td>7 GB</td><td>7 GB</td><td>8 GB</td></tr>
<tr><td>Recommended</td><td>8 GB</td><td>8 GB</td><td>10 GB+</td></tr>
<tr><td>DH Edition recommended</td><td>10 GB</td><td>10 GB</td><td>12 GB+</td></tr></table>
<p>Java 17 is required for Minecraft 1.20.1. Do not add OptiFine — the pack already ships Embeddium. If your PC struggles with the shader (on by default), turn it off in Video Settings → Emberlens.</p>
<h2>Start here</h2>
<div class="grid">
<div class="card"><h3><a href="/download/">Download</a></h3><p>File sizes, editions and exactly which file to grab.</p></div>
<div class="card"><h3><a href="/install/">How to install</a></h3><p>CurseForge app, Prism and manual import steps.</p></div>
<div class="card"><h3><a href="/server/">Server setup</a></h3><p>Server pack, Java 17, RAM and command blocks.</p></div>
<div class="card"><h3><a href="/quests/">Quests &amp; gameplay guide</a></h3><p>Districts, infection cure, hordes and first-days tips.</p></div>
<div class="card"><h3><a href="/crash-fix/">Crash &amp; not-working fixes</a></h3><p>Crashing on launch or world creation? Start here.</p></div>
<div class="card"><h3><a href="/faq/">FAQ</a></h3><p>Bedrock, Modrinth, 6.0 release, RAM and more.</p></div>
</div>""",
        faq=[("What is DeceasedCraft?", "DeceasedCraft - Urban Zombie Apocalypse is a Minecraft Java modpack by TqLxQuanZ where you loot procedurally generated ruined cities, fight infected hordes, progress through a Create and Immersive Engineering tech tree, and search the radioactive Wasteland for a cure."),
             ("What Minecraft version is DeceasedCraft?", "The current Beta 5.11 line runs on Minecraft 1.20.1 with Forge and Java 17. The older complete release v5.5.5 runs on Minecraft 1.18.2."),
             ("Is DeceasedCraft free?", "Yes. It is a free modpack on CurseForge with over 10.7 million downloads as of 31 Dec 2026. You need a legitimate copy of Minecraft Java Edition.")])

    # ---------- DOWNLOAD ----------
    add("/download/", "DeceasedCraft Download — Latest 5.11.24 for Minecraft 1.20.1",
        "Download DeceasedCraft Beta 5.11.24 (172.1 MB, 1.20.1 Forge) from CurseForge. DH Edition, server pack and older 5.5.5 explained. Checked 31 Dec 2026.",
        hero("Free on CurseForge", "DeceasedCraft Download",
             "The download button gives you the pack zip directly from the official CurseForge CDN — click and the file downloads. The authors ask players not to reupload it anywhere else, so avoid mirror sites.") + """
<p class="meta">Source: official CurseForge page <a href="{CF}" rel="noopener">curseforge.com/minecraft/modpacks/deceasedcraft</a></p><h2>Latest file (checked 31 Dec 2026)</h2>
<table><tr><th>File</th><th>Released</th><th>Size</th><th>Loader</th></tr>
<tr><td><code>DeceasedCraft_Beta_5.11.24.zip</code></td><td>31 Dec 2026</td><td>172.1 MB</td><td>Forge · 1.20.1</td></tr>
<tr><td><code>DeceasedCraft_Beta_DH_Edition_5.11.24.zip</code> (alpha)</td><td>31 Dec 2026</td><td>172.1 MB</td><td>Forge · 1.20.1</td></tr>
<tr><td><code>DeceasedCraft_Beta_5.11.23.zip</code></td><td>24 Dec 2026</td><td>171.2 MB</td><td>Forge · 1.20.1</td></tr>
<tr><td><code>DeceasedCraft_v5.5.5</code> (complete, older)</td><td>12 Jul 2024</td><td>7.2 MB</td><td>Forge · 1.18.2</td></tr></table>
<p>Total downloads across all versions passed <strong>10.7 million</strong> by late December 2026. Always use the latest version for the best experience, as the authors recommend — but remember 5.11 is an open beta: the Abyss district, endgame and final-tier gear are not present yet, although the cure chapter can now be completed and the Wasteland is in. For a complete experience today, the authors point to v5.5.5.</p>
<h2>Which file do I need?</h2>
<ul>
<li><strong>Playing solo or joining a server:</strong> the normal Beta file (or DH Edition if your PC is strong and you want Distant Horizons).</li>
<li><strong>Hosting for friends:</strong> the server pack, found under <em>Additional Files</em> on that version's CurseForge file page — see the <a href="/server/">server guide</a>. Never use the server pack as your game files; it is missing client optimisation mods.</li>
<li><strong>Everyone must match:</strong> client and server need the exact same version and edition.</li>
</ul>
<div class="note"><strong>Stay safe:</strong> there is no Bedrock/phone version and no separate 'mod download' — DeceasedCraft is a full Java Edition modpack. Any site offering an APK or a Bedrock port under this name is not from the authors. See <a href="/bedrock/">DeceasedCraft on Bedrock?</a></div>
<h2>After downloading</h2>
<p>Don't unzip the pack into your mods folder. Install it through a proper launcher so the client configs and key bindings apply correctly — full steps on the <a href="/install/">install page</a>. Allocate at least 7 GB RAM (8 GB recommended, 10 GB for DH Edition).</p>""",
        faq=[("Where do I download DeceasedCraft?", "From the authors' CurseForge page: curseforge.com/minecraft/modpacks/deceasedcraft. The authors ask that the pack not be reuploaded elsewhere, so avoid mirror sites."),
             ("How big is the DeceasedCraft download?", "Beta 5.11.24 is 172.1 MB for Minecraft 1.20.1 Forge (checked 31 Dec 2026). The server pack is about 1.3 GB.")])

    # ---------- INSTALL ----------
    add("/install/", "How to Install DeceasedCraft — CurseForge App, Prism & Manual",
        "Step-by-step DeceasedCraft install guide: CurseForge app, Prism Launcher import, RAM allocation, Java 17 and first-launch settings. Checked 31 Dec 2026.",
        hero("Install guide", "How to Install DeceasedCraft",
             "DeceasedCraft must be installed through a proper launcher — the client configs are necessary for the best experience and to prevent key-binding conflicts. The CurseForge app route takes about five minutes.") + """
<h2>Method 1: CurseForge app (recommended)</h2>
<ol class="steps">
<li>Install the <strong>CurseForge app</strong> and sign in. Make sure Minecraft Java Edition is set up in the app.</li>
<li>Search for <strong>DeceasedCraft - Urban Zombie Apocalypse</strong> by TqLxQuanZ, or open it from the <a href="/curseforge/">CurseForge page</a> and click Install.</li>
<li>Pick the version: <strong>Beta 5.11.24</strong> for the newest content, the <strong>DH Edition</strong> only on a powerful PC, or <strong>v5.5.5</strong> (1.18.2) for a complete playthrough.</li>
<li>Before launching, open the profile settings and allocate <strong>at least 7 GB RAM</strong> (8 GB recommended; 10 GB for DH Edition). Too little RAM is the number-one cause of crashes.</li>
<li>Click Play. First launch takes a while — hundreds of mods load and the city generates. If you don't spawn in a medium/large Suburb Residential district, consider generating a new world, as a tiny starting district hurts gameplay.</li>
</ol>
<h2>Method 2: Prism Launcher / manual import</h2>
<ol class="steps">
<li>Download the pack zip from CurseForge (see <a href="/download/">download page</a>) — do not unzip it.</li>
<li>In Prism Launcher, choose <strong>Add Instance → Import from zip</strong> and select the file. Prism reads the CurseForge manifest and fetches the mods, Forge and configs for you.</li>
<li>Set the instance to <strong>Java 17</strong> and allocate 7–8 GB RAM in instance settings.</li>
<li>Launch once and let it finish loading before changing any settings.</li>
</ol>
<div class="note"><strong>Manual install warning:</strong> dropping the zip's contents into a vanilla <code>.minecraft/mods</code> folder will not work — you would miss the Forge version, configs, scripts and key bindings the pack depends on. Always import through a launcher.</div>
<h2>First-launch checklist</h2>
<ul>
<li><strong>Shader:</strong> enabled by default. If FPS is poor, turn it off in Video Settings → Emberlens.</li>
<li><strong>OptiFine:</strong> do not add it. Embeddium is already included and does many of the same things.</li>
<li><strong>Java:</strong> 1.20.1 needs Java 17. Newer Java versions can break Forge packs — if the game won't start, check this first (see <a href="/crash-fix/">crash fixes</a>).</li>
<li><strong>Multiplayer:</strong> LAN is not advised (poor performance and bugs reported). Host the included server pack instead — <a href="/server/">server guide</a>.</li>
<li><strong>Updating:</strong> install the new version as a fresh profile. 5.10 worlds do not work in 5.11.</li>
</ul>""",
        faq=[("How do I install DeceasedCraft?", "Install the CurseForge app, search for DeceasedCraft - Urban Zombie Apocalypse by TqLxQuanZ, click Install, allocate at least 7 GB RAM, and press Play. Prism Launcher can also import the CurseForge zip directly."),
             ("How much RAM does DeceasedCraft need?", "Minimum 7 GB allocated for singleplayer/client, 8 GB recommended. The DH Edition recommends 10 GB, and a server needs 8 GB minimum, 10 GB or more recommended.")])

    # ---------- SERVER ----------
    add("/server/", "DeceasedCraft Server Setup — Server Pack, RAM & Java 17",
        "Set up a DeceasedCraft server: download the server pack from CurseForge Additional Files, Forge 47.4.10, Java 17, 8-10 GB RAM, enable command blocks.",
        hero("Multiplayer", "DeceasedCraft Server Setup",
             "LAN multiplayer is not advised for DeceasedCraft — the authors report poor performance and bugs and ask you to host the included server pack instead. Here is the full setup.") + """
<h2>What you need</h2>
<table><tr><th>Item</th><th>Requirement</th></tr>
<tr><td>Minecraft / loader</td><td>1.20.1 · Forge 47.4.10 (5.11 line)</td></tr>
<tr><td>Java</td><td>Java 17 (newer Java can break the pack)</td></tr>
<tr><td>RAM</td><td>8 GB minimum · 10 GB+ recommended · 12 GB+ for DH Edition</td></tr>
<tr><td>Server files</td><td><code>DeceasedCraft_Server_Beta_5.11.24.zip</code> (~1.3 GB) under Additional Files</td></tr>
<tr><td>Command blocks</td><td><strong>Must be enabled</strong> — multiblocks and vehicle spawns depend on them</td></tr></table>
<h2>Step by step (self-hosted)</h2>
<ol class="steps">
<li>On CurseForge, open the exact version your players will use, scroll to <strong>Additional Files</strong> and download the server pack. DH Edition players need the server pack with <code>DH_Edition</code> in the name.</li>
<li>Unzip it into an empty folder on an SSD.</li>
<li>Install Forge into that folder with the bundled installer:</li></ol>
<pre><code>java -jar forge-1.20.1-47.4.10-installer.jar --installServer</code></pre>
<ol class="steps" start="4">
<li>Set memory in <code>user_jvm_args.txt</code> (the pack presets <code>-Xmx10G -Xms10G</code>; adjust to what your machine can spare, leaving a couple of GB for the OS).</li>
<li>Start once with <code>run.bat</code> (Windows) or <code>bash run.sh nogui</code> (Linux). It stops and writes <code>eula.txt</code> — set <code>eula=true</code> and start again.</li>
<li>Confirm <code>enable-command-block=true</code> in <code>server.properties</code>, especially on hosted panels.</li>
<li>Forward TCP port <strong>25565</strong> if friends join from outside your network. Wait for <code>Done</code> in the console — first start is slow while the spawn city generates.</li>
</ol>
<h2>Rules that save headaches</h2>
<ul>
<li><strong>Same version for everyone.</strong> Players install the identical client version and edition in the CurseForge app.</li>
<li><strong>Never play from the server pack.</strong> It lacks client optimisation mods.</li>
<li><strong>Updating:</strong> back up the world, install the new server pack into a clean folder, then copy the world in. Unzipping over the old folder leaves stale mod jars behind.</li>
<li><strong>Version jumps:</strong> 5.10 saves are incompatible with 5.11, and v6.0 will not be compatible with 5.11. Plan a fresh world for each line.</li>
<li><strong>Aternos / free hosts:</strong> the pack needs 8 GB+ RAM and command blocks, which most free tiers cannot provide — expect crashes or a server that never finishes starting.</li>
</ul>
<p>Players join with the normal client from the <a href="/download/">download page</a>; if someone crashes joining, check the <a href="/crash-fix/">crash fix page</a> first.</p>""",
        faq=[("How much RAM does a DeceasedCraft server need?", "8 GB minimum, 10 GB or more recommended, and 12 GB or more for the DH Edition, per the authors' CurseForge page."),
             ("Where are the DeceasedCraft server files?", "Under Additional Files on the specific version's CurseForge file page. The 5.11 server pack is about 1.3 GB and includes the Forge 47.4.10 installer."),
             ("Can I play DeceasedCraft on LAN?", "The authors advise against LAN multiplayer due to poor performance and bugs; host the included server pack instead.")])

    # ---------- CURSEFORGE ----------
    add("/curseforge/", "DeceasedCraft on CurseForge — Page, Author & Files",
        "DeceasedCraft - Urban Zombie Apocalypse on CurseForge by TqLxQuanZ: 10.7M downloads, latest Beta 5.11.24, files tab, DH Edition and server pack explained.",
        hero("CurseForge", "DeceasedCraft on CurseForge",
             "CurseForge is where DeceasedCraft lives. The project — 'DeceasedCraft - Urban Zombie Apocalypse' by TqLxQuanZ — passed 10.7 million downloads in December 2026, and every release, edition and server pack is published there.") + """
<h2>Finding the right project</h2>
<p>Search results can surface similarly named uploads. The real project is <strong>DeceasedCraft - Urban Zombie Apocalypse</strong> by <strong>TqLxQuanZ</strong> (project lead), with city building by _C70_, writing/art by AltoOrbita and code by Bawnorton. The button above links directly to it. The team also publishes companion mods such as DCTweaks and DeceasedCraft# — you don't install those separately; they come inside the pack.</p>
<h2>Using the Files tab</h2>
<ul>
<li><strong>Main file</strong> = the client pack you install in the CurseForge app or import into Prism.</li>
<li><strong>DH Edition file</strong> (marked alpha) = same pack plus Distant Horizons. Needs a powerful PC and more RAM.</li>
<li><strong>Additional Files</strong> on a version's page = the server pack for that exact version. See <a href="/server/">server setup</a>.</li>
<li><strong>Older lines:</strong> 5.10.x (1.20.1, ~114 MB) and the complete v5.5.5 (1.18.2, 7.2 MB) remain available if your group is staying on an older world.</li>
</ul>
<h2>Is DeceasedCraft on Modrinth?</h2>
<p>As of 31 Dec 2026 the pack is distributed through CurseForge; there is no Modrinth listing from the authors. Launchers that import CurseForge packs (Prism, for example) still work — see <a href="/install/">install options</a>. Treat any 'Modrinth download' or mirror zip with suspicion, since the authors ask for the pack not to be reuploaded.</p>
<h2>Following development</h2>
<p>The project page links the team's Discord (feedback and suggestions), Patreon (closed betas — v5.12 is in progress there first) and wiki. Phase 3, the v6.0 overhaul, is currently ongoing; the 5.11 open beta is part of it.</p>""",
        faq=[("Who made DeceasedCraft?", "DeceasedCraft - Urban Zombie Apocalypse is led by TqLxQuanZ, with _C70_ building the cities, AltoOrbita on writing and art, and Bawnorton coding."),
             ("Is DeceasedCraft on Modrinth?", "No author listing on Modrinth as of 31 Dec 2026. It is published on CurseForge; launchers like Prism can import the CurseForge pack.")])

    # ---------- VERSIONS ----------
    add("/versions/", "DeceasedCraft Versions — 1.20.1, Beta 5.11, 6.0 & 5.5.5",
        "DeceasedCraft version history: Beta 5.11.24 for 1.20.1 Forge, DH Edition, 5.10 line, complete v5.5.5 for 1.18.2, and what v6.0 changes. Checked 31 Dec 2026.",
        hero("Versions", "DeceasedCraft Versions & 1.20.1",
             "DeceasedCraft has two living lines: the 1.20.1 open beta heading toward the v6.0 overhaul, and the older complete 1.18.2 release. Choosing correctly matters — saves do not carry between lines.") + """
<h2>Current releases (checked 31 Dec 2026)</h2>
<table><tr><th>Version</th><th>Date</th><th>Minecraft</th><th>Size</th><th>Notes</th></tr>
<tr><td>Beta 5.11.24</td><td>31 Dec 2026</td><td>1.20.1 Forge</td><td>172.1 MB</td><td>Latest. DH Edition alpha alongside.</td></tr>
<tr><td>Beta 5.11.23</td><td>24 Dec 2026</td><td>1.20.1 Forge</td><td>171.2 MB</td><td>Patch release; horde/time fixes.</td></tr>
<tr><td>Beta 5.11.22</td><td>16 Dec 2026</td><td>1.20.1 Forge</td><td>171.2 MB</td><td>First public 5.11 file. 5.10 saves incompatible.</td></tr>
<tr><td>Beta 5.10.17</td><td>17 Jul 2026</td><td>1.20.1 Forge</td><td>114.3 MB</td><td>End of the 5.10 beta line.</td></tr>
<tr><td>v5.5.5</td><td>12 Jul 2024</td><td>1.18.2 Forge</td><td>7.2 MB</td><td>Complete experience with an ending.</td></tr></table>
<h2>What is the 5.11 beta?</h2>
<p>v5.11+ is an open beta of the upcoming <strong>v6.0</strong> update — a complete overhaul with new districts, a new weapon playstyle, more guns and new zombies. Important beta notes from the authors:</p>
<ul>
<li>The <strong>Abyss district is not present</strong>, so the endgame and final-tier gear are unavailable. However, the cure chapter can now be completed and the Wasteland is present.</li>
<li><strong>v6.0 won't be compatible with v5.11</strong> due to large worldgen change plans — treat beta worlds as temporary.</li>
<li><strong>v5.12 is in progress</strong> and will be available soon on Patreon (closed beta first).</li>
<li>If you spawn outside a medium/large Suburb Residential district, consider generating a new world.</li>
</ul>
<h2>When is DeceasedCraft 6.0 releasing?</h2>
<p>Phase 3 (v6.0) is ongoing and the team has not published a release date. The 5.11 open beta exists precisely so players can test the overhaul and give feedback on Discord while 5.12 moves through Patreon. Anyone quoting a firm 6.0 date is guessing.</p>
<h2>1.20.1 vs 1.18.2 — which to play?</h2>
<p><strong>1.20.1 (5.11 beta)</strong> for the newest districts, guns, zombies and performance work, accepting an unfinished endgame. <strong>1.18.2 (v5.5.5)</strong> for a complete, finishable run — the authors themselves recommend it if you prefer a complete experience. Both need Java 17; the 1.20.1 line uses Forge 47.4.10. Get either from the <a href="/download/">download page</a>.</p>""",
        faq=[("What version of Minecraft is DeceasedCraft?", "Current Beta 5.11.24 runs on Minecraft 1.20.1 with Forge. The complete older release v5.5.5 runs on Minecraft 1.18.2."),
             ("When does DeceasedCraft 6.0 release?", "No release date has been announced. Phase 3 (v6.0) is ongoing, 5.11 is its open beta, and 5.12 is in progress for Patreon first.")])

    # ---------- QUESTS / GUIDE ----------
    add("/quests/", "DeceasedCraft Guide — Quests, Districts, Infection & Hordes",
        "DeceasedCraft gameplay guide: quest book and NPC quests, five districts, infection cure with golden apples, horde nights, and first-days survival tips.",
        hero("Gameplay guide", "DeceasedCraft Quests & Survival Guide",
             "DeceasedCraft is guided by a quest book, NPC storylines and a city that gets more dangerous the deeper you go. This page covers the systems that decide whether your first week ends in a fortified base or a horde-night respawn.") + """
<h2>The quest book and NPC quests</h2>
<p>Progression is fully customised around exploration and the quest book: a realised quest line and backstory leads from scavenging suburbs toward uncovering the cause of the illness and finding the cure in the radioactive Wasteland. Over 10 custom NPCs each have their own quest and story — complete an NPC's quest and they open up trading, which is often the fastest route to gear your district doesn't drop. Check the quest book whenever you're stuck; it is the pack's built-in wiki, and it marks where beta content ends.</p>
<h2>Districts: temperature is the gate</h2>
<p>The city is divided into five custom districts of increasing difficulty, and the barrier between them is climate: harder districts run hotter or colder, so you need insulated armour before pushing in. You should spawn in <strong>Suburb Residential</strong> — if your starting district is tiny, the authors suggest generating a new world. Loot quality, zombie types (20+ special infected) and building density all climb as you move inward, ending at the Wasteland with its radiation and cure storyline. In the 5.11 beta the Abyss district beyond it does not exist yet.</p>
<h2>Infection and the cure</h2>
<p>Zombie hits can infect you. Infection progresses through stages and ends with you turning — the cure is a <strong>golden apple</strong>. Early on you can't simply craft one, so medical buildings are high-value loot targets and every golden apple is worth hoarding. Hazmat/biohazard-style armour helps prevent infection in the first place, and the late-game story is about producing the cure yourself. Fight at range when you can: 150+ weapons exist precisely so you don't have to trade hits with the infected.</p>
<h2>Horde nights</h2>
<p>A custom horde wave system is based on individual playtime, with difficulty increasing as days progress — in multiplayer, players can trigger hordes on different schedules. Claim a building with few entrances, board it up, keep an escape route, and never be caught looting far from base at nightfall. Beds won't save you from a horde night; preparation will. Guns are loud, so a silent melee option matters when you don't want the whole street visiting.</p>
<h2>Survival systems to watch</h2>
<ul>
<li><strong>Body-part damage &amp; thirst:</strong> health isn't one bar — treat injuries and carry water.</li>
<li><strong>Temperature &amp; seasons:</strong> dress for your district and the season, not just for armour value.</li>
<li><strong>Diet:</strong> eating varied food gains hearts; living on one snack type caps your health.</li>
<li><strong>Skill tree &amp; parkour:</strong> tune your playstyle and use rooftops — the infected are worse at climbing than you.</li>
<li><strong>Tech:</strong> Create + Immersive Engineering automation turns scavenging into industry; vehicles get you between districts alive.</li>
</ul>
<h2>First-days checklist</h2>
<ol class="steps">
<li>Loot nearby houses for a backpack, canteen, food and any weapon.</li>
<li>Pick a defensible building near spawn and make it your base before the first night.</li>
<li>Follow the quest book — it teaches systems in the order you need them.</li>
<li>Bank golden apples and medical loot; don't eat your cure as a snack.</li>
<li>Upgrade armour and insulation before entering hotter/colder districts.</li>
</ol>
<p>New here? Start with the <a href="/install/">install guide</a>, and compare packs on <a href="/vs-cursed-walking/">DeceasedCraft vs Cursed Walking</a>.</p>""",
        faq=[("How do you cure infection in DeceasedCraft?", "Eat a golden apple. Early in the game golden apples are looted from medical buildings rather than crafted, so save them for infection."),
             ("How do quests work in DeceasedCraft?", "A custom quest book guides progression and story, and 10+ NPCs offer their own quests; completing an NPC quest unlocks trading with them.")])

    # ---------- CRASH FIX ----------
    add("/crash-fix/", "DeceasedCraft Crashing or Not Working — Fixes",
        "Fix DeceasedCraft crashing on launch or world creation, not loading, lag and server crashes: RAM allocation, Java 17, shaders, OptiFine and clean reinstalls.",
        hero("Troubleshooting", "DeceasedCraft Crashing / Not Working?",
             "Most DeceasedCraft crashes come from four causes: too little RAM, the wrong Java, added mods like OptiFine, or a stale install. Work through this list in order — it fixes the overwhelming majority of 'crashing on launch' and 'not loading world' reports.") + """
<h2>1. Allocate enough RAM (most common fix)</h2>
<p>The pack needs <strong>7 GB minimum, 8 GB recommended</strong> allocated to the profile (10 GB for DH Edition). In the CurseForge app, open the profile's settings and raise the memory allocation; in Prism, use instance settings. But don't allocate everything your PC has — leave at least 2–4 GB for Windows and other apps, or the whole system will stutter. Crashing during world creation is a classic low-RAM symptom, since city generation is memory-hungry.</p>
<h2>2. Use Java 17</h2>
<p>Minecraft 1.20.1 Forge packs need <strong>Java 17</strong>. Launching with Java 8 fails instantly, and much newer Java versions can break Forge and older mods. The CurseForge app normally manages this for you; in Prism or manual setups, explicitly select a Java 17 runtime for the instance. A server started on the wrong Java shows errors like <code>UnsupportedClassVersionError</code>.</p>
<h2>3. Remove OptiFine and extra mods</h2>
<p>The authors are explicit: <strong>do not use OptiFine</strong> — Embeddium is already included. Randomly added mods are the next biggest crash source (missing dependencies, mixin conflicts). If you added anything, remove it and test on the clean pack first. Also never play from the server pack; it lacks client optimisation mods.</p>
<h2>4. Turn off the shader</h2>
<p>The shader is enabled by default and can crush weaker GPUs. Turn it off in <strong>Video Settings → Emberlens</strong>. If the game launches but runs at slideshow FPS, this plus lowering render distance is the fix — especially on the DH Edition, which the authors warn needs a powerful PC.</p>
<h2>5. Clean reinstall (not loading / keeps crashing)</h2>
<ol class="steps">
<li>Back up your world saves from the profile folder.</li>
<li>Delete the profile and reinstall the pack fresh through the CurseForge app at the version you want.</li>
<li>Re-allocate RAM and launch once before restoring saves.</li>
<li>Remember version lines: 5.10 worlds don't load in 5.11, and a world created in a different version can crash on load.</li>
</ol>
<p>Also note the authors' warning: loading a world, returning to the main menu and loading again can occasionally cause issues — restart the game instead.</p>
<h2>Server crashing</h2>
<ul>
<li>Give the server <strong>8 GB minimum, 10 GB+</strong> (12 GB+ DH) and Java 17 — see <a href="/server/">server setup</a>.</li>
<li>Enable <strong>command blocks</strong>; multiblocks and vehicle spawns depend on them.</li>
<li>Install into a clean folder when updating; unzipping over an old server leaves stale jars that crash startup.</li>
<li>Make sure every player runs the exact same client version and edition — mismatches cause join crashes and disconnects.</li>
<li>Don't copy a client's mods folder to the server; client-only mods crash dedicated servers. Use the server pack.</li>
</ul>
<h2>Still stuck?</h2>
<p>Update to the latest version first (Beta 5.11.24, checked 31 Dec 2026) — patch releases fix crash bugs constantly. Then check the pack wiki and Discord linked from the <a href="/curseforge/">CurseForge page</a>, with your crash report or log ready; 'it crashes' without a log can't be diagnosed.</p>""",
        faq=[("Why does DeceasedCraft crash on launch?", "Usually too little RAM allocated (needs 7 GB minimum, 8 GB recommended), the wrong Java version (use Java 17), or added mods such as OptiFine, which the authors say not to use."),
             ("Why does DeceasedCraft crash when creating a world?", "City generation is memory-hungry, so low RAM allocation is the usual cause. Raise allocation to 8 GB, disable the shader in Video Settings, Emberlens, and try a fresh world.")])

    # ---------- VS ----------
    add("/vs-cursed-walking/", "DeceasedCraft vs Cursed Walking vs Biohazard — Which Zombie Pack?",
        "DeceasedCraft vs Cursed Walking vs Biohazard: Project Genesis compared — world, infection, hordes, progression, RAM and which Minecraft zombie modpack to play.",
        hero("Comparison", "DeceasedCraft vs Cursed Walking",
             "The two big Minecraft zombie apocalypse packs take opposite approaches: DeceasedCraft is a city-bound survival sim with tech progression; Cursed Walking is an open-world zombie adventure built around escalating phases. Here's how to choose.") + """
<table><tr><th></th><th>DeceasedCraft</th><th>Cursed Walking</th></tr>
<tr><td>World</td><td>City only — five districts of ruined urban sprawl</td><td>Normal terrain plus cities, bunkers and labs</td></tr>
<tr><td>Progression</td><td>Districts gated by temperature; cure storyline; Create + Immersive Engineering tech tree</td><td>Zombie phases that strengthen by day; the Depths as endgame</td></tr>
<tr><td>Infection</td><td>Golden apple cure; hazmat protection</td><td>Vaccine/golden apple; infection is a constant pressure</td></tr>
<tr><td>Hordes</td><td>Wave system based on individual playtime, scaling difficulty</td><td>Periodic horde attacks that grow over time</td></tr>
<tr><td>Survival systems</td><td>Thirst, temperature, seasons, diet hearts, body-part damage, skill tree</td><td>Seasons and food diversity, lighter overall</td></tr>
<tr><td>Status</td><td>5.11 open beta of v6.0 (endgame not in yet); complete v5.5.5 on 1.18.2</td><td>Complete release line on 1.20.1</td></tr>
<tr><td>RAM</td><td>7 GB min / 8 GB recommended</td><td>Also a heavy 1.20.1 Forge pack — check its page</td></tr></table>
<h2>Pick DeceasedCraft if…</h2>
<p>You want atmosphere and systems: clearing buildings floor by floor, managing infection, temperature and diet at once, engineering automation, and a quest-driven hunt for the cure. It's the Project Zomboid / 7 Days to Die inspired option, with 150+ weapons, vehicles and NPC trading.</p>
<h2>Pick Cursed Walking if…</h2>
<p>You want the zombies themselves to be the star in a more open world, with phase escalation and a finished endgame today, and fewer simultaneous survival meters to manage.</p>
<h2>What about Biohazard: Project Genesis and RLCraft?</h2>
<p><strong>Biohazard: Project Genesis</strong> is another pandemic-themed apocalypse pack in the same conversation — compare its current version and requirements on its own CurseForge page before committing a world to it. <strong>RLCraft</strong> isn't really a competitor: it's medieval fantasy survival with dragons and dungeons, not a modern zombie apocalypse. If guns, cities and infection are the fantasy, your choice is DeceasedCraft or Cursed Walking.</p>
<p>Ready to try the city? <a href="/download/">Download DeceasedCraft</a> and follow the <a href="/install/">install guide</a>.</p>""",
        faq=[("Is DeceasedCraft or Cursed Walking better?", "DeceasedCraft is a city-only survival sim with temperature-gated districts, tech progression and a cure storyline. Cursed Walking is an open-world pack focused on escalating zombie phases. Choose DeceasedCraft for systems and atmosphere, Cursed Walking for open-world zombie pressure."),
             ("Is DeceasedCraft like RLCraft?", "No. RLCraft is medieval fantasy survival; DeceasedCraft is a modern urban zombie apocalypse with guns, vehicles, infection and city looting.")])

    # ---------- BEDROCK ----------
    add("/bedrock/", "DeceasedCraft Bedrock / Mobile — Is There a Port?",
        "Is DeceasedCraft on Bedrock, MCPE or mobile? No — it is a Minecraft Java Edition Forge modpack. What to play instead and how to avoid fake downloads.",
        hero("Bedrock & mobile", "DeceasedCraft on Bedrock?",
             "Short answer: there is no Bedrock, MCPE, console or phone version of DeceasedCraft. It is a Minecraft Java Edition modpack for PC, built on Forge with hundreds of mods that simply don't exist on Bedrock.") + """
<h2>Why there's no Bedrock port</h2>
<p>DeceasedCraft depends on Java-only systems: The Lost Cities city generation, Create and Immersive Engineering tech, custom questing, infection, temperature and horde systems. Bedrock add-ons cannot replicate that stack, and the authors have not announced a port. The same applies to 'DeceasedCraft APK' downloads — anything using the name on an app store or APK site is not from the authors and is a common malware vector.</p>
<h2>What you need to play</h2>
<ul>
<li>A PC (Windows, macOS or Linux) with <strong>Minecraft Java Edition</strong>.</li>
<li>Enough RAM to allocate <strong>7–8 GB</strong> to the game (so 12 GB+ total system RAM is comfortable).</li>
<li>The free pack from <a href="/curseforge/">CurseForge</a>, installed via the <a href="/install/">CurseForge app or Prism</a>.</li>
</ul>
<h2>If you're on Bedrock</h2>
<p>Look for zombie survival add-ons and maps in the Minecraft Marketplace, understanding they will be a lighter experience than the Java pack. And if you later get access to a PC, your first stop is the <a href="/download/">download page</a> — the pack itself is free; only Minecraft Java Edition costs money.</p>
<div class="note"><strong>Safety:</strong> never download a 'DeceasedCraft Bedrock download' zip or APK from a random site. The authors publish only on CurseForge and ask that the pack not be reuploaded.</div>""",
        faq=[("Is DeceasedCraft on Bedrock?", "No. DeceasedCraft is a Minecraft Java Edition Forge modpack for PC only. There is no Bedrock, MCPE, console or mobile version from the authors."),
             ("Can I play DeceasedCraft on my phone?", "No. It needs Minecraft Java Edition on a computer with 7-8 GB RAM allocated to the game.")])

    # ---------- FAQ ----------
    faqs = [
        ("What is DeceasedCraft?", "An urban zombie apocalypse modpack for Minecraft Java by TqLxQuanZ: loot procedurally generated ruined cities across five districts, fight 20+ special infected and horde waves, climb a Create + Immersive Engineering tech tree, and find the cure in the radioactive Wasteland."),
        ("How do I download and install DeceasedCraft?", "Install the CurseForge app, search DeceasedCraft - Urban Zombie Apocalypse, click Install, allocate at least 7 GB RAM and press Play. Prism Launcher can import the CurseForge zip instead."),
        ("What is the latest DeceasedCraft version?", "Beta 5.11.24, released 31 Dec 2026 for Minecraft 1.20.1 Forge (172.1 MB), checked 31 Dec 2026. It is an open beta of the v6.0 overhaul."),
        ("When is DeceasedCraft 6.0 coming out?", "No date has been announced. Phase 3 (v6.0) is ongoing; 5.11 is the open beta and 5.12 is in progress for Patreon first."),
        ("How much RAM does DeceasedCraft need?", "Singleplayer/client: 7 GB minimum, 8 GB recommended (10 GB for DH Edition). Server: 8 GB minimum, 10 GB+ recommended (12 GB+ DH)."),
        ("Is DeceasedCraft on Bedrock or mobile?", "No. It is Java Edition only, for PC. There is no Bedrock, MCPE or APK version from the authors."),
        ("Is DeceasedCraft on Modrinth?", "No author listing as of 31 Dec 2026. It is published on CurseForge; Prism and similar launchers can import the CurseForge pack."),
        ("Can I play DeceasedCraft with friends?", "Yes — host the server pack from Additional Files on CurseForge. LAN is not advised due to performance and bugs. Everyone needs the same version and edition."),
        ("How do I cure infection?", "Eat a golden apple. Early game, golden apples are looted from medical buildings, so save them."),
        ("Why does DeceasedCraft keep crashing?", "Most often too little RAM, wrong Java (use Java 17), OptiFine or extra mods, or the default shader on a weak GPU. See the crash fix page for the full checklist."),
        ("Is DeceasedCraft finished?", "The 5.11 beta is not: the Abyss district and final-tier gear are missing, though the cure chapter can be completed. For a complete playthrough, play v5.5.5 on Minecraft 1.18.2."),
        ("Does DeceasedCraft have quests?", "Yes — a full quest book and story line, plus 10+ NPCs with their own quests that unlock trading."),
    ]
    add("/faq/", "DeceasedCraft FAQ — Download, RAM, Bedrock, 6.0 & More",
        "DeceasedCraft FAQ: latest version, install, RAM, server, Bedrock, Modrinth, infection cure, crashes and the 6.0 release. Checked 31 Dec 2026.",
        hero("FAQ", "DeceasedCraft FAQ",
             "Quick answers to the questions players ask most, checked 31 Dec 2026 against the authors' CurseForge page.") +
        "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faqs) +
        """<p>Still stuck? The <a href="/quests/">gameplay guide</a>, <a href="/server/">server setup</a> and <a href="/crash-fix/">crash fixes</a> go deeper, and the pack wiki and Discord are linked from <a href="/curseforge/">CurseForge</a>.</p>""",
        faq=faqs)

    # ---------- ABOUT / PRIVACY / CONTACT ----------
    add("/about/", "About This DeceasedCraft Guide",
        "About this independent DeceasedCraft guide: what it covers, how facts are checked against CurseForge, and its non-affiliation with Mojang, Microsoft and the authors.",
        f"""<section class="hero"><p class="kicker">About</p><h1>About This Guide</h1>
<p class="lead">This is an independent fan guide to DeceasedCraft - Urban Zombie Apocalypse, built to answer the questions players actually search for: download, install, server setup, versions, quests and crash fixes.</p>{SKYLINE}</section>
<h2>How facts are checked</h2>
<p>Version numbers, file sizes, RAM requirements and feature claims are checked against the authors' CurseForge page and dated on each page (last check: {CHECKED}). When the pack updates, the numbers here are re-verified rather than guessed. Gameplay advice is general guidance, not a substitute for the in-game quest book or the pack wiki.</p>
<h2>Downloads</h2>
<p>This site hosts no game files. Every download button links to the authors' CurseForge page, respecting their request that the pack not be reuploaded elsewhere.</p>
<h2>Non-affiliation</h2>
<p>Not affiliated with Mojang, Microsoft, CurseForge, or the DeceasedCraft authors (TqLxQuanZ and team). Minecraft is a trademark of Mojang AB. DeceasedCraft belongs to its authors.</p>""")

    add("/privacy/", "Privacy Policy — DeceasedCraft Guide",
        "Privacy policy for this independent DeceasedCraft guide: no accounts, no tracking cookies set by this site, and external links to CurseForge.",
        f"""<section class="hero"><p class="kicker">Privacy</p><h1>Privacy Policy</h1>
<p class="lead">This is a static guide site. It has no accounts, no comments, no forms and sets no tracking cookies of its own.</p>{SKYLINE}</section>
<h2>What is collected</h2>
<p>Nothing is collected by this site directly. The hosting provider may keep standard server logs (IP address, browser type, pages requested) for security and reliability, as almost all web hosts do.</p>
<h2>External links</h2>
<p>Download buttons link to CurseForge, and some pages mention Discord, Patreon and the pack wiki. Those services have their own privacy policies, which apply once you leave this site.</p>
<h2>Changes</h2>
<p>If this policy changes, the updated version will be published on this page. Last updated {CHECKED}.</p>""")

    add("/contact/", "Contact — DeceasedCraft Guide",
        "Contact this independent DeceasedCraft guide, and where to get real support for the modpack: the pack wiki and Discord linked from CurseForge.",
        f"""<section class="hero"><p class="kicker">Contact</p><h1>Contact</h1>
<p class="lead">This is an independent guide, not the modpack team — so the fastest help depends on what you need.</p>{SKYLINE}</section>
<h2>Game support, bugs and suggestions</h2>
<p>For crashes, bugs, balance feedback and feature suggestions, use the channels the authors actually read: the <strong>wiki</strong> and <strong>Discord</strong> linked from the <a href="/curseforge/">CurseForge page</a>. Include your pack version, RAM allocation, Java version and a crash log — reports without logs are hard to act on. Check the <a href="/crash-fix/">crash fix page</a> first; it solves most launch problems.</p>
<h2>Corrections to this guide</h2>
<p>Spotted an out-of-date version number or a wrong requirement? Facts here were last checked {CHECKED} against CurseForge and are re-verified when the pack updates. If something looks stale, compare it with the CurseForge page — that is always the source of truth, and this guide will be corrected on the next check.</p>
<h2>What we can't do</h2>
<p>We can't provide downloads (they live on CurseForge), recover Minecraft or CurseForge accounts, or speak for Mojang, Microsoft or the DeceasedCraft authors.</p>""")

    # ---------- sitemap / robots ----------
    urls = "".join(f"  <url><loc>{BASE}{s}</loc><lastmod>2026-12-31</lastmod></url>\n" for s in PAGES)
    with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n")
    with open(os.path.join(OUT, "robots.txt"), "w") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
    with open(os.path.join(OUT, "google5642ffb323ac9768.html"), "w") as f:
        f.write("google-site-verification: google5642ffb323ac9768.html")
    print(f"Built {len(PAGES)} pages into {OUT}: {', '.join(PAGES)}")

if __name__ == "__main__":
    build()
