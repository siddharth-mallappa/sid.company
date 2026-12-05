"""Builds sid.company: overview homepage + one page per project."""
import os, html
ROOT = "/home/claude/sid.company"
E = html.escape

SITE_TOP = '<header class="top">\n  <div class="who"><a href="/">Siddharth Mallappa</a><br><span class="muted">Founding Marketeer, Designer, Technologist</span></div>\n  <nav aria-label="Contact"><a href="mailto:siddharth07sid@gmail.com">Email</a><a href="https://www.linkedin.com/in/siddharth-mallappa-81184614b/" target="_blank" rel="noopener">LinkedIn</a><a href="https://x.com/Siddhhartth__" target="_blank" rel="noopener">Twitter</a><button class="theme" type="button" aria-label="Switch to dark theme">Dark</button></nav>\n</header>'

import re as _re, html as _html

from PIL import Image as _PILImage
_dim_cache = {}
def _img_dims(src):
    if src in _dim_cache: return _dim_cache[src]
    path = os.path.join(ROOT, src.lstrip("/").split("?")[0])
    d = None
    try:
        if path.endswith(".svg"):
            t = open(path).read(2000)
            m = _re.search(r'viewBox="[\d.\-]+ [\d.\-]+ ([\d.]+) ([\d.]+)"', t)
            if m: d = (round(float(m.group(1))), round(float(m.group(2))))
        else:
            with _PILImage.open(path) as im: d = im.size
    except Exception: d = None
    _dim_cache[src] = d; return d
def with_dims(doc):
    """Give every local <img> its intrinsic width/height so the browser reserves its box before it loads."""
    def rep(m):
        tag = m.group(0)
        if " width=" in tag or " height=" in tag: return tag
        s = _re.search(r'src="(/[^"]+)"', tag)
        d = s and _img_dims(s.group(1))
        if not d: return tag
        return tag[:4] + f' width="{d[0]}" height="{d[1]}"' + tag[4:]
    doc = _re.sub(r"<img\b[^>]*>", rep, doc)
    # work-card shots are sized by the frame (contain), so hand CSS the ratio to size the box before the image loads
    def ratio(m):
        return m.group(0)[:-1] + f' style="--r:{int(m.group(1))/int(m.group(2)):.4f}">'
    return _re.sub(r'(?<=<span class="wfit">)<img width="(\d+)" height="(\d+)"[^>]*>', ratio, doc)
def letterize(doc):
    # Title Case the handwritten labels: capitalise the first letter of each word, keep the rest as written
    def rep(m):
        t = " ".join(w[:1].upper() + w[1:] for w in m.group(1).split(" "))
        return f'<h2 class="label">{t}</h2>'
    return with_dims(_re.sub(r'<h2 class="label">(.*?)</h2>', rep, doc))

def head(title, desc, url, og="https://sid.company/townsquare/og-cover.jpg", extra="", top=None, bare=False):
    body_open = "<body class=\"pcard-page\">\n" if bare else "<body>\n<div class=\"wrap\">\n" + (top or SITE_TOP) + "\n"
    html_cls = ' class="sheet-open sheet-in"' if bare else ''
    return f"""<!DOCTYPE html>
<html lang="en"{html_cls}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:type" content="website">
<meta property="og:image" content="{og}">
<link rel="canonical" href="{url}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<script>try{{var t=localStorage.getItem('theme');if(t)document.documentElement.dataset.theme=t}}catch(e){{}}</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500&family=JetBrains+Mono:wght@400&display=swap" rel="stylesheet">
<link rel="preload" href="/fonts/SidsHandwriting-VF.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/site.css">{extra}
</head>
{body_open}"""

FOOT = '<footer class="foot"><span>© 2026 Siddharth Mallappa</span><a href="mailto:siddharth07sid@gmail.com">siddharth07sid@gmail.com</a></footer>'
TAIL = """<footer class="foot"><span>© 2026 Siddharth Mallappa</span><a href="mailto:siddharth07sid@gmail.com">siddharth07sid@gmail.com</a></footer>
</div>
<script src="/assets/project.js" defer></script>
<script src="/assets/gallery.js" defer></script>
<script src="/assets/player.js" defer></script>
<script src="/assets/peek.js" defer></script>
<script src="/assets/ruler.js" defer></script>
<script src="/assets/wcards.js" defer></script>
<script src="/assets/app.js" defer></script>
<script src="/assets/favicon.js" defer></script>
</body>
</html>
"""

PTAIL = """<script src="/assets/project.js" defer></script>
<script src="/assets/gallery.js" defer></script>
<script src="/assets/player.js" defer></script>
<script src="/assets/peek.js" defer></script>
<script src="/assets/ruler.js" defer></script>
<script src="/assets/wcards.js" defer></script>
<script src="/assets/app.js" defer></script>
<script src="/assets/favicon.js" defer></script>
</body>
</html>
"""

