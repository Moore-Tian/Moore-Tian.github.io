import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from pubs import PUBS
THUMB = {"rh": "rewardhacking", "trip": "tripbench"}
ICON = {"Paper": '<i class="fa-regular fa-file-pdf"></i>', "Code": '<i class="fa-brands fa-github"></i>',
        "Website": '<i class="fa-solid fa-globe"></i>', "HF": '<img src="assets/img/logos/hugging-face.svg" alt="" />'}
ME = '<span class="me">Muzhao Tian</span>'
def li(p):
    url = p["links"][0][1]
    thumb = THUMB.get(p["id"], p["id"])
    badge = '<span class="pub__badge">NEW</span>' if p.get("new") else ""
    cites = f'<span class="pub__cites"><i class="fa-solid fa-quote-right"></i> {p["cites"]} citations</span>' if p.get("cites") else ""
    plain = "" if any(k in p["venue"] for k in ("ACL", "ICML", "ICLR", "EMNLP", "NeurIPS")) else " venue--plain"
    links = "".join(f'<a href="{u}" target="_blank" rel="noopener">{ICON[l]} {"HF Papers" if l=="HF" else l}</a>' for l, u in p["links"])
    return f'''        <li class="pub" id="p-{p["id"]}">
          <a class="pub__thumb" href="{url}" target="_blank" rel="noopener">{badge}<img src="assets/thumbs/{thumb}.webp" alt="{p["name"]} figure" loading="lazy" /></a>
          <div>
            <p class="pub__top"><span class="venue{plain}">{p["venue"]}</span>{cites}</p>
            <h3 class="pub__name"><a href="{url}" target="_blank" rel="noopener">{p["name"]}</a></h3>
            <p class="pub__title">{p["title"]}</p>
            <p class="pub__authors">{p["authors"].replace("<ME/>", ME)}</p>
            <p class="pub__desc">{p["desc"]}</p>
            <p class="pub__links">{links}</p>
          </div>
        </li>'''
def row(p):
    url = p["links"][0][1]
    plain = "" if any(k in p["venue"] for k in ("ACL", "ICML", "ICLR", "EMNLP", "NeurIPS")) else " venue--plain"
    new = '<span class="row__new">new</span>' if p.get("new") else ""
    name = f'<b>{p["name"]}</b>: ' if p.get("name") and p["name"] not in p["title"] else ""
    extra = "".join(f' <a class="row__link" href="{u}" target="_blank" rel="noopener">{l}</a>' for l, u in p["links"][1:] if l in ("Code", "Website"))
    return f'''        <li class="row" id="p-{p["id"]}"><span class="venue{plain}">{p["venue"]}</span><div><a class="row__title" href="{url}" target="_blank" rel="noopener">{name}{p["title"]}</a>{new}{extra}<p class="pub__authors">{p["authors"].replace("<ME/>", ME)}</p></div></li>'''
first = [p for p in PUBS if "first" in p["tags"]]
rest = [p for p in PUBS if "first" not in p["tags"]]
section = f'''
    <section class="block reveal" id="publications">
      <div class="section-head">
        <h2>Publications<span class="dot">.</span></h2>
        <p class="section-note"><sup>*</sup> equal contribution &nbsp;·&nbsp; <sup>&dagger;</sup> core contributor &nbsp;·&nbsp; <a href="https://scholar.google.com/citations?user=O7kZayAAAAAJ" target="_blank" rel="noopener">Google Scholar ↗</a></p>
      </div>
      <h3 class="subhead">First / co-first author</h3>
      <ul class="pubs">
{chr(10).join(li(p) for p in first)}
      </ul>
      <h3 class="subhead">Collaborations</h3>
      <ul class="rows">
{chr(10).join(row(p) for p in rest)}
      </ul>
    </section>
'''
tail = '''
    <div class="closing reveal">
      <div class="closing__text">
        <p>Contact</p>
        <a href="mailto:mztian25@m.fudan.edu.cn">mztian25@m.fudan.edu.cn <span aria-hidden="true">↗</span></a>
      </div>
      <section class="visitor-map" aria-label="Visitor map">
        <div class="visitor-map__content">
          <div class="visitor-map__widget">
            <script id="_waumzt">
              var _wau = window._wau || [];
              _wau.push(["map", "54plrixwa7", "mzt", "280", "140", "dashmap", "default-red"]);
            </script>
            <script type="application/x-lazy-script" data-src="https://waust.at/m.js"></script>
            <noscript>Enable JavaScript to view the visitor map.</noscript>
          </div>
          <a class="visitor-map__counter" href="https://hits.sh/moore-tian.github.io/home/" target="_blank" rel="noopener" aria-label="View pageview statistics">
            <img src="https://hits.sh/moore-tian.github.io/home.svg?label=%20&amp;color=c4545e&amp;style=flat-square" alt="" loading="lazy" decoding="async" />
            <span>views</span>
          </a>
        </div>
      </section>
    </div>
  </main>

  <footer class="wrap"><span>&copy; <span id="year"></span> Muzhao Tian</span><a href="#top">Back to top ↑</a></footer>

  <div class="wechat-pop" id="wechat" popover="auto" role="dialog" aria-label="WeChat">
    <h3>WeChat</h3>
    <p>Add me with this WeChat ID.</p>
    <div class="wechat-pop__row"><code id="wechat-id">Moore_Tian</code><button id="wechat-copy" type="button">Copy</button></div>
  </div>
  <button class="to-top" type="button" aria-label="Back to top"><i class="fa-solid fa-arrow-up"></i></button>
  <script src="assets/main.js"></script>
</body>
</html>
'''
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
a, b = open(f"{root}/build/mid.html").read().split("<!--SPLIT-->")
html = open(f"{root}/build/head.html").read() + a + section + b + tail
open(f"{root}/index.html", "w").write(html)
print("built", len(PUBS), "pubs")
