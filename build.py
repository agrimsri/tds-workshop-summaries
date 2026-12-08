import json, html
from datetime import date
rows = json.load(open("sessions.json"))
TEACH = {"Teaching", "Teaching + Q&A", "Format demo"}
cls = {"Teaching": "k-teach", "Teaching + Q&A": "k-mix", "Format demo": "k-demo", "Q&A / doubts": "k-qa"}
n = len(rows); nt = sum(r["kind"] in TEACH for r in rows); nq = sum(r["kind"] == "Q&A / doubts" for r in rows)
assert (n, nt, nq) == (10, 8, 2) and all(r["kind"] in cls and r["points"] for r in rows)
e = html.escape
def fmt(d): x = date.fromisoformat(d); return x.strftime("%a"), x.strftime("%-d %b")
cards = []
for r in rows:
    day, dm = fmt(r["date"])
    grp = "teach" if r["kind"] in TEACH else "qa"
    pts = "".join(f"<li>{e(p)}</li>" for p in r["points"])
    cards.append(f'''<article class="s {cls[r["kind"]]}" data-g="{grp}" id="d{r["date"]}">
  <div class="when"><span class="dow">{day}</span><span class="dm">{dm}</span><span class="tm">{e(r["time"])}</span></div>
  <div class="body">
    <div class="top"><span class="badge">{e(r["kind"])}</span><span class="ev">{e(r["event"])}</span></div>
    <h3>{e(r["focus"])}</h3>
    <ul class="pts">{pts}</ul>
    <div class="meta"><a href="{e(r["recording_url"])}" target="_blank" rel="noopener">▶ Recording</a></div>
  </div>
</article>''')
dots = "".join(f'<a class="dot {cls[r["kind"]]}" href="#d{r["date"]}" title="{e(fmt(r["date"])[1])}: {e(r["focus"])}"><b>{fmt(r["date"])[0]}</b>{fmt(r["date"])[1]}</a>' for r in rows)
page = open("template.html").read()
for k, v in {"{{N}}": n, "{{NT}}": nt, "{{NQ}}": nq, "{{DOTS}}": dots, "{{CARDS}}": "\n".join(cards)}.items():
    page = page.replace(k, str(v))
assert "{{" not in page
open("index.html", "w").write(page)
print("built", n, "sessions")