ED_ANIM = '<svg class="ed-anim" viewBox="0 0 160 100" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><g class="guides"><line class="g h" x1="-2" x2="162" y1="21.718" y2="21.718" style="--d:0.00s"/><line class="g h" x1="-2" x2="162" y1="29.082" y2="29.082" style="--d:0.05s"/><line class="g h" x1="-2" x2="162" y1="36.53" y2="36.53" style="--d:0.10s"/><line class="g h" x1="-2" x2="162" y1="43.899" y2="43.899" style="--d:0.15s"/><line class="g h" x1="-2" x2="162" y1="51.381" y2="51.381" style="--d:0.20s"/><line class="g h" x1="-2" x2="162" y1="58.75" y2="58.75" style="--d:0.25s"/><line class="g h" x1="-2" x2="162" y1="66.254" y2="66.254" style="--d:0.30s"/><line class="g v b" y1="-2" y2="102" x1="57.454" x2="57.454" style="--d:0.35s"/><line class="g v b" y1="-2" y2="102" x1="102.562" x2="102.562" style="--d:0.41s"/><line class="g v s" y1="-2" y2="102" x1="61.856" x2="61.856" style="--d:0.47s"/><line class="g v s" y1="-2" y2="102" x1="71.79" x2="71.79" style="--d:0.53s"/><line class="g v s" y1="-2" y2="102" x1="81.725" x2="81.725" style="--d:0.59s"/><path class="dim" d="M106.562 21.718h1.6M107.362 21.718V29.182M106.562 29.182h1.6" style="--d:0.90s"/><text class="dl" x="109.562" y="26.55" style="--d:0.90s">x</text><path class="dim" d="M106.562 36.53h1.6M107.362 36.53V44.045M106.562 44.045h1.6" style="--d:0.98s"/><text class="dl" x="109.562" y="41.39" style="--d:0.98s">x</text><path class="dim" d="M106.562 51.381h1.6M107.362 51.381V58.918M106.562 58.918h1.6" style="--d:1.06s"/><text class="dl" x="109.562" y="56.25" style="--d:1.06s">x</text><path class="dim" d="M61.856 16.918v1.6M61.856 17.718H71.79M71.79 16.918v1.6" style="--d:1.10s"/><text class="dl" x="66.82" y="16.12" text-anchor="middle" style="--d:1.10s">x</text><path class="dim" d="M71.79 16.918v1.6M71.79 17.718H81.725M81.725 16.918v1.6" style="--d:1.18s"/><text class="dl" x="76.76" y="16.12" text-anchor="middle" style="--d:1.18s">x</text></g><g class="build"><path class="hd" d="M57.452 21.722L58.833 21.706" style="--d:1.50s"/><circle class="hp" cx="58.833" cy="21.706" r=".45" style="--d:1.50s"/><path class="hd" d="M61.857 21.718L60.553 21.74" style="--d:1.50s"/><circle class="hp" cx="60.553" cy="21.74" r=".45" style="--d:1.50s"/><path class="hd" d="M61.857 21.718L65.39 21.656" style="--d:1.50s"/><circle class="hp" cx="65.39" cy="21.656" r=".45" style="--d:1.50s"/><path class="hd" d="M68.187 25.735L66.516 22.907" style="--d:1.50s"/><circle class="hp" cx="66.516" cy="22.907" r=".45" style="--d:1.50s"/><path class="hd" d="M68.187 25.735L68.51 26.281" style="--d:1.50s"/><circle class="hp" cx="68.51" cy="26.281" r=".45" style="--d:1.50s"/><path class="hd" d="M69.491 27.512L69.021 27.043" style="--d:1.50s"/><circle class="hp" cx="69.021" cy="27.043" r=".45" style="--d:1.50s"/><path class="hd" d="M69.491 27.512L70.275 28.295" style="--d:1.50s"/><circle class="hp" cx="70.275" cy="28.295" r=".45" style="--d:1.50s"/><path class="hd" d="M72.378 28.991L71.285 28.812" style="--d:1.50s"/><circle class="hp" cx="71.285" cy="28.812" r=".45" style="--d:1.50s"/><path class="hd" d="M72.378 28.991L73.25 29.134" style="--d:1.50s"/><circle class="hp" cx="73.25" cy="29.134" r=".45" style="--d:1.50s"/><path class="hd" d="M75.784 29.081L74.837 29.082" style="--d:1.50s"/><circle class="hp" cx="74.837" cy="29.082" r=".45" style="--d:1.50s"/><path class="hd" d="M102.564 29.081L102.523 31.363" style="--d:1.50s"/><circle class="hp" cx="102.523" cy="31.363" r=".45" style="--d:1.50s"/><path class="hd" d="M102.554 36.012L102.554 33.724" style="--d:1.50s"/><circle class="hp" cx="102.554" cy="33.724" r=".45" style="--d:1.50s"/><path class="hd" d="M78.451 36.527L75.02 36.519" style="--d:1.50s"/><circle class="hp" cx="75.02" cy="36.519" r=".45" style="--d:1.50s"/><path class="hd" d="M72.353 32.49L74.033 35.269" style="--d:1.50s"/><circle class="hp" cx="74.033" cy="35.269" r=".45" style="--d:1.50s"/><path class="hd" d="M72.353 32.49L72.003 31.913" style="--d:1.50s"/><circle class="hp" cx="72.003" cy="31.913" r=".45" style="--d:1.50s"/><path class="hd" d="M71.065 30.741L71.543 31.216" style="--d:1.50s"/><circle class="hp" cx="71.543" cy="31.216" r=".45" style="--d:1.50s"/><path class="hd" d="M71.065 30.741L70.376 30.051" style="--d:1.50s"/><circle class="hp" cx="70.376" cy="30.051" r=".45" style="--d:1.50s"/><path class="hd" d="M68.559 29.344L69.508 29.567" style="--d:1.50s"/><circle class="hp" cx="69.508" cy="29.567" r=".45" style="--d:1.50s"/><path class="hd" d="M68.559 29.344L67.511 29.095" style="--d:1.50s"/><circle class="hp" cx="67.511" cy="29.095" r=".45" style="--d:1.50s"/><path class="hd" d="M64.115 29.178L65.307 29.178" style="--d:1.50s"/><circle class="hp" cx="65.307" cy="29.178" r=".45" style="--d:1.50s"/><path class="hd" d="M57.463 29.184L57.418 26.867" style="--d:1.50s"/><circle class="hp" cx="57.418" cy="26.867" r=".45" style="--d:1.50s"/><path class="hd" d="M57.454 22.082L57.463 24.412" style="--d:1.50s"/><circle class="hp" cx="57.463" cy="24.412" r=".45" style="--d:1.50s"/><path class="hd" d="M71.792 36.541L75.138 36.569" style="--d:1.85s"/><circle class="hp" cx="75.138" cy="36.569" r=".45" style="--d:1.85s"/><path class="hd" d="M77.872 40.492L76.235 37.735" style="--d:1.85s"/><circle class="hp" cx="76.235" cy="37.735" r=".45" style="--d:1.85s"/><path class="hd" d="M77.872 40.492L78.283 41.158" style="--d:1.85s"/><circle class="hp" cx="78.283" cy="41.158" r=".45" style="--d:1.85s"/><path class="hd" d="M79.219 42.344L78.674 41.781" style="--d:1.85s"/><circle class="hp" cx="78.674" cy="41.781" r=".45" style="--d:1.85s"/><path class="hd" d="M79.219 42.344L80.867 44.046" style="--d:1.85s"/><circle class="hp" cx="80.867" cy="44.046" r=".45" style="--d:1.85s"/><path class="hd" d="M84.917 43.9L82.765 43.901" style="--d:1.85s"/><circle class="hp" cx="82.765" cy="43.901" r=".45" style="--d:1.85s"/><path class="hd" d="M87.823 51.374L84.657 51.342" style="--d:1.85s"/><circle class="hp" cx="84.657" cy="51.342" r=".45" style="--d:1.85s"/><path class="hd" d="M82.07 47.294L83.523 49.745" style="--d:1.85s"/><circle class="hp" cx="83.523" cy="49.745" r=".45" style="--d:1.85s"/><path class="hd" d="M82.07 47.294L81.745 46.747" style="--d:1.85s"/><circle class="hp" cx="81.745" cy="46.747" r=".45" style="--d:1.85s"/><path class="hd" d="M80.816 45.587L81.264 46.038" style="--d:1.85s"/><circle class="hp" cx="81.264" cy="46.038" r=".45" style="--d:1.85s"/><path class="hd" d="M80.816 45.587L80.048 44.821" style="--d:1.85s"/><circle class="hp" cx="80.048" cy="44.821" r=".45" style="--d:1.85s"/><path class="hd" d="M77.999 44.112L79.066 44.307" style="--d:1.85s"/><circle class="hp" cx="79.066" cy="44.307" r=".45" style="--d:1.85s"/><path class="hd" d="M77.999 44.112L77.373 44.002" style="--d:1.85s"/><circle class="hp" cx="77.373" cy="44.002" r=".45" style="--d:1.85s"/><path class="hd" d="M75.536 44.037L76.204 44.036" style="--d:1.85s"/><circle class="hp" cx="76.204" cy="44.036" r=".45" style="--d:1.85s"/><path class="hd" d="M57.466 44.045L57.399 41.686" style="--d:1.85s"/><circle class="hp" cx="57.399" cy="41.686" r=".45" style="--d:1.85s"/><path class="hd" d="M57.455 36.619L57.458 39.01" style="--d:1.85s"/><circle class="hp" cx="57.458" cy="39.01" r=".45" style="--d:1.85s"/><path class="hd" d="M81.721 51.406L84.999 51.421" style="--d:2.20s"/><circle class="hp" cx="84.999" cy="51.421" r=".45" style="--d:2.20s"/><path class="hd" d="M87.666 55.428L86.11 52.827" style="--d:2.20s"/><circle class="hp" cx="86.11" cy="52.827" r=".45" style="--d:2.20s"/><path class="hd" d="M87.666 55.428L88.022 56.024" style="--d:2.20s"/><circle class="hp" cx="88.022" cy="56.024" r=".45" style="--d:2.20s"/><path class="hd" d="M88.959 57.205L88.47 56.718" style="--d:2.20s"/><circle class="hp" cx="88.47" cy="56.718" r=".45" style="--d:2.20s"/><path class="hd" d="M88.959 57.205L89.645 57.891" style="--d:2.20s"/><circle class="hp" cx="89.645" cy="57.891" r=".45" style="--d:2.20s"/><path class="hd" d="M91.448 58.611L90.506 58.377" style="--d:2.20s"/><circle class="hp" cx="90.506" cy="58.377" r=".45" style="--d:2.20s"/><path class="hd" d="M91.448 58.611L92.306 58.815" style="--d:2.20s"/><circle class="hp" cx="92.306" cy="58.815" r=".45" style="--d:2.20s"/><path class="hd" d="M95.7 58.75L94.673 58.751" style="--d:2.20s"/><circle class="hp" cx="94.673" cy="58.751" r=".45" style="--d:2.20s"/><path class="hd" d="M99.077 66.26L96.468 66.261" style="--d:2.20s"/><circle class="hp" cx="96.468" cy="66.261" r=".45" style="--d:2.20s"/><path class="hd" d="M92.891 63.843L94.69 66.305" style="--d:2.20s"/><circle class="hp" cx="94.69" cy="66.305" r=".45" style="--d:2.20s"/><path class="hd" d="M92.891 63.843L92.079 62.686" style="--d:2.20s"/><circle class="hp" cx="92.079" cy="62.686" r=".45" style="--d:2.20s"/><path class="hd" d="M90.481 60.375L91.482 61.387" style="--d:2.20s"/><circle class="hp" cx="91.482" cy="61.387" r=".45" style="--d:2.20s"/><path class="hd" d="M90.481 60.375L88.731 58.608" style="--d:2.20s"/><circle class="hp" cx="88.731" cy="58.608" r=".45" style="--d:2.20s"/><path class="hd" d="M84.207 58.904L86.484 58.904" style="--d:2.20s"/><circle class="hp" cx="86.484" cy="58.904" r=".45" style="--d:2.20s"/><path class="hd" d="M78.15 58.908L71.31 58.907" style="--d:2.20s"/><circle class="hp" cx="71.31" cy="58.907" r=".45" style="--d:2.20s"/><path class="hd" d="M57.476 58.924L64.301 58.827" style="--d:2.20s"/><circle class="hp" cx="64.301" cy="58.827" r=".45" style="--d:2.20s"/><path class="hd" d="M57.476 58.924L57.381 56.77" style="--d:2.20s"/><circle class="hp" cx="57.381" cy="56.77" r=".45" style="--d:2.20s"/><path class="hd" d="M57.459 51.885L57.479 54.097" style="--d:2.20s"/><circle class="hp" cx="57.479" cy="54.097" r=".45" style="--d:2.20s"/><path class="ol" pathLength="1" transform="translate(44.160 8.160) scale(1.12)" d="M11.8693 12.4306L11.8683 12.1092C13.1005 12.0948 14.6363 12.125 15.8005 12.105C18.9552 12.0502 19.961 13.1672 21.4529 15.6919C21.7409 16.1796 22.1969 16.8595 22.6173 17.2789C23.3172 17.9779 24.2186 18.4395 25.1946 18.5988C25.9729 18.7266 27.3898 18.6801 28.2356 18.6792L33.3006 18.6745L52.1465 18.6796C52.1098 20.7167 52.1372 22.8252 52.1377 24.8679L52.1372 25.3281L30.617 25.3277C27.5535 25.3207 26.6723 24.2046 25.1722 21.7236C24.86 21.2076 24.4494 20.5857 24.0221 20.1617C23.4071 19.5454 22.6321 19.113 21.7845 18.9142C20.8491 18.6922 18.881 18.766 17.8167 18.7665L11.8774 18.7711C11.8374 16.7025 11.8776 14.5108 11.8693 12.4306Z" style="--d:1.75s"/><path class="ol" pathLength="1" transform="translate(44.160 8.160) scale(1.12)" d="M11.8705 25.4102L11.9001 25.3591C12.0847 25.3266 12.838 25.341 13.0558 25.341L15.5723 25.3424L24.6716 25.3405C27.659 25.3651 28.6381 26.4059 30.0998 28.868C30.4671 29.4629 30.816 30.0184 31.3031 30.5218C32.774 32.0415 34.4687 31.9119 36.3898 31.9105L39.7979 31.9068L52.1361 31.9105L52.1384 38.5332C52.0465 38.6208 50.834 38.5875 50.6195 38.5875L47.7178 38.5873L38.9848 38.5835C36.1584 38.5555 35.1457 37.1295 33.848 34.9413C33.5579 34.4523 33.1287 33.8192 32.7288 33.4166C32.0429 32.7331 31.1657 32.2742 30.2132 32.1C29.6546 32.002 28.6105 32.0317 28.014 32.0331L24.6178 32.0392L11.8805 32.0401C11.8203 29.9338 11.8731 27.5448 11.8705 25.4102Z" style="--d:2.10s"/><path class="ol" pathLength="1" transform="translate(44.160 8.160) scale(1.12)" d="M11.8741 39.04L11.87 38.6145L33.5362 38.6122C36.463 38.6257 37.4555 39.8811 38.8445 42.2032C39.1628 42.7353 39.5621 43.3555 39.9987 43.7905C40.6116 44.4031 41.38 44.8369 42.2211 45.0451C42.9878 45.228 45.1011 45.1702 46.018 45.1697L52.139 45.1702L52.145 51.4422L52.1376 51.8726L49.0334 51.8748C46.7034 51.8763 45.1161 51.9149 43.5098 49.7169C42.7849 48.6839 42.252 47.5239 41.3576 46.6206C39.7953 45.0425 37.7889 45.3069 35.7563 45.3075L30.3483 45.3103C24.2415 45.31 17.9828 45.2384 11.8889 45.3249C11.8046 43.4018 11.8921 41.0153 11.8741 39.04Z" style="--d:2.45s"/><rect class="an" x="56.904" y="21.532" width="1.1" height="1.1" style="--d:1.500s"/><rect class="an" x="61.307" y="21.168" width="1.1" height="1.1" style="--d:1.512s"/><rect class="an" x="67.637" y="25.185" width="1.1" height="1.1" style="--d:1.524s"/><rect class="an" x="68.941" y="26.962" width="1.1" height="1.1" style="--d:1.536s"/><rect class="an" x="71.828" y="28.441" width="1.1" height="1.1" style="--d:1.548s"/><rect class="an" x="75.234" y="28.531" width="1.1" height="1.1" style="--d:1.560s"/><rect class="an" x="80.907" y="28.525" width="1.1" height="1.1" style="--d:1.572s"/><rect class="an" x="102.014" y="28.531" width="1.1" height="1.1" style="--d:1.584s"/><rect class="an" x="102.004" y="35.462" width="1.1" height="1.1" style="--d:1.596s"/><rect class="an" x="77.901" y="35.977" width="1.1" height="1.1" style="--d:1.608s"/><rect class="an" x="71.803" y="31.940" width="1.1" height="1.1" style="--d:1.620s"/><rect class="an" x="70.515" y="30.191" width="1.1" height="1.1" style="--d:1.632s"/><rect class="an" x="68.009" y="28.794" width="1.1" height="1.1" style="--d:1.644s"/><rect class="an" x="63.565" y="28.628" width="1.1" height="1.1" style="--d:1.656s"/><rect class="an" x="56.913" y="28.634" width="1.1" height="1.1" style="--d:1.668s"/><rect class="an" x="56.905" y="36.069" width="1.1" height="1.1" style="--d:1.850s"/><rect class="an" x="58.232" y="35.992" width="1.1" height="1.1" style="--d:1.862s"/><rect class="an" x="61.051" y="35.993" width="1.1" height="1.1" style="--d:1.874s"/><rect class="an" x="71.242" y="35.991" width="1.1" height="1.1" style="--d:1.886s"/><rect class="an" x="77.322" y="39.942" width="1.1" height="1.1" style="--d:1.898s"/><rect class="an" x="78.669" y="41.794" width="1.1" height="1.1" style="--d:1.910s"/><rect class="an" x="84.367" y="43.350" width="1.1" height="1.1" style="--d:1.922s"/><rect class="an" x="88.184" y="43.346" width="1.1" height="1.1" style="--d:1.934s"/><rect class="an" x="102.002" y="43.350" width="1.1" height="1.1" style="--d:1.946s"/><rect class="an" x="102.005" y="50.767" width="1.1" height="1.1" style="--d:1.958s"/><rect class="an" x="100.304" y="50.828" width="1.1" height="1.1" style="--d:1.970s"/><rect class="an" x="97.054" y="50.828" width="1.1" height="1.1" style="--d:1.982s"/><rect class="an" x="87.273" y="50.824" width="1.1" height="1.1" style="--d:1.994s"/><rect class="an" x="81.520" y="46.744" width="1.1" height="1.1" style="--d:2.006s"/><rect class="an" x="80.266" y="45.037" width="1.1" height="1.1" style="--d:2.018s"/><rect class="an" x="77.449" y="43.562" width="1.1" height="1.1" style="--d:2.030s"/><rect class="an" x="74.986" y="43.487" width="1.1" height="1.1" style="--d:2.042s"/><rect class="an" x="71.182" y="43.494" width="1.1" height="1.1" style="--d:2.054s"/><rect class="an" x="56.916" y="43.495" width="1.1" height="1.1" style="--d:2.066s"/><rect class="an" x="56.909" y="51.335" width="1.1" height="1.1" style="--d:2.200s"/><rect class="an" x="81.171" y="50.856" width="1.1" height="1.1" style="--d:2.212s"/><rect class="an" x="87.116" y="54.878" width="1.1" height="1.1" style="--d:2.224s"/><rect class="an" x="88.409" y="56.655" width="1.1" height="1.1" style="--d:2.236s"/><rect class="an" x="90.898" y="58.061" width="1.1" height="1.1" style="--d:2.248s"/><rect class="an" x="95.150" y="58.200" width="1.1" height="1.1" style="--d:2.260s"/><rect class="an" x="102.006" y="58.201" width="1.1" height="1.1" style="--d:2.272s"/><rect class="an" x="102.012" y="65.225" width="1.1" height="1.1" style="--d:2.284s"/><rect class="an" x="98.527" y="65.710" width="1.1" height="1.1" style="--d:2.296s"/><rect class="an" x="92.341" y="63.293" width="1.1" height="1.1" style="--d:2.308s"/><rect class="an" x="89.931" y="59.825" width="1.1" height="1.1" style="--d:2.320s"/><rect class="an" x="83.657" y="58.354" width="1.1" height="1.1" style="--d:2.332s"/><rect class="an" x="77.600" y="58.358" width="1.1" height="1.1" style="--d:2.344s"/><rect class="an" x="56.926" y="58.374" width="1.1" height="1.1" style="--d:2.356s"/></g><g class="fills"><path class="fl f1" transform="translate(44.160 8.160) scale(1.12)" d="M11.8693 12.4306L11.8683 12.1092C13.1005 12.0948 14.6363 12.125 15.8005 12.105C18.9552 12.0502 19.961 13.1672 21.4529 15.6919C21.7409 16.1796 22.1969 16.8595 22.6173 17.2789C23.3172 17.9779 24.2186 18.4395 25.1946 18.5988C25.9729 18.7266 27.3898 18.6801 28.2356 18.6792L33.3006 18.6745L52.1465 18.6796C52.1098 20.7167 52.1372 22.8252 52.1377 24.8679L52.1372 25.3281L30.617 25.3277C27.5535 25.3207 26.6723 24.2046 25.1722 21.7236C24.86 21.2076 24.4494 20.5857 24.0221 20.1617C23.4071 19.5454 22.6321 19.113 21.7845 18.9142C20.8491 18.6922 18.881 18.766 17.8167 18.7665L11.8774 18.7711C11.8374 16.7025 11.8776 14.5108 11.8693 12.4306Z" style="--d:0.00s"/><path class="fl f2" transform="translate(44.160 8.160) scale(1.12)" d="M11.8705 25.4102L11.9001 25.3591C12.0847 25.3266 12.838 25.341 13.0558 25.341L15.5723 25.3424L24.6716 25.3405C27.659 25.3651 28.6381 26.4059 30.0998 28.868C30.4671 29.4629 30.816 30.0184 31.3031 30.5218C32.774 32.0415 34.4687 31.9119 36.3898 31.9105L39.7979 31.9068L52.1361 31.9105L52.1384 38.5332C52.0465 38.6208 50.834 38.5875 50.6195 38.5875L47.7178 38.5873L38.9848 38.5835C36.1584 38.5555 35.1457 37.1295 33.848 34.9413C33.5579 34.4523 33.1287 33.8192 32.7288 33.4166C32.0429 32.7331 31.1657 32.2742 30.2132 32.1C29.6546 32.002 28.6105 32.0317 28.014 32.0331L24.6178 32.0392L11.8805 32.0401C11.8203 29.9338 11.8731 27.5448 11.8705 25.4102Z" style="--d:0.12s"/><path class="fl f3" transform="translate(44.160 8.160) scale(1.12)" d="M11.8741 39.04L11.87 38.6145L33.5362 38.6122C36.463 38.6257 37.4555 39.8811 38.8445 42.2032C39.1628 42.7353 39.5621 43.3555 39.9987 43.7905C40.6116 44.4031 41.38 44.8369 42.2211 45.0451C42.9878 45.228 45.1011 45.1702 46.018 45.1697L52.139 45.1702L52.145 51.4422L52.1376 51.8726L49.0334 51.8748C46.7034 51.8763 45.1161 51.9149 43.5098 49.7169C42.7849 48.6839 42.252 47.5239 41.3576 46.6206C39.7953 45.0425 37.7889 45.3069 35.7563 45.3075L30.3483 45.3103C24.2415 45.31 17.9828 45.2384 11.8889 45.3249C11.8046 43.4018 11.8921 41.0153 11.8741 39.04Z" style="--d:0.24s"/></g><text class="wm" x="80" y="79.25" text-anchor="middle">EasyDocument<tspan>.ai</tspan></text></svg>'

