import json, html
rows = json.load(open("sessions.json"))
from datetime import date
TEACH = {"Teaching","Teaching + Q&A","Format demo"}; NONE = {"Not recorded","No transcript","Cancelled"}
cls = {"Teaching":"k-teach","Teaching + Q&A":"k-mix","Format demo":"k-demo","Q&A / doubts":"k-qa"}
n = len(rows); nt = sum(r["kind"] in TEACH for r in rows); nq = sum(r["kind"]=="Q&A / doubts" for r in rows); nn = sum(r["kind"] in NONE for r in rows)
assert (n, nt, nq, nn) == (16, 8, 2, 6)
e = html.escape
def fmt(d): x = date.fromisoformat(d); return x.strftime("%a"), x.strftime("%-d %b")
cards = []
for r in rows:
    day, dm = fmt(r["date"]); none = r["kind"] in NONE
    grp = "teach" if r["kind"] in TEACH else "qa" if r["kind"]=="Q&A / doubts" else "none"
    chips = "".join(f'<li>{e(t.strip())}</li>' for t in r["topics"].split(";") if t.strip())
    link = f'<a href="{e(r["recording_url"])}" target="_blank" rel="noopener">▶ Recording</a>' if r["recording_url"] else ""
    focus = f'<h3>{e(r["focus"])}</h3>' if r["focus"] != "—" else ""
    cards.append(f'''<article class="s {cls.get(r["kind"],"k-none")}{' muted' if none else ''}" data-g="{grp}" id="d{r["date"]}">
  <div class="when"><span class="dow">{day}</span><span class="dm">{dm}</span><span class="tm">{e(r["time"])}</span></div>
  <div class="body">
    <div class="top"><span class="badge">{e(r["kind"])}</span><span class="ev">{e(r["event"])}</span></div>
    {focus}
    {f'<ul class="chips">{chips}</ul>' if chips else ''}
    <p>{e(r["summary"])}</p>
    <div class="meta">{link}<span>Source: {e(r["source"])}</span></div>
  </div>
</article>''')
dots = "".join(f'<a class="dot {cls.get(r["kind"],"k-none")}" href="#d{r["date"]}" title="{e(fmt(r["date"])[1])}: {e(r["kind"])}"><b>{fmt(r["date"])[0][:2]}</b>{fmt(r["date"])[1]}</a>' for r in rows)
page = open("template.html").read()
page = page.replace("{{N}}",str(n)).replace("{{NT}}",str(nt)).replace("{{NQ}}",str(nq)).replace("{{NN}}",str(nn)).replace("{{NX}}",str(n-nn)).replace("{{DOTS}}",dots).replace("{{CARDS}}","\n".join(cards))
assert "{{" not in page
open("index.html","w").write(page)
print("built", len(page))