CX_ANIM = '<svg class="cx-anim" viewBox="0 0 160 100" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><defs><filter id="cxgrain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" stitchTiles="stitch"/><feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .5 0"/></filter></defs><g class="echo"><path fill-rule="evenodd" transform="translate(-3.98 -9.98) scale(3.4)" d="M44.8849 32.1863C44.8656 32.5028 44.6379 32.7731 44.3219 32.841C44.3219 32.841 40.4087 33.6863 36.5394 32.0024C32.8516 30.3986 29.8311 28.3353 28.1451 27.3395C26.6432 26.4523 25.2851 26.2401 24.7309 26.2603C24.7137 26.261 24.6964 26.261 24.679 26.2603C24.1247 26.2401 22.7667 26.4521 21.2648 27.3395C19.5793 28.3353 16.5581 30.3986 12.8707 32.0024C9.0009 33.6863 5.08799 32.841 5.08799 32.841C4.77193 32.7731 4.54424 32.5028 4.52495 32.1863C4.50637 31.8931 4.67095 31.6113 4.94913 31.4882C4.94913 31.4882 9.32552 29.5242 14.3986 22.713C17.199 18.9528 19.0896 16.6342 20.5655 15.2523C22.2096 13.7132 23.415 13.2598 24.7049 13.2598C25.9949 13.2598 27.2002 13.7132 28.8443 15.2523C30.3203 16.6342 32.2109 18.9528 35.0113 22.713C40.0846 29.5242 44.4607 31.4882 44.4607 31.4882C44.7387 31.6113 44.9032 31.8931 44.8849 32.1863ZM39.894 31.482C38.138 30.6501 36.0214 29.3296 33.9338 27.2485C31.8041 25.1254 30.1719 23.4428 28.6852 22.2929C27.3258 21.2414 26.1113 20.6514 24.7049 20.6514C23.2988 20.6514 22.0841 21.2414 20.7246 22.2929C19.238 23.4428 17.6055 25.1254 15.476 27.2485C13.3882 29.3296 11.2719 30.6501 9.51558 31.482C10.3973 31.3479 11.3505 31.1057 12.3005 30.6922C15.9202 29.1179 18.8831 27.0868 20.5379 26.1091C22.3539 25.0361 24.0114 24.813 24.7044 24.8315C25.3987 24.813 27.0561 25.0361 28.872 26.1091C30.527 27.0868 33.4894 29.1177 37.1093 30.692L37.1096 30.6922C38.0596 31.1054 39.0123 31.3479 39.894 31.482ZM10.1313 29.5502C11.4805 28.7845 12.9805 27.7175 14.4672 26.2356C16.6495 24.0599 18.3267 22.3398 19.8503 21.1616C21.5013 19.885 22.9975 19.2214 24.7049 19.2214C26.4126 19.2214 27.9088 19.885 29.5596 21.1616C31.0829 22.3398 32.7603 24.0599 34.9427 26.2356C36.4294 27.7177 37.9296 28.7847 39.2788 29.5502C37.6981 28.1459 35.8287 26.2027 33.8652 23.5666C31.1382 19.9052 29.305 17.6412 27.8676 16.2955C26.5981 15.107 25.701 14.6888 24.7049 14.6888C23.7089 14.6888 22.8117 15.107 21.5423 16.2955C20.1049 17.6412 18.2715 19.9052 15.5446 23.5666C13.5814 26.2025 11.712 28.1457 10.1313 29.5502Z"/></g><rect class="grain" x="0" y="0" width="160" height="100" filter="url(#cxgrain)"/><line class="g v" x1="62" x2="62" y1="-2" y2="102" style="--d:0s"/><line class="g v" x1="98" x2="98" y1="-2" y2="102" style="--d:.08s"/><line class="g h" y1="32" y2="32" x1="-2" x2="162" style="--d:.16s"/><line class="g h" y1="68" y2="68" x1="-2" x2="162" style="--d:.24s"/><rect class="sq" x="62" y="32" width="36" height="36"/><g class="pulse"><circle cx="80" cy="55.96" r="6"/></g><g class="spark"><path transform="translate(60.734 30.734) scale(0.78)" d="M25.1236 28.8313C25.1236 28.8313 25.87 31.0535 28.231 31.9297C28.4032 31.9935 28.5176 32.1579 28.5176 32.3415C28.5176 32.5251 28.4032 32.6895 28.231 32.7533C26.9078 33.2444 26.0925 34.1597 25.6293 34.8711C25.2689 35.4241 25.1236 35.8517 25.1236 35.8517C25.0638 36.0312 24.8959 36.1522 24.7068 36.1522C24.5177 36.1522 24.3498 36.0312 24.29 35.8517C24.29 35.8517 23.5436 33.6295 21.1828 32.7533C21.0104 32.6895 20.8961 32.5251 20.8961 32.3415C20.8961 32.1579 21.0104 31.9935 21.1828 31.9297C23.5436 31.0535 24.29 28.8313 24.29 28.8313C24.3498 28.6518 24.5177 28.5308 24.7068 28.5308C24.8959 28.5308 25.0638 28.6518 25.1236 28.8313Z"/></g><path class="ol" pathLength="1" transform="translate(60.734 30.734) scale(0.78)" d="M44.8849 32.1863C44.8656 32.5028 44.6379 32.7731 44.3219 32.841C44.3219 32.841 40.4087 33.6863 36.5394 32.0024C32.8516 30.3986 29.8311 28.3353 28.1451 27.3395C26.6432 26.4523 25.2851 26.2401 24.7309 26.2603C24.7137 26.261 24.6964 26.261 24.679 26.2603C24.1247 26.2401 22.7667 26.4521 21.2648 27.3395C19.5793 28.3353 16.5581 30.3986 12.8707 32.0024C9.0009 33.6863 5.08799 32.841 5.08799 32.841C4.77193 32.7731 4.54424 32.5028 4.52495 32.1863C4.50637 31.8931 4.67095 31.6113 4.94913 31.4882C4.94913 31.4882 9.32552 29.5242 14.3986 22.713C17.199 18.9528 19.0896 16.6342 20.5655 15.2523C22.2096 13.7132 23.415 13.2598 24.7049 13.2598C25.9949 13.2598 27.2002 13.7132 28.8443 15.2523C30.3203 16.6342 32.2109 18.9528 35.0113 22.713C40.0846 29.5242 44.4607 31.4882 44.4607 31.4882C44.7387 31.6113 44.9032 31.8931 44.8849 32.1863ZM39.894 31.482C38.138 30.6501 36.0214 29.3296 33.9338 27.2485C31.8041 25.1254 30.1719 23.4428 28.6852 22.2929C27.3258 21.2414 26.1113 20.6514 24.7049 20.6514C23.2988 20.6514 22.0841 21.2414 20.7246 22.2929C19.238 23.4428 17.6055 25.1254 15.476 27.2485C13.3882 29.3296 11.2719 30.6501 9.51558 31.482C10.3973 31.3479 11.3505 31.1057 12.3005 30.6922C15.9202 29.1179 18.8831 27.0868 20.5379 26.1091C22.3539 25.0361 24.0114 24.813 24.7044 24.8315C25.3987 24.813 27.0561 25.0361 28.872 26.1091C30.527 27.0868 33.4894 29.1177 37.1093 30.692L37.1096 30.6922C38.0596 31.1054 39.0123 31.3479 39.894 31.482ZM10.1313 29.5502C11.4805 28.7845 12.9805 27.7175 14.4672 26.2356C16.6495 24.0599 18.3267 22.3398 19.8503 21.1616C21.5013 19.885 22.9975 19.2214 24.7049 19.2214C26.4126 19.2214 27.9088 19.885 29.5596 21.1616C31.0829 22.3398 32.7603 24.0599 34.9427 26.2356C36.4294 27.7177 37.9296 28.7847 39.2788 29.5502C37.6981 28.1459 35.8287 26.2027 33.8652 23.5666C31.1382 19.9052 29.305 17.6412 27.8676 16.2955C26.5981 15.107 25.701 14.6888 24.7049 14.6888C23.7089 14.6888 22.8117 15.107 21.5423 16.2955C20.1049 17.6412 18.2715 19.9052 15.5446 23.5666C13.5814 26.2025 11.712 28.1457 10.1313 29.5502Z"/><path class="fl" fill-rule="evenodd" transform="translate(60.734 30.734) scale(0.78)" d="M44.8849 32.1863C44.8656 32.5028 44.6379 32.7731 44.3219 32.841C44.3219 32.841 40.4087 33.6863 36.5394 32.0024C32.8516 30.3986 29.8311 28.3353 28.1451 27.3395C26.6432 26.4523 25.2851 26.2401 24.7309 26.2603C24.7137 26.261 24.6964 26.261 24.679 26.2603C24.1247 26.2401 22.7667 26.4521 21.2648 27.3395C19.5793 28.3353 16.5581 30.3986 12.8707 32.0024C9.0009 33.6863 5.08799 32.841 5.08799 32.841C4.77193 32.7731 4.54424 32.5028 4.52495 32.1863C4.50637 31.8931 4.67095 31.6113 4.94913 31.4882C4.94913 31.4882 9.32552 29.5242 14.3986 22.713C17.199 18.9528 19.0896 16.6342 20.5655 15.2523C22.2096 13.7132 23.415 13.2598 24.7049 13.2598C25.9949 13.2598 27.2002 13.7132 28.8443 15.2523C30.3203 16.6342 32.2109 18.9528 35.0113 22.713C40.0846 29.5242 44.4607 31.4882 44.4607 31.4882C44.7387 31.6113 44.9032 31.8931 44.8849 32.1863ZM39.894 31.482C38.138 30.6501 36.0214 29.3296 33.9338 27.2485C31.8041 25.1254 30.1719 23.4428 28.6852 22.2929C27.3258 21.2414 26.1113 20.6514 24.7049 20.6514C23.2988 20.6514 22.0841 21.2414 20.7246 22.2929C19.238 23.4428 17.6055 25.1254 15.476 27.2485C13.3882 29.3296 11.2719 30.6501 9.51558 31.482C10.3973 31.3479 11.3505 31.1057 12.3005 30.6922C15.9202 29.1179 18.8831 27.0868 20.5379 26.1091C22.3539 25.0361 24.0114 24.813 24.7044 24.8315C25.3987 24.813 27.0561 25.0361 28.872 26.1091C30.527 27.0868 33.4894 29.1177 37.1093 30.692L37.1096 30.6922C38.0596 31.1054 39.0123 31.3479 39.894 31.482ZM10.1313 29.5502C11.4805 28.7845 12.9805 27.7175 14.4672 26.2356C16.6495 24.0599 18.3267 22.3398 19.8503 21.1616C21.5013 19.885 22.9975 19.2214 24.7049 19.2214C26.4126 19.2214 27.9088 19.885 29.5596 21.1616C31.0829 22.3398 32.7603 24.0599 34.9427 26.2356C36.4294 27.7177 37.9296 28.7847 39.2788 29.5502C37.6981 28.1459 35.8287 26.2027 33.8652 23.5666C31.1382 19.9052 29.305 17.6412 27.8676 16.2955C26.5981 15.107 25.701 14.6888 24.7049 14.6888C23.7089 14.6888 22.8117 15.107 21.5423 16.2955C20.1049 17.6412 18.2715 19.9052 15.5446 23.5666C13.5814 26.2025 11.712 28.1457 10.1313 29.5502Z"/><path class="ld" pathLength="1" d="M80 39.6V22.2H86"/><path class="ld" pathLength="1" d="M80 60.6V78.2H86" style="--d:.12s"/><g class="lb"><rect x="86" y="19.5" width="13.2" height="5.4"/><text x="87.5" y="23.35">ACTION</text></g><g class="lb" style="--d:.12s"><rect x="86" y="75.5" width="35.6" height="5.4"/><text x="87.5" y="79.35">EPICENTER OF THOUGHT</text></g></svg>'

def cover(p):
    c = p["cover"]
    if c["kind"] == "image":
        return f'<div class="frame"><img class="fill" src="{c.get("thumb", c["src"])}" alt="{E(c["alt"])}" loading="lazy"></div>'
    if c["kind"] == "edanim":
        return '<div class="frame ed">' + ED_ANIM + '</div>'
    if c["kind"] == "cxanim":
        return '<div class="frame cx">' + CX_ANIM + '</div>'
    if c["kind"] == "logos":
        return '<div class="frame"><div class="logos">' + "".join(f'<img src="{s}" alt="{E(a)}" title="{E(a)}" loading="lazy">' for s, a in c["logos"]) + "</div></div>"
    return f'<div class="frame" style="background:{c["bg"]}"><img class="mark" src="{p["logo"]}" alt="" aria-hidden="true"></div>'

PROJECTS = [
  dict(slug="cogitx", work='Positioning, brand, website, comms and sales enablement', name="CogitX AI", role="Founding Member", years="2024 – present",
       logo="/logos/cogitx.svg", cover=dict(kind="cxanim", bg="#1F1F28"),
       summary="First marketer and founding member. I own marketing end to end, and repositioned the company three times in a year as the product found its market.",
       overview=["I joined CogitX AI as a founding member and its first marketer."],
       tabs=[
         dict(id="branding", label="Branding", line="The CogitX AI brand.", cover=dict(kind="cxanim")),
         dict(id="positioning", label="Positioning",
              line="Repositioned three times in a year as the product found its market.",
              html="<p>Each time I rewrote the narrative, the website and the sales material, so the story kept up with the product.</p>"),
         dict(id="product-marketing", label="Product marketing", line="Interactive product stories for each CogitX product, and the film that ties them together.",
              thumb_video="/work-media/cogitx/analyst-intro", thumb="/work-media/cogitx/analyst-intro-poster-sm.webp", raw='<div class="pm-piece"><h3>Enterprise Data Analyst</h3><p>From the question that takes days to answer to the answer in plain English.</p><div class="media"><div class="sp" data-player tabindex="0" role="region" aria-roledescription="slideshow" aria-label="CogitX Enterprise Data Analyst"><div class="sp-stage" style="--glow:#58208C"><div class="sp-item on"><video poster="/work-media/cogitx/analyst-intro-poster.webp" muted playsinline preload="auto" aria-label="CogitX Enterprise Data Analyst intro"><source src="/work-media/cogitx/analyst-intro.webm" type="video/webm"><source src="/work-media/cogitx/analyst-intro.mp4" type="video/mp4"></video></div><button class="sp-item" type="button" tabindex="-1" aria-hidden="true"><img src="/work-media/cogitx/analyst-s3.webp" alt="Ask in plain English: why are sales going down in the North?" loading="lazy"></button><button class="sp-item" type="button" tabindex="-1" aria-hidden="true"><img src="/work-media/cogitx/analyst-s4.webp" alt="The answer, with the chart and suggested follow-ups" loading="lazy"></button><button class="sp-item" type="button" tabindex="-1" aria-hidden="true"><img src="/work-media/cogitx/analyst-s5.webp" alt="Key features" loading="lazy"></button><button class="sp-item" type="button" tabindex="-1" aria-hidden="true"><img src="/work-media/cogitx/analyst-s6.webp" alt="FAQs" loading="lazy"></button><button class="sp-expand" type="button" aria-label="View full screen"></button></div><div class="sp-bar"><button class="sp-prev" type="button" aria-label="Previous">←</button><div class="sp-prog"><button type="button" aria-label="Go to the intro"><i></i></button><button type="button" aria-label="Go to slide 2"><i></i></button><button type="button" aria-label="Go to slide 3"><i></i></button><button type="button" aria-label="Go to slide 4"><i></i></button><button type="button" aria-label="Go to slide 5"><i></i></button></div><button class="sp-next" type="button" aria-label="Next">→</button></div></div></div><p class="note"><a class="u" href="https://analyst.cogitx.ai/" target="_blank" rel="noopener">See the interactive version ↗</a></p></div><div class="pm-piece"><h3>SuperMail</h3><p>An inbox that reads, drafts and acts: support emails answered with full customer context.</p><div class="media"><div class="sp" data-player tabindex="0" role="region" aria-roledescription="slideshow" aria-label="CogitX SuperMail"><div class="sp-stage" style="--glow:#0E5C78"><div class="sp-item on"><video poster="/work-media/cogitx/supermail-intro-poster.webp" muted playsinline preload="auto" aria-label="CogitX SuperMail intro"><source src="/work-media/cogitx/supermail-intro.webm" type="video/webm"><source src="/work-media/cogitx/supermail-intro.mp4" type="video/mp4"></video></div><button class="sp-item" type="button" tabindex="-1" aria-hidden="true"><img src="/work-media/cogitx/supermail-s1.webp" alt="Support teams spend 40% of their time searching for information" loading="lazy"></button><button class="sp-item" type="button" tabindex="-1" aria-hidden="true"><img src="/work-media/cogitx/supermail-s2.webp" alt="Introducing SuperMail: receive, analyze and respond" loading="lazy"></button><button class="sp-item" type="button" tabindex="-1" aria-hidden="true"><img src="/work-media/cogitx/supermail-s3.webp" alt="Ready responses with complete customer context" loading="lazy"></button><button class="sp-item" type="button" tabindex="-1" aria-hidden="true"><img src="/work-media/cogitx/supermail-s4.webp" alt="Key features" loading="lazy"></button><button class="sp-item" type="button" tabindex="-1" aria-hidden="true"><img src="/work-media/cogitx/supermail-s5.webp" alt="FAQs" loading="lazy"></button><button class="sp-item" type="button" tabindex="-1" aria-hidden="true"><img src="/work-media/cogitx/supermail-s6.webp" alt="From inbox to action, with the right tools" loading="lazy"></button><button class="sp-expand" type="button" aria-label="View full screen"></button></div><div class="sp-bar"><button class="sp-prev" type="button" aria-label="Previous">←</button><div class="sp-prog"><button type="button" aria-label="Go to the intro"><i></i></button><button type="button" aria-label="Go to slide 2"><i></i></button><button type="button" aria-label="Go to slide 3"><i></i></button><button type="button" aria-label="Go to slide 4"><i></i></button><button type="button" aria-label="Go to slide 5"><i></i></button><button type="button" aria-label="Go to slide 6"><i></i></button><button type="button" aria-label="Go to slide 7"><i></i></button></div><button class="sp-next" type="button" aria-label="Next">→</button></div></div></div><p class="note"><a class="u" href="https://product.cogitx.ai/supermail" target="_blank" rel="noopener">See the interactive version ↗</a></p></div><div class="pm-piece"><h3>The Operating Layer for Enterprise AI</h3><p>One platform. Every workflow.</p><div class="media"><figure class="stage-v ol"><video class="loop" poster="/work-media/cogitx/operating-layer-poster.webp" autoplay muted loop playsinline preload="metadata" aria-label="The Operating Layer for Enterprise AI"><source src="/work-media/cogitx/operating-layer.webm" type="video/webm"><source src="/work-media/cogitx/operating-layer.mp4" type="video/mp4"></video></figure></div></div><script src="/assets/player.js" defer></script>'),
         dict(id="social", label="Social media", line="CogitX AI’s social channels."),
         dict(id="events", label="Events", line="CogitX AI’s events."),
         dict(id="pr", label="PR", line="Picked up by 15 news outlets across 5 countries: the US, UK, Italy, Hong Kong and India.",
              raw='<div class="media"><figure class="pr-thumb"><img src="/work-media/cogitx-ellgass.webp" width="800" height="450" alt="CogitX AI appoints Michael Ellgass as President, Retail"><figcaption class="ticker" aria-label="Outlets that ran the story"><div class="tk"><a href="https://www.businesswire.com/news/home/20260917340094/en/" target="_blank" rel="noopener">Business Wire</a><a href="https://finance.yahoo.com/technology/ai/articles/cogitx-ai-appoints-michael-ellgass-133000585.html" target="_blank" rel="noopener">Yahoo Finance</a><a href="https://www.newsbreak.com/the-associated-press-510077/4891724414817-cogitx-ai-appoints-michael-ellgass-as-president-retail" target="_blank" rel="noopener">NewsBreak</a><a href="https://www.citybiz.co/article/905380/cogitx-ai-names-michael-ellgass-president-of-retail/" target="_blank" rel="noopener">Citybiz</a><a href="https://salestechstar.com/scheduling-appointment-setting/cogitx-ai-appoints-michael-ellgass-as-president-retail/" target="_blank" rel="noopener">SalesTechStar</a><a href="https://www.cityam.com/?p=2458626" target="_blank" rel="noopener">City AM</a><a href="https://www.01net.it/cogitx-ai-appoints-michael-ellgass-as-president-retail/" target="_blank" rel="noopener">01net</a><a href="https://www.bastillepost.com/global/article/6166182-cogitx-ai-appoints-michael-ellgass-as-president-retail" target="_blank" rel="noopener">Bastille Post</a><a href="https://www.business-standard.com/content/press-releases-ani/cogitx-ai-appoints-michael-ellgass-as-president-retail-126091800407_1.html" target="_blank" rel="noopener">Business Standard</a><a href="https://www.tribuneindia.com/news/business/cogitx-ai-appoints-michael-ellgass-as-president-retail" target="_blank" rel="noopener">The Tribune</a><a href="https://m.thewire.in/article/ptiprnews/cogitx-ai-appoints-michael-ellgass-as-president-retail" target="_blank" rel="noopener">The Wire</a><a href="https://www.uniindia.com/business-wire-india/cogitx-ai-appoints-michael-ellgass-as-president-retail-101770/183556" target="_blank" rel="noopener">UNI India</a><a href="https://www.latestly.com/agency-news/business-news-cogitx-ai-appoints-michael-ellgass-as-president-retail-7609620.html" target="_blank" rel="noopener">LatestLY</a><a href="https://www.martech360.com/news/cxo-moves/cogitx-ai-appoints-michael-ellgass-as-president-retail" target="_blank" rel="noopener">MarTech360</a><a href="https://startupsuccessstories.in/cogitx-ai-appoints-michael-ellgass-as-president-retail/" target="_blank" rel="noopener">Startup Success Stories</a><span aria-hidden="true" class="dup"><a href="https://www.businesswire.com/news/home/20260917340094/en/" target="_blank" rel="noopener">Business Wire</a><a href="https://finance.yahoo.com/technology/ai/articles/cogitx-ai-appoints-michael-ellgass-133000585.html" target="_blank" rel="noopener">Yahoo Finance</a><a href="https://www.newsbreak.com/the-associated-press-510077/4891724414817-cogitx-ai-appoints-michael-ellgass-as-president-retail" target="_blank" rel="noopener">NewsBreak</a><a href="https://www.citybiz.co/article/905380/cogitx-ai-names-michael-ellgass-president-of-retail/" target="_blank" rel="noopener">Citybiz</a><a href="https://salestechstar.com/scheduling-appointment-setting/cogitx-ai-appoints-michael-ellgass-as-president-retail/" target="_blank" rel="noopener">SalesTechStar</a><a href="https://www.cityam.com/?p=2458626" target="_blank" rel="noopener">City AM</a><a href="https://www.01net.it/cogitx-ai-appoints-michael-ellgass-as-president-retail/" target="_blank" rel="noopener">01net</a><a href="https://www.bastillepost.com/global/article/6166182-cogitx-ai-appoints-michael-ellgass-as-president-retail" target="_blank" rel="noopener">Bastille Post</a><a href="https://www.business-standard.com/content/press-releases-ani/cogitx-ai-appoints-michael-ellgass-as-president-retail-126091800407_1.html" target="_blank" rel="noopener">Business Standard</a><a href="https://www.tribuneindia.com/news/business/cogitx-ai-appoints-michael-ellgass-as-president-retail" target="_blank" rel="noopener">The Tribune</a><a href="https://m.thewire.in/article/ptiprnews/cogitx-ai-appoints-michael-ellgass-as-president-retail" target="_blank" rel="noopener">The Wire</a><a href="https://www.uniindia.com/business-wire-india/cogitx-ai-appoints-michael-ellgass-as-president-retail-101770/183556" target="_blank" rel="noopener">UNI India</a><a href="https://www.latestly.com/agency-news/business-news-cogitx-ai-appoints-michael-ellgass-as-president-retail-7609620.html" target="_blank" rel="noopener">LatestLY</a><a href="https://www.martech360.com/news/cxo-moves/cogitx-ai-appoints-michael-ellgass-as-president-retail" target="_blank" rel="noopener">MarTech360</a><a href="https://startupsuccessstories.in/cogitx-ai-appoints-michael-ellgass-as-president-retail/" target="_blank" rel="noopener">Startup Success Stories</a></span></div></figcaption></figure></div>'),
         dict(id="comms", label="Comms", line="CogitX Arcade was our internal hackathon: a way to crowdsource what the whole team could build on our own platform. One of the projects that came out of it went on to become one of our core products.",
              thumb="/work-media/cogitx/arcade-stores-poster.webp", raw='<div class="media"><figure class="snip"><video class="loop" poster="/work-media/cogitx/arcade-stores-poster.webp" autoplay muted loop playsinline preload="metadata" aria-label="The Stores: ten categories, each drawn in animated type"><source src="/work-media/cogitx/arcade-stores.webm" type="video/webm"><source src="/work-media/cogitx/arcade-stores.mp4" type="video/mp4"></video><figcaption>The Stores: teams claim a category and build its AI shopping experience.</figcaption></figure></div><div class="media"><figure class="snip"><img class="shot" src="/work-media/cogitx/arcade-last.webp" alt="What is an arcade? A covered walkway lined with stores, beneath a series of arches." loading="lazy"><figcaption>Why “Arcade”: a gathering of stores under one roof.</figcaption></figure></div><p class="note"><a class="u" href="https://cogitx-arcade.netlify.app/" target="_blank" rel="noopener">Visit the Arcade ↗</a></p>'),
       ],
       role_html="<p>I own marketing end to end:</p><ul><li>Positioning and brand</li><li>The website and SEO</li><li>Social and events</li><li>Internal and external comms</li><li>Sales enablement</li><li>A share of the product design</li></ul>",
       takeaways=None,
       credits=None),
  dict(slug="easydocument", work='Branding, positioning and website', name="EasyDocument AI", role="Founding Marketeer", years=None,
       logo="/logos/easydocument.svg", cover=dict(kind="edanim"),
       summary="Strong technology, complicated offering. I gave it one brand, three clear products, and a wedge that opens the account.",
       overview=["EasyDocument AI turns scattered paperwork into structured, usable data. The technology was strong; the offering was complicated. I joined as founding marketeer to make it simple to understand and simple to buy."],
       role_html="",
       tabs=[
         dict(id="branding", label="Branding",
              line="One brand for every product: a flow mark of three lines, the moment scattered paperwork becomes structured data.",
              cover=dict(kind="edanim"),
              gallery=[("/work-media/easydocument/cover.webp", "Brand guidelines cover"),
                       ("/work-media/easydocument/story.webp", "Brand story, mission and vision"),
                       ("/work-media/easydocument/flow-mark.webp", "The flow mark: how the logo is constructed"),
                       ("/work-media/easydocument/logo-colour.webp", "The logo on colour, with the construction grid"),
                       ("/work-media/easydocument/palette.webp", "Colour: Electric Blue, Midnight Navy and Vivid Indigo"),
                       ("/work-media/easydocument/typography.webp", "Typography: Helvetica Neue"),
                       ("/work-media/easydocument/pattern.webp", "Brand patterns: the wave edge and wave tile"),
                       ("/work-media/easydocument/app-icon.webp", "Digital: favicon, app icon and social"),
                       ("/work-media/easydocument/business-card.webp", "Stationery: business cards"),
                       ("/work-media/easydocument/tshirt.webp", "Merchandise"),
                       ("/work-media/easydocument/billboard.webp", "Out of home: scattered paperwork into structured data")]),
         dict(id="positioning", label="Positioning",
              line="One brand, three clear products, and a wedge that opens the account.",
              html="<p>I restructured the offering into three products: <strong>AI Contracts</strong>, <strong>AI FinOps</strong> and <strong>AI EXIM</strong>.</p><p>EasyContracts became the wedge: the simplest product for a buyer to say yes to, and the one that opens the account for the rest.</p><ul><li>Market research</li><li>Positioning</li><li>Pricing and packaging</li><li>Pitch decks and product videos for the first sales conversations</li></ul>"),
         dict(id="website", label="Website",
              line="Painful document work, made easy: the site that carries the story.",
              image=("/work-media/easydocument/website.webp", "The EasyDocument.ai website")),
       ],
       takeaways=None, credits=None),
  dict(slug="gmi", work='Positioning, storytelling and product', name="Great Manager Institute", role="Freelance", years=None,
       logo="/logos/gmi.webp", cover=dict(kind="image", src="/work-media/gmi/cover.webp", thumb="/work-media/gmi/cover-sm.webp", alt="The GMI analytics dashboard on a laptop"),
       og="https://sid.company/work-media/gmi/og.jpg", natural=True,
       gallery=[("/work-media/gmi/cover.webp", "The GMI analytics dashboard on a laptop"),("/work-media/gmi/one-metric.gif", "One metric that matters the most, then how managers are distributed, then the individual cohorts"),("/work-media/gmi/information-design.webp", "Information design: every block answers one question"),("/work-media/gmi/wireframes.webp", "Wireframes: from the score to its distribution to the people behind it"),("/work-media/gmi/cockpit.webp", "The cockpit: every headline score on one screen"),("/work-media/gmi/mes-explorer.webp", "Managerial Effectiveness Score explorer"),("/work-media/gmi/culture-explorer.webp", "Cultural score explorer"),("/work-media/gmi/retention-explorer.webp", "Manager retention explorer"),("/work-media/gmi/star-performers.webp", "Focus view: star performers by level and region")],
       summary="An analytics platform that shows companies how effective their managers are, and what to do about it.",
       overview=["Great Manager Institute measures how effective managers are. Its analytics platform turns survey data into a single Managerial Effectiveness Score, benchmarked against the industry, and connects it to culture, retention, engagement, mentorship and leadership.",
                 "The challenge was to make a dense dataset readable for the people who act on it: a leadership team that needs the headline in one screen, and HR teams that need to dig into why."],
       role_html="<ul><li>Positioning: segmentation, pricing and go-to-market strategy</li><li>Storytelling: the walkthrough that takes a buyer from the headline score to the leadership pipeline</li><li>Product: shaping the platform and its screens, from the cockpit to the explorers</li></ul>",
       how=[("The cockpit","One screen with the scores that matter: the Managerial Effectiveness Score against the industry benchmark, culture, manager retention, engagement, mentorship and leadership. AI-written insights sit on top, like retention boosts and recurring sentiments."),
            ("The explorers","Click any score to go deeper. The MES, culture and manager-retention explorers break each number down and compare it with the last survey."),
            ("Focus views","Slice by group, such as Star Performers, and see which drivers set them apart: balanced work, respect, care for the individual."),
            ("Leadership pipeline","Find high-potential and ready talent for open positions, the training needs they share, and the skills each candidate still needs to build.")],
       takeaways=None, credits=None),
  dict(slug="freelance", work='Positioning and launches for seven early-stage companies', name="Freelance", role="Positioning and launches", years=None,
       logo=None, cover=dict(kind="logos", bg="#E1E5DE", logos=[("/logos/gmi.webp","Great Manager Institute"),("/logos/datazips.webp","Datazips"),("/logos/unifye.webp","Unifye"),("/logos/august.webp","August Innovate")]),
       summary="Seven early-stage companies: positioning, storytelling, market research and product launches.",
       overview=["Alongside these roles I have consulted for seven early-stage companies on positioning, storytelling, market research and product launches."],
       role_html='<ul class="clients">'
         '<li><span><img class="logo" src="/logos/datazips.webp" alt="">Datazips</span><span>The full launch: website, product video, PR and sales enablement.</span></li>'
         '<li><span><img class="logo" src="/logos/gmi.webp" alt=""><a class="u" href="/work/gmi/">GMI</a></span><span>Segmentation, pricing and go-to-market strategy.</span></li>'
         '<li><span><span class="ph"></span>Batao AI</span><span>Segmentation, pricing and go-to-market strategy.</span></li>'
         '<li><span><span class="ph"></span>Glaze EV</span><span>Messaging and visual identity.</span></li>'
         '<li><span><img class="logo" src="/logos/unifye.webp" alt="">Unifye</span><span></span></li>'
         '<li><span><span class="ph"></span>Asymmetry</span><span></span></li>'
         '<li><span><img class="logo" src="/logos/august.webp" alt="">August Innovate</span><span></span></li>'
         '</ul>',
       takeaways=None, credits=None),
  dict(slug="house-of-web3", work='Brand and product design', name="House of Web3", role="Founding Designer", years="2023 – 2024",
       logo="/logos/houseofweb3.webp", cover=dict(kind="mark", bg="#683DFC"),
       summary="A gamified app for learning crypto. As the first designer I owned both the brand and the product.",
       overview=["House of Web3 is a gamified app for learning crypto."],
       role_html="<p>As the first designer I owned both the brand and the product.</p><ul><li>Ran the customer research</li><li>Designed the gamification that kept learners progressing</li><li>Kept founders and engineers aligned on one version of the product, from the first sketches to the shipped app</li></ul>",
       takeaways=None, credits=None),
  dict(slug="townsquare", work='Product design and customer development', name="Townsquare", role="Co-founder", years="2022 – 2023",
       logo="/logos/townsquare.webp", cover=dict(kind="image", src="/townsquare/og-cover.jpg", alt="Cover of the Townsquare pitch deck"),
       deck="/townsquare/",
       gallery=[("/work-media/townsquare/deck-cover.webp", "Townsquare pitch deck cover"),
                ("/work-media/townsquare/cafe.webp", "Customer development in a café: a sign that says “Come talk to us. We don’t bite!”"),
                ("/work-media/townsquare/site-hero.webp", "The landing page: the better way to meet people in your city"),
                ("/work-media/townsquare/site-feed.webp", "The landing page: posts from people near you"),
                ("/work-media/townsquare/app-store.webp", "Townsquare Social on the App Store")],
       summary="An app for discovering the people, communities and events in your city, introduced through friends. I co-founded it and led product and customer development.",
       overview=["Local communities are scattered across WhatsApp groups, Facebook groups, Discord servers and Instagram pages. People can’t find them, and they can’t reach the people nearby.",
                 "Townsquare put communities at the centre: one place for the people, communities and events in your city, sorted by distance and introduced through friends."],
       role_html="<p>Co-founder and COO. I designed the product and led customer development:</p><ul><li>Talking to users</li><li>Cold emailing to win the first ones</li><li>Refining the offer and the pitch until they got replies</li></ul>",
       takeaways=["It taught me to spot a tarpit idea early, which I have used on every product since."],
       credits=[("Sudarshan Senthil Kumar","Co-founder, CEO"),("Siddharth Mallappa","Co-founder, COO")]),
]

def home_main():
    out = ""
    out += """<main>
<section class="lede">
  <p><strong>I help technology companies find repeat customers.</strong> Getting there requires understanding the product or platform, marketing and sales. I work across all three.</p>
</section>
<section class="sec" id="work"><h2 class="label">work</h2><ul class="rows">
"""
    for p in PROJECTS:
        logo = f'<img class="logo" src="{p["logo"]}" alt="">' if p["logo"] else '<span class="logo" style="border:1px dashed var(--muted)"></span>'
        out += (f'<li><a class="row" href="/work/{p["slug"]}/"><span>{logo}{E(p["role"])}, <span class="u">{E(p["name"])}</span><span class="what">{E(p.get("work", ""))}</span></span>'
                f'<span class="yr">{E(p["years"] or "")}</span><template>{cover(p)}</template></a></li>\n')
        if p["slug"] == "cogitx":
            out += (f'<li><a class="row trial" href="/work/cogitx-news/"><span>{logo}{E(p["role"])}, <span class="u">{E(p["name"])}</span>'
                    f'<span class="what">Same work, newspaper layout (trial)</span></span><span class="yr">trial</span><template>{cover(p)}</template></a></li>\n')
    out += """</ul></section>
<section class="sec prose"><h2 class="label">beyond work</h2>
  <p>I like Type 2 fun. I exercise most days, trek often, and have done two long road trips, one through Japan and one through Scotland. I have finished one Hyrox and runs of 5, 10 and 21K. A triathlon is next on the list.</p>
  <p>I also run a YouTube channel of nursery rhymes made entirely with AI. <strong>It is at 74K subscribers.</strong> I built the whole production pipeline — characters, story and screenplay, voices, music and video — and one video reaching 100K views set the format the channel now runs on.</p>
</section>
</main>
"""
    return out

def home():
    out = head("Siddharth Mallappa — Founding Marketeer, Designer, Technologist",
               "I help technology companies find repeat customers. Positioning, brand and go-to-market for seven AI B2B products, from concept to first customer.",
               "https://sid.company/", top=ruler_html() + SITE_TOP)
    out += home_main()
    open(os.path.join(ROOT, "index.html"), "w").write(letterize(out + TAIL))

from PIL import Image as _Img
def _dims(src):
    try:
        with _Img.open(ROOT + src) as im: return im.size
    except Exception: return (1600, 1000)
def _thumb(src):
    base, ext = os.path.splitext(src)
    sm = base + "-sm.webp"
    return sm if os.path.exists(ROOT + sm) else src

def gallery_html(p):
    g = p["gallery"]; n = len(g); items = []
    for i, (src, alt) in enumerate(g):
        th = _thumb(src); w, h = _dims(th)
        lazy = "" if i < 2 else ' loading="lazy"'
        items.append(f'<button class="gal-item" type="button" data-full="{src}" aria-label="Open image {i+1} of {n}: {E(alt)}">'
                     f'<img src="{th}" alt="{E(alt)}" width="{w}" height="{h}" decoding="async"{lazy}><span class="gal-zoom" aria-hidden="true"></span></button>')
    dots = "".join(f'<button class="gal-dot" type="button" aria-label="Go to image {i+1} of {n}"></button>' for i in range(n))
    bar = (f'<div class="gal-bar"><div class="gal-dots">{dots}</div>'
           '<span class="btns"><button class="gal-prev" type="button" aria-label="Previous image">←</button>'
           '<button class="gal-next" type="button" aria-label="Next image">→</button></span></div>')
    return (f'<div class="media"><div class="gal" data-gal role="region" aria-roledescription="gallery" aria-label="{E(p["name"])} images">'
            f'<div class="gal-track" tabindex="0">{"".join(items)}</div>{bar}</div></div>\n')

ICON_LIST = '<svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true"><path d="M4 5h12M4 10h12M4 15h8" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></svg>'
ICON_GRID = '<svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true"><rect x="3" y="3" width="5.6" height="5.6" rx="1.6" fill="currentColor"/><rect x="11.4" y="3" width="5.6" height="5.6" rx="1.6" fill="currentColor"/><rect x="3" y="11.4" width="5.6" height="5.6" rx="1.6" fill="currentColor"/><rect x="11.4" y="11.4" width="5.6" height="5.6" rx="1.6" fill="currentColor"/></svg>'
GOO = '<svg width="0" height="0" style="position:absolute" aria-hidden="true"><filter id="goo" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur in="SourceGraphic" stdDeviation="5" result="b"/><feColorMatrix in="b" mode="matrix" values="1 0 0 0 0  0 1 0 0 0  0 0 1 0 0  0 0 0 22 -9" result="g"/><feComposite in="SourceGraphic" in2="g" operator="atop"/></filter></svg>'

def _nice_thumb(p, x):
    """Grid-view thumbnail: the section's first work card, framed like the work cards (whole image, never cropped)."""
    wc = wcards_for(p, x)
    if wc:
        c = wc[0]
        if c.get("anim"): shot = f'<span class="wshot tile anim">{c["anim"]}</span>'
        elif c.get("tile"): shot = f'<span class="wshot tile" style="background:{c["tile"]["bg"]}"><img src="{c["tile"]["logo"]}" alt=""></span>'
        else: shot = f'<span class="wshot"><span class="wfit"><img src="{c["thumb"]}" alt="" loading="lazy"></span></span>'
        return c.get("glow", "#8A8467"), shot
    t = TYPO.get((p["slug"], x["id"]))
    if t: return "#8A8467", t
    return "#8A8467", f'<span class="word">{E(x["label"] if x["label"].isupper() else x["label"].lower())}</span>'

# typographic cards for sections with nothing visual to show
TYPO = {("cogitx", "positioning"): '<span class="ptype"><b>3×</b><span>repositioned in one year</span><em>Narrative · Website · Sales material</em></span>'}

def _card_thumb(p, x):
    if x.get("thumb_video"):
        v = x["thumb_video"]
        return (f'<video class="fill loop" poster="{x.get("thumb", "")}" autoplay muted loop playsinline preload="metadata">'
                f'<source src="{v}.webm" type="video/webm"><source src="{v}.mp4" type="video/mp4"></video>')
    if x.get("thumb"):
        return f'<img class="fill" src="{x["thumb"]}" alt="" loading="lazy">'
    if x.get("raw") and 'class="pr-thumb"' in x["raw"]:
        import re as _re
        s = _re.search(r'<img src="([^"]+)"', x["raw"]).group(1)
        return f'<img class="fill" src="{s}" alt="" loading="lazy" style="object-position:0 50%">'
    if x.get("cover"):
        return cover(dict(cover=x["cover"], logo=p.get("logo"))).replace('<div class="frame', '<div class="frame in', 1)
    if x.get("gallery"):
        return f'<img class="fill" src="{_thumb(x["gallery"][0][0])}" alt="" loading="lazy">'
    if x.get("image"):
        return f'<img class="fill" src="{_thumb(x["image"][0])}" alt="" loading="lazy">'
    return f'<span class="word">{E(x["label"] if x["label"].isupper() else x["label"].lower())}</span>'


# ---------------- work cards (prototype: CogitX) ----------------
# Each piece of work shows as a product card (inset thumbnail, title + tags, one-line description).
# Clicking opens the full piece (story player, press ticker, gallery...) in a full-screen view.
def _pm_pieces(raw):
    parts = raw.split('<div class="pm-piece">')[1:]
    out = []
    for prt in parts:
        prt = prt.split('<script')[0]
        body = prt[:prt.rfind('</div>')]
        t = _re.search(r'<h3>(.*?)</h3>', body).group(1)
        d = _re.search(r'<p>(.*?)</p>', body).group(1)
        poster = _re.search(r'poster="([^"]+)"', body).group(1)
        vid = _re.search(r'<source src="([^"]+\.mp4)"', body)
        openh = body.split('</p>', 1)[1]
        out.append(dict(title=t, desc=d, thumb=poster.replace('-poster.webp', '-poster.webp'), video=vid and vid.group(1), open=openh))
    return out

def wcards_for(p, x):
    """Cards for one section of a project (x is a tab dict, or a plain-section stand-in with id/label)."""
    s, i = p["slug"], x["id"]
    def gal(items, label): return gallery_html(dict(name=p["name"] + " " + label, gallery=items))
    if s == "cogitx":
        if i == "branding":
            return [dict(title="CogitX AI", tags=["Brand identity"], desc="The mark and identity.", glow="#6B6B8A",
                         anim=cover(dict(cover=x["cover"], logo=p.get("logo"))), open=f'<div class="media">{cover(dict(cover=x["cover"], logo=p.get("logo")))}</div>')]
        if i == "product-marketing":
            tags = [["Product story", "Interactive"], ["Product story", "Interactive"], ["Launch film"]]
            glows = ["#7B3FC4", "#1B8CB0", "#F07A1A"]
            # the intro videos open zoomed in; their last frame is the whole product card, so that's the thumbnail
            cards = [dict(t="/work-media/cogitx/analyst-card.webp"), dict(t="/work-media/cogitx/supermail-card.webp"), dict()]
            out = []
            for k, c in enumerate(_pm_pieces(x["raw"])):
                c = dict(c, tags=tags[k], glow=glows[k])
                if cards[k].get("t"): c.update(thumb=cards[k]["t"], video=None)
                out.append(c)
            # customer story film made with Yufin; the hover preview is the lighter cut, the dialog plays the full one with sound
            out.append(dict(title="CogitX × Yufin: sari-sari stores", tags=["Customer story", "Film"], glow="#5B5BE6",
                            desc="Sari-sari stores now run on the owner's phone, and 30,000+ merchants are already growing this way.",
                            thumb="/work-media/cogitx/yufin-card.webp", video="/work-media/cogitx/yufin-720.mp4",
                            open='<div class="media"><figure class="snip yufin"><video controls playsinline preload="metadata" poster="/work-media/cogitx/yufin-poster.webp" '
                                 'aria-label="58-second animated story: how CogitX and Yufin bring retail tech to sari-sari stores in the Philippines.">'
                                 '<source src="/work-media/cogitx/yufin.mp4" type="video/mp4">'
                                 '<track kind="captions" src="/work-media/cogitx/yufin.en.vtt" srclang="en" label="English"></video>'
                                 '<figcaption>There are 1.3 million sari-sari stores in the Philippines, and 94% of Filipinos buy their daily essentials from them. '
                                 'Retail tech was too expensive and too much for a shop this size, so owners closed to restock and kept sales in a notebook. '
                                 'CogitX and Yufin put the whole store on the owner\'s phone.</figcaption></figure></div>'))
            return out
        if i == "pr":
            return [dict(title="Michael Ellgass joins as President, Retail", tags=["Press release", "15 outlets"], glow="#3B4BA8",
                         desc="Picked up by 15 news outlets across 5 countries.", thumb="/work-media/cogitx-ellgass.webp", open=x["raw"])]
        if i == "comms":
            return [dict(title="CogitX Arcade", tags=["Internal comms", "Hackathon"], desc="Our internal hackathon. One project became a core product.",
                         glow="#9B7BE8", thumb="/work-media/cogitx/arcade-stores-poster.webp", video="/work-media/cogitx/arcade-stores.mp4", open=x["raw"])]
    if s == "easydocument":
        if i == "branding":
            return [dict(title="The flow mark", tags=["Logo"], desc="Three lines: the moment scattered documents fall into order.", glow="#3D6BFF",
                         anim=cover(dict(cover=x["cover"], logo=p.get("logo"))), open=f'<div class="media">{cover(dict(cover=x["cover"], logo=p.get("logo")))}</div>'),
                    dict(title="Brand system", tags=["Brand", f'{len(x["gallery"])} pieces'], desc="One brand carried across every product and touchpoint.", glow="#3D6BFF",
                         thumb=_thumb(x["gallery"][1][0]), open=gal(x["gallery"], x["label"]))]
        if i == "website":
            s_, a_ = x["image"]
            return [dict(title="easydocument.ai", tags=["Website"], desc=x["line"], glow="#3D6BFF", thumb=_thumb(s_) if s_.endswith('.webp') else s_,
                         open=f'<div class="media"><img class="shot" src="{s_}" alt="{E(a_)}"></div>')]
    if s == "gmi" and i == "overview":
        return [dict(title="Manager analytics platform", tags=["Product", f'{len(p["gallery"])} screens'], desc="How effective every manager is, and what to do about it.",
                     glow="#2F7CF6", thumb=p["cover"].get("thumb", p["cover"]["src"]), open=gallery_html(p))]
    if s == "townsquare":
        if i == "overview":
            return [dict(title="The Townsquare app", tags=["Product", f'{len(p["gallery"])} screens'], desc="Discover the people, communities and events in your city.",
                         glow="#E0603A", thumb=_thumb(p["gallery"][1][0]), open=gallery_html(p))]
        if i == "deck":
            return [dict(title="Pitch deck", tags=["Fundraising"], desc="The story we raised with.", glow="#E0603A",
                         thumb=_thumb(p["gallery"][0][0]), open=deck_html(p))]
    return None

def wcards_html(p, x, cards):
    h = '<div class="wgrid">'
    for k, c in enumerate(cards):
        did = f'w-{p["slug"]}-{x["id"]}-{k}'
        if c.get("anim"):
            shot = f'<span class="wshot tile anim">{c["anim"]}</span>'
        elif c.get("tile"):
            shot = f'<span class="wshot tile" style="background:{c["tile"]["bg"]}"><img src="{c["tile"]["logo"]}" alt=""></span>'
        else:
            v = f'<video muted loop playsinline preload="none" data-src="{c["video"]}" aria-hidden="true"></video>' if c.get("video") else ''
            shot = f'<span class="wshot"><span class="wfit"><img src="{c["thumb"]}" alt="" loading="lazy">{v}</span></span>'
        tags = "".join(f'<span>{E(t)}</span>' for t in c["tags"])
        h += (f'<button class="wcard" type="button" data-open="{did}" aria-haspopup="dialog" style="--glow:{c.get("glow", "#8A8467")}">'
              f'<span class="wframe">{shot}<span class="wview" aria-hidden="true">View</span><span class="wgo" aria-hidden="true">↗</span></span>'
              f'<span class="wmeta"><span class="wtitle">{c["title"]}</span><span class="wtags">{tags}</span></span>'
              f'<span class="wdesc">{c["desc"]}</span></button>'
              f'<dialog class="wdlg" id="{did}" aria-label="{E(_re.sub("<[^>]+>", "", c["title"]))}">'
              f'<button class="wclose" type="button" aria-label="Close">{X_ICON}</button>'
              f'<div class="wdlg-in"><div class="wdlg-head"><h3>{c["title"]}</h3><p>{c["desc"]}</p><p class="wtags">{tags}</p></div>'
              f'<div class="wdlg-body">{c["open"]}</div></div></dialog>')
    return h + '</div>'

def tab_sections(p):
    out = []
    for x in p["tabs"]:
        body = f'<p class="oneline">{E(x["line"])}</p>'
        wc = wcards_for(p, x)
        if wc:
            if x.get("html"): body += f'<div class="what">{x["html"]}</div>'
            body += wcards_html(p, x, wc)
            if x.get("raw") and "player.js" in x["raw"]: body += '<script src="/assets/player.js" defer></script>'
            glow_, shot_ = _nice_thumb(p, x)
            card = (f'<button class="pcard" type="button" aria-label="Open {E(x["label"])}" style="--glow:{glow_}"><span class="pthumb nice">{shot_}</span>'
                    f'<span class="pcap"><span class="t">{E(x["label"])}</span><span class="d">{E(x["line"])}</span></span></button>')
            out.append((x["id"], x["label"], card, body)); continue
        if x.get("cover"):
            body += f'<div class="media">{cover(dict(cover=x["cover"], logo=p.get("logo")))}</div>'
        if x.get("image"):
            s_, a_ = x["image"]
            body += f'<div class="media"><img class="shot" src="{s_}" alt="{E(a_)}" loading="lazy"></div>'
        if x.get("raw") and x.get("gallery"):
            body += x["raw"]
        if x.get("gallery"):
            body += gallery_html(dict(name=p["name"] + " " + x["label"], gallery=x["gallery"]))
        if x.get("raw") and not x.get("gallery"):
            body += x["raw"]
        if x.get("after"):
            body += x["after"]
        if x.get("html"):
            body += f'<div class="what">{x["html"]}</div>'
        glow_, shot_ = _nice_thumb(p, x)
        card = (f'<button class="pcard" type="button" aria-label="Open {E(x["label"])}" style="--glow:{glow_}"><span class="pthumb nice">{shot_}</span>'
                f'<span class="pcap"><span class="t">{E(x["label"])}</span><span class="d">{E(x["line"])}</span></span></button>')
        out.append((x["id"], x["label"], card, body))
    return out

def plain_sections(p):
    """Projects without tabs: media + overview first, then whatever else they have."""
    media = ""
    if p.get("gallery"):
        media = gallery_html(p)
    elif p.get("deck"):
        media = deck_html(p)
    elif p.get("natural"):
        c = p["cover"]; media = f'<div class="media"><img class="shot" src="{c["src"]}" alt="{E(c["alt"])}"></div>'
    else:
        media = f'<div class="media">{cover(p)}</div>'
    wc = wcards_for(p, dict(id="overview", label="Overview"))
    if wc: media = wcards_html(p, dict(id="overview"), wc)
    s = [("overview", "Overview", "", "".join(f"<p>{E(x)}</p>" for x in p["overview"]) + media if wc else media + "".join(f"<p>{E(x)}</p>" for x in p["overview"]))]
    s.append(("role", "My role", "", p["role_html"]))
    if p.get("gallery") and p.get("deck"):
        wd = wcards_for(p, dict(id="deck", label="Pitch deck"))
        s.append(("deck", "Pitch deck", "", wcards_html(p, dict(id="deck"), wd) if wd else deck_html(p)))
    if p.get("how"):
        s.append(("how", "How it works", "", '<ol class="steps">' + "".join(f'<li><span class="t">{E(a)}</span><span>{E(b)}</span></li>' for a, b in p["how"]) + "</ol>"))
    if p["takeaways"]:
        s.append(("takeaways", "Takeaways", "", "".join(f"<p>{E(x)}</p>" for x in p["takeaways"])))
    if p["credits"]:
        s.append(("credits", "Credits", "", '<ul class="credits">' + "".join(f'<li><span>{E(n)}</span><span>{E(r)}</span></li>' for n, r in p["credits"]) + "</ul>"))
    return s

X_ICON = '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>'

def deck_html(p):
    return (f'<div class="media"><div class="frame deck"><iframe src="{p["deck"]}" title="{E(p["name"])} pitch deck" loading="lazy" allowfullscreen></iframe></div>'
            f'<p class="note">Use the arrow keys or swipe. <a class="u" href="{p["deck"]}">Open full screen</a></p></div>\n')

# ---------------- two-column layout (trial: CogitX) ----------------
# Left: the story — intro, then each area with its outcome (value + benefit) and what I made (features, as tags).
# Right: the visual showcase of the same areas. Clicking an area on the left jumps the right side to it.
TWO = {
  "cogitx": dict(
    intro="I joined CogitX AI as a founding member and its first marketer, and I own marketing end to end. "
          "The product found its market in steps, so the story had to keep up: three positionings in one year, "
          "each carried through the brand, the products, the press and the team.",
    areas={
      "branding": ("A brand that lets a young company sit comfortably beside enterprise buyers, and holds every product together as one.", ["Mark", "Identity", "Brand story"]),
      "positioning": ("Repositioned the company three times in a year as the product found its market, so sales never pitched yesterday’s story.", ["Narrative", "Website", "Sales material"]),
      "product-marketing": ("Buyers meet each product’s story before the first call: an interactive story for every product, and a film that ties them together.", ["Product stories", "Launch film"]),
      "social": ("CogitX AI’s social channels.", []),
      "events": ("CogitX AI’s events.", []),
      "pr": ("Announced Michael Ellgass as President, Retail, and it was picked up by 15 news outlets across 5 countries.", ["Press release", "Media"]),
      "comms": ("Turned a hackathon into a product: CogitX Arcade had the whole team building on our own platform, and one project became a core product.", ["Internal comms", "Hackathon"]),
    }),
}

def two_visual(p, x):
    wc = wcards_for(p, x)
    if wc:
        h = wcards_html(p, x, wc)
        if x.get("raw") and "player.js" in x["raw"]: h += '<script src="/assets/player.js" defer></script>'
        return h
    t = TYPO.get((p["slug"], x["id"]))
    if t: return f'<div class="wgrid"><div class="tcard"><span class="wframe">{t}</span></div></div>'
    return '<div class="wgrid"><div class="tcard soon"><span class="wframe"><span class="word">coming soon</span></span></div></div>'

def two_page_parts(p):
    cfg = TWO[p["slug"]]
    items, secs = "", ""
    for x in p["tabs"]:
        line, tags = cfg["areas"].get(x["id"], (x["line"], []))
        tg = "".join(f"<span>{E(t)}</span>" for t in tags) or '<span class="soon">Coming soon</span>'
        items += (f'<a class="tab" href="#{x["id"]}" data-id="{x["id"]}"><span class="tn">{E(x["label"])}</span>'
                  f'<span class="tl">{E(line)}</span><span class="tf">{tg}</span></a>')
        secs += (f'<section class="psec" id="{x["id"]}" data-label="{E(x["label"])}"><p class="two-k">{E(x["label"])}</p><div class="two-m"><h2 class="label">{E(x["label"])}</h2>'
                 f'<p>{E(line)}</p></div>{two_visual(p, x)}</section>\n')
    return cfg["intro"], items, secs

def project_page(i, p):
    has_gal = p.get("gallery") or any(x.get("gallery") for x in p.get("tabs", []))
    out = head(f"{p['name']} — Siddharth Mallappa", p["summary"], f"https://sid.company/work/{p['slug']}/", p.get("og", "https://sid.company/townsquare/og-cover.jpg"),
               "", bare=True)
    tabs = bool(p.get("tabs"))
    secs = tab_sections(p) if tabs else plain_sections(p)
    # the homepage, faded, behind the card
    behind = ('<div class="wrap">' + ruler_html() + SITE_TOP.replace('class="theme"', 'class="theme-ghost" tabindex="-1"') + home_main() + FOOT + '</div>')
    out += f'<div class="behind" aria-hidden="true" inert>{behind}</div>\n'
    out += '<a class="dismiss" href="/" aria-label="Back to all work"><span class="dismiss-hint" aria-hidden="true">←</span></a>\n'
    # sidebar
    meta = p["role"] + (f' · {p["years"]}' if p["years"] else "")
    logo = f'<img class="side-logo" src="{p["logo"]}" alt="">' if p["logo"] else '<span class="side-logo ph"></span>'
    links = "".join(f'<a class="tab" href="#{sid}" data-id="{sid}">{E(lbl)}</a>' for sid, lbl, _, _ in secs)
    mode = ('<div class="mode" role="radiogroup" aria-label="View">'
            f'<button type="button" role="radio" data-mode="standard" aria-checked="true" title="Standard view">{ICON_LIST}<span class="sr">Standard</span></button>'
            f'<button type="button" role="radio" data-mode="visual" aria-checked="false" title="Visual view">{ICON_GRID}<span class="sr">Visual</span></button></div>') if tabs else ""
    side = (f'<aside class="side"><span class="grab" aria-hidden="true"></span><div class="side-top">{logo}<h1>{E(p["name"])}</h1><p class="side-meta">{E(meta)}</p></div>'
            f'<div class="pbar"><nav class="tabs" aria-label="{E(p["name"])} sections">{links}</nav>{mode}</div>'
            '<div class="side-foot"><a href="mailto:siddharth07sid@gmail.com">Email</a><a href="https://www.linkedin.com/in/siddharth-mallappa-81184614b/" target="_blank" rel="noopener">LinkedIn</a>'
            '<a href="https://x.com/Siddhhartth__" target="_blank" rel="noopener">Twitter</a><button class="theme" type="button">Dark</button></div></aside>')
    body = ""
    for sid, lbl, card, html_ in secs:
        lab = lbl if lbl.isupper() else lbl.lower()
        body += f'<section class="psec" id="{sid}" data-label="{E(lbl)}">{card}<div class="pbody"><h2 class="label">{E(lab)}</h2>{html_}</div></section>\n'
    content = f'<main class="case card-main"><div class="psecs">{body}</div>'
    if tabs:
        content += ('<section class="sec about"><h2 class="label">about ' + E(p["name"]) + '</h2>' + "".join(f"<p>{E(x)}</p>" for x in p["overview"])
                    + f'<p class="case-meta">{E(meta)}</p></section>')
    pv, nx = PROJECTS[i - 1], PROJECTS[(i + 1) % len(PROJECTS)]
    content += (f'<nav class="nextprev" aria-label="More work"><a href="/work/{pv["slug"]}/"><span>Previous</span><br>{E(pv["name"])}</a>'
                f'<a href="/work/{nx["slug"]}/" style="text-align:right"><span>Next</span><br>{E(nx["name"])}</a></nav></main>')
    dlg = ('<dialog class="pdlg" aria-label="Section"><div class="pdlg-top"><span class="pdlg-t"></span>'
           f'<button class="pdlg-x x" type="button" aria-label="Close">{X_ICON}</button></div><div class="pdlg-body"></div></dialog>') if tabs else ""
    if p["slug"] in TWO:
        intro, items, secs2 = two_page_parts(p)
        side = (f'<aside class="side"><span class="grab" aria-hidden="true"></span><div class="side-top">{logo}<h1>{E(p["name"])}</h1><p class="side-meta">{E(meta)}</p>'
                f'<p class="side-intro">{E(intro)}</p></div>'
                f'<div class="pbar"><nav class="tabs" aria-label="{E(p["name"])} work">{items}</nav></div>'
                '<div class="side-foot"><a href="mailto:siddharth07sid@gmail.com">Email</a><a href="https://www.linkedin.com/in/siddharth-mallappa-81184614b/" target="_blank" rel="noopener">LinkedIn</a>'
                '<a href="https://x.com/Siddhhartth__" target="_blank" rel="noopener">Twitter</a><button class="theme" type="button">Dark</button></div></aside>')
        content = (f'<main class="case card-main"><div class="psecs">{secs2}</div>'
                   f'<nav class="nextprev" aria-label="More work"><a href="/work/{pv["slug"]}/"><span>Previous</span><br>{E(pv["name"])}</a>'
                   f'<a href="/work/{nx["slug"]}/" style="text-align:right"><span>Next</span><br>{E(nx["name"])}</a></nav></main>')
        out += f'<article class="card two" aria-label="{E(p["name"])}">{side}{content}</article>\n'
    else:
        out += f'<article class="card" aria-label="{E(p["name"])}">{side}{content}{dlg}</article>\n'
    d = os.path.join(ROOT, "work", p["slug"]); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w").write(letterize(out + PTAIL))

# ---------------- 0 → 1 → 10 timeline and craft cards ----------------
CRAFT = [
  dict(id="discover", phase="a", name="Discover", desc="What is truly unique, from founders, engineers, product and sales.", src=[("townsquare", None)]),
  dict(id="read-the-market", phase="a", name="Read the market", desc="Who buys, who else they could buy from, and where we can win.", src=[]),
  dict(id="positioning", phase="a", name="Positioning", desc="Put the company where it can win.", src=[("cogitx","positioning"),("easydocument","positioning"),("gmi",None),("freelance",None)]),
  dict(id="messaging", phase="a", name="Messaging & narrative", desc="The one story every page, deck and pitch tells.", src=[("gmi","how")]),
  dict(id="brand", phase="a", name="Brand", desc="A look and voice that carry the story.", src=[("cogitx","branding"),("easydocument","branding"),("house-of-web3",None)]),
  dict(id="website", phase="a", name="Website & SEO", desc="Where the story lives and gets found.", src=[("easydocument","website")]),
  dict(id="sales-enablement", phase="a", name="Sales enablement", desc="Decks, demos and a first sales process to test the story on buyers.", src=[]),
  dict(id="product-marketing", phase="b", name="Product marketing & launches", desc="Every product and feature launched with its own story.", src=[("cogitx","product-marketing"),("freelance",None)]),
  dict(id="events-social", phase="b", name="Events & social", desc="Show up where the buyers already are.", src=[]),
  dict(id="pr-comms", phase="b", name="PR & comms", desc="Earned coverage, and a team that tells one story.", src=[("cogitx","pr"),("cogitx","comms")]),
  dict(id="qualify-convert", phase="b", name="Qualify & convert", desc="Help sales spend time on the right prospects, and close them.", src=[]),
]
MILES = [("0","An idea","An idea and a product. No customers yet."),("1","First customers","The story works on real buyers."),("10","Repeat customers","Buyers come back, and bring others.")]
NA, NB = 28, 16
PBY = {p["slug"]: p for p in PROJECTS}

def _thumb_src(p, x):
    if x is None:
        c = p["cover"]
        if c["kind"] == "image": return c.get("thumb", c["src"])
        if p.get("gallery"): return _thumb(p["gallery"][0][0])
        return None
    if x.get("thumb"): return x["thumb"]
    if x.get("raw") and 'class="pr-thumb"' in x["raw"]:
        import re as _re; return _re.search(r'<img src="([^"]+)"', x["raw"]).group(1)
    if x.get("gallery"): return _thumb(x["gallery"][0][0])
    if x.get("image"): return _thumb(x["image"][0])
    return None

def _tile(p, x):
    src = _thumb_src(p, x)
    if src: return f'<span class="rl-th"><img src="{src}" alt="" loading="lazy"></span>'
    bg = p["cover"].get("bg", "#1F1F28")
    if p.get("logo"): return f'<span class="rl-th logo" style="background:{bg}"><img src="{p["logo"]}" alt=""></span>'
    return f'<span class="rl-th word">{E(p["name"])}</span>'

def craft_sources(c):
    """(section id, project, tab dict or None, body html)"""
    out = []
    for slug, tab in c["src"]:
        p = PBY[slug]
        if tab and tab != "how":
            x = next(t for t in p["tabs"] if t["id"] == tab)
            body = next(b for i_, _, _, b in tab_sections(p) if i_ == tab)
            link = f"/work/{slug}/#{tab}"
        elif tab == "how":
            x = None
            body = f'<p class="oneline">{E(p["summary"])}</p>' + ('<ol class="steps">' + "".join(f'<li><span class="t">{E(a)}</span><span>{E(b)}</span></li>' for a, b in p["how"]) + "</ol>")
            link = f"/work/{slug}/#how"
        else:
            x = None
            body = f'<p class="oneline">{E(p["summary"])}</p>' + (gallery_html(p) if p.get("gallery") else "") + p["role_html"]
            link = f"/work/{slug}/"
        body += f'<p class="note"><a class="u" href="{link}">See the whole {E(p["name"])} story →</a></p>'
        sid = slug if not any(s == slug for s, _ in c["src"][:c["src"].index((slug, tab))]) else f"{slug}-{tab}"
        out.append((sid, p, x, body))
    return out

def ruler_html():
    """Idea → Repeat customer: one smooth line of evenly spaced steps, no midpoint."""
    N = 52
    steps = CRAFT
    P = [round((i + .5) * N / len(steps)) for i in range(len(steps))]
    data = []
    def step_data(c):
        srcs = craft_sources(c)
        tags = []
        for _, p, _, _ in srcs:
            n = {"Great Manager Institute": "GMI"}.get(p["name"], p["name"].replace(" AI", ""))
            if n not in tags: tags.append(n)
        thumbs = "".join(_tile(p, x) for _, p, x, _ in srcs[:3])
        done = (", ".join(tags[:-1]) + " and " + tags[-1]) if len(tags) > 1 else (tags[0] if tags else "")
        return dict(name=c["name"], desc=c["desc"], tags=done, href=(f"/craft/{c['id']}/" if srcs else None), thumbs=thumbs)
    h = ""
    for i in range(N):
        if i in P:
            j = P.index(i); d = step_data(steps[j]); d["k"] = f"a{j}"; data.append(d)
            h += f'<span class="rl-l st" data-k="a{j}"></span>'
        else:
            near = min(range(len(P)), key=lambda j: abs(P[j] - i))
            h += f'<span class="rl-l" data-k="a{near}"></span>'
    data.append(dict(k="m0", name="Idea", desc="An idea and a product. No customers yet.", tags="", href=None, thumbs=""))
    data.append(dict(k="m2", name="Repeat customer", desc="Buyers come back, and bring others.", tags="", href=None, thumbs=""))
    row = ('<span class="rl-n rl-end" data-k="m0">Idea</span>'
           f'<span class="rl-seg" style="flex-grow:{N}">{h}</span>'
           '<span class="rl-n rl-end" data-k="m2">Repeat customer</span>')
    import json as _json
    items = "".join(f'<li><a href="{d["href"]}">{E(d["name"])}</a>: {E(d["desc"])}</li>' if d["href"] else f'<li>{E(d["name"])}: {E(d["desc"])}</li>' for d in data if not d["k"].startswith("m"))
    return ('<div class="ruler ruler-top" data-ruler>'
            '<div class="rl-above" aria-hidden="true"><span class="rl-name"></span></div>'
            '<div class="rl-row" tabindex="0" role="group" aria-label="From idea to repeat customer. Use the arrow keys to move through the steps.">' + row + '</div>'
            '<div class="rl-cap" aria-live="polite"><a class="rl-card"><span class="sr rl-sname"></span><span class="rl-thumbs"></span><span class="rl-txt"><span class="rl-desc"></span><span class="rl-tags"></span></span></a></div>'
            f'<ul class="sr">{items}</ul>'
            f'<script type="application/json" class="rl-data">{_json.dumps(data)}</script></div>')

def craft_page(i, c):
    srcs = craft_sources(c)
    if not srcs: return
    phase = "0 → 1" if c["phase"] == "a" else "1 → 10"
    out = head(f"{c['name']} — Siddharth Mallappa", f"{c['name']}: {c['desc']}", f"https://sid.company/craft/{c['id']}/", "https://sid.company/townsquare/og-cover.jpg", "", bare=True)
    behind = ('<div class="wrap">' + ruler_html() + SITE_TOP.replace('class="theme"', 'class="theme-ghost" tabindex="-1"') + home_main() + FOOT + '</div>')
    out += f'<div class="behind" aria-hidden="true" inert>{behind}</div>\n'
    out += '<a class="dismiss" href="/" aria-label="Back to all work"><span class="dismiss-hint" aria-hidden="true">←</span></a>\n'
    links = "".join(f'<a class="tab" href="#{sid}" data-id="{sid}">{E(p["name"])}</a>' for sid, p, _, _ in srcs)
    side = (f'<aside class="side"><span class="grab" aria-hidden="true"></span><div class="side-top"><span class="side-step">{phase}</span><h1>{E(c["name"])}</h1><p class="side-meta">{E(c["desc"])}</p></div>'
            f'<div class="pbar"><nav class="tabs" aria-label="{E(c["name"])} work">{links}</nav></div>'
            '<div class="side-foot"><a href="mailto:siddharth07sid@gmail.com">Email</a><a href="https://www.linkedin.com/in/siddharth-mallappa-81184614b/" target="_blank" rel="noopener">LinkedIn</a>'
            '<a href="https://x.com/Siddhhartth__" target="_blank" rel="noopener">Twitter</a><button class="theme" type="button">Dark</button></div></aside>')
    body = "".join(f'<section class="psec" id="{sid}" data-label="{E(p["name"])}"><div class="pbody"><h2 class="label">{E(p["name"])}</h2>{b}</div></section>\n' for sid, p, _, b in srcs)
    live = [x for x in CRAFT if x["src"]]
    k = live.index(c); pv, nx = live[k - 1], live[(k + 1) % len(live)]
    content = (f'<main class="case card-main"><div class="psecs">{body}</div>'
               f'<nav class="nextprev" aria-label="More work"><a href="/craft/{pv["id"]}/"><span>Previous</span><br>{E(pv["name"])}</a>'
               f'<a href="/craft/{nx["id"]}/" style="text-align:right"><span>Next</span><br>{E(nx["name"])}</a></nav></main>')
    out += f'<article class="card craft" aria-label="{E(c["name"])}">{side}{content}</article>\n'
    d = os.path.join(ROOT, "craft", c["id"]); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w").write(letterize(out + PTAIL))


# ---------------- newspaper layout (trial: CogitX, side by side with the two-column card) ----------------
# A broadsheet page: folio, section title, lead story with a centrepiece image and justified columns,
# a photo strip, and an "in this issue" sidebar. Copy uses only facts already on the site.
NEWS_FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
              '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,700;1,500&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;1,8..60,400&display=swap">')

def _dialogs_and_ids(p, x):
    """Full-screen views for a section's pieces (reused from the work cards), plus their ids in order."""
    wc = wcards_for(p, x) or []
    h = wcards_html(p, x, wc) if wc else ""
    dl = "".join(_re.findall(r'<dialog class="wdlg".*?</dialog>', h, _re.S))
    ids = _re.findall(r'<dialog class="wdlg" id="([^"]+)"', h)
    return wc, dl, ids

def _pic(did, src, alt, cls=""):
    return (f'<button class="wcard np-pic {cls}" type="button" data-open="{did}" aria-haspopup="dialog">'
            f'<span class="wframe"><img src="{src}" alt="{E(alt)}" loading="lazy"></span></button>')

def news_page():
    p = PBY["cogitx"]; tabs = {x["id"]: x for x in p["tabs"]}
    out = head(f"{p['name']} (newspaper layout) — Siddharth Mallappa", p["summary"], "https://sid.company/work/cogitx-news/",
               p.get("og", "https://sid.company/townsquare/og-cover.jpg"), NEWS_FONTS, bare=True)
    behind = ('<div class="wrap">' + ruler_html() + SITE_TOP.replace('class="theme"', 'class="theme-ghost" tabindex="-1"') + home_main() + FOOT + '</div>')
    out += f'<div class="behind" aria-hidden="true" inert>{behind}</div>\n'
    out += '<a class="dismiss" href="/" aria-label="Back to all work"><span class="dismiss-hint" aria-hidden="true">←</span></a>\n'

    dialogs = ""
    _, d_brand, id_brand = _dialogs_and_ids(p, tabs["branding"]); dialogs += d_brand
    pm, d_pm, id_pm = _dialogs_and_ids(p, tabs["product-marketing"]); dialogs += d_pm
    _, d_pr, id_pr = _dialogs_and_ids(p, tabs["pr"]); dialogs += d_pr
    _, d_cm, id_cm = _dialogs_and_ids(p, tabs["comms"]); dialogs += d_cm

    folio = ('<div class="nz-folio"><span class="nz-pg">8</span><span class="nz-sec">Marketing</span>'
             '<span class="nz-date">Siddharth Mallappa · sid.company · No. 1</span></div>'
             f'<h1 class="nz-title">CogitX AI</h1><p class="nz-sub">{E(p["role"])} · {E(p["years"])} · First marketer</p>')

    hero = (f'<button class="wcard np-pic nz-hero" type="button" data-open="{id_brand[0]}" aria-haspopup="dialog">'
            f'<span class="wframe">{cover(dict(cover=tabs["branding"]["cover"], logo=p["logo"]))}</span></button>'
            '<p class="nz-cap">The CogitX AI mark: a spark of thought at the centre, three crests of action rising from it.</p>')

    lead_top = ('<div class="nz-leadtop">'
                '<h2 class="nz-h1">Three positionings in one year</h2>'
                f'<figure class="nz-fig">{hero}</figure>'
                '<div class="nz-dek"><p>The product found its market in steps. Each time, the story had to catch up: the narrative, the website and the sales material, rewritten so sales never pitched yesterday’s story.</p>'
                '<p class="nz-by">By Siddharth Mallappa</p></div></div>')

    body = ('<div class="nz-body">'
            '<p class="nz-drop">I joined CogitX AI as a founding member and its first marketer, and I own marketing end to end. '
            'The product found its market in steps, and the story had to keep up.</p>'
            '<p>We repositioned the company three times in a year. Each time I rewrote the narrative, the website and the sales material, '
            'so the story kept up with the product, and sales never pitched yesterday’s story.</p>'
            '<p>Every shift ran through everything else as well: the brand, the products, the press and the team.</p>'
            '<blockquote class="nz-pull">“Sales never pitched yesterday’s story.”</blockquote>'
            '<h3 class="nz-h3">One mark for every product</h3>'
            '<p>The brand had to let a young company sit comfortably beside enterprise buyers, and hold every product together as one. '
            'The mark carries the idea in the name: a spark of thought at the centre, with three crests of action rising from it.</p>'
            '<h3 class="nz-h3">Stories before the first call</h3>'
            '<p>Buyers meet each product’s story before the first call. Enterprise Data Analyst takes them from the question that takes days to answer '
            'to the answer in plain English. SuperMail shows an inbox that reads, drafts and acts: support emails answered with full customer context.</p>'
            '<p>The Operating Layer film ties them together: one platform, every workflow.</p>'
            '</div>')

    caps = ["Enterprise Data Analyst: an interactive product story.", "SuperMail: an interactive product story.", "The Operating Layer for Enterprise AI: the launch film.", "CogitX × Yufin: the customer story film for sari-sari stores."]
    strip = "".join(f'<figure>{_pic(id_pm[k], c["thumb"], c["title"])}<figcaption class="nz-cap">{E(caps[k])}</figcaption></figure>' for k, c in enumerate(pm))
    band = ('<section class="nz-band"><p class="nz-kick">Product marketing</p><h2 class="nz-h2">Every product gets its own story</h2>'
            f'<div class="nz-strip">{strip}</div></section>')

    outlets = ["Business Wire", "Yahoo Finance", "NewsBreak", "Citybiz", "SalesTechStar", "City AM", "01net", "Bastille Post",
               "Business Standard", "The Tribune", "The Wire", "UNI India", "LatestLY", "MarTech360", "Startup Success Stories"]
    side = ('<aside class="nz-side"><p class="nz-sidehead">In this issue</p>'
            f'<article class="nz-item">{_pic(id_pr[0], "/work-media/cogitx-ellgass.webp", "CogitX AI appoints Michael Ellgass")}'
            '<p class="nz-kick">PR</p><h3 class="nz-h4">One announcement, 15 outlets, 5 countries</h3>'
            '<p>CogitX AI appointed Michael Ellgass as President, Retail. The news was picked up across the US, UK, Italy, Hong Kong and India.</p></article>'
            f'<article class="nz-item">{_pic(id_cm[0], "/work-media/cogitx/arcade-stores-poster.webp", "CogitX Arcade")}'
            '<p class="nz-kick">Internal comms</p><h3 class="nz-h4">A hackathon that became a product</h3>'
            '<p>CogitX Arcade crowdsourced what the whole team could build on our own platform. One project became a core product.</p></article>'
            '<article class="nz-item nz-brief"><p class="nz-kick">In brief</p>'
            '<p><b>Social media.</b> CogitX AI’s social channels. Coming soon.</p><p><b>Events.</b> CogitX AI’s events. Coming soon.</p></article>'
            '<article class="nz-item nz-box"><p class="nz-kick">Picked up by</p><ol>' + "".join(f"<li>{E(o)}</li>" for o in outlets) + '</ol></article>'
            '</aside>')

    page = (f'<main class="case card-main nz">{folio}<div class="nz-grid"><div class="nz-main">{lead_top}{body}{band}</div>{side}</div>'
            '<nav class="nextprev" aria-label="Compare layouts"><a href="/work/cogitx/"><span>Compare</span><br>CogitX AI, two-column layout</a>'
            f'<a href="/" style="text-align:right"><span>Back</span><br>All work</a></nav>{dialogs}</main>')
    out += f'<article class="card news" aria-label="{E(p["name"])}, newspaper layout">{page}</article>\n'
    d = os.path.join(ROOT, "work", "cogitx-news"); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w").write(letterize(out + PTAIL))

home()
for i, p in enumerate(PROJECTS): project_page(i, p)
for i, c in enumerate(CRAFT): craft_page(i, c)
news_page()
print("built")
