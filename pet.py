import json, time, urllib.request

def up(url):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "serverpet"})
        with urllib.request.urlopen(req, timeout=10):
            return True
    except Exception:
        return False

urls = json.load(open("config.json"))["urls"]
results = [(u, up(u)) for u in urls]
ok = sum(r for _, r in results)
face, mood, color = (("🐙", "Mutlu", "#2ea44f") if ok == len(urls)
                     else ("🤒", "Hasta", "#d29922") if ok
                     else ("💀", "Bayıldı", "#cf222e"))

open("pet.svg", "w", encoding="utf-8").write(
    f'<svg xmlns="http://www.w3.org/2000/svg" width="320" height="180">'
    f'<rect width="320" height="180" rx="16" fill="{color}"/>'
    f'<text x="160" y="95" font-size="70" text-anchor="middle">{face}</text>'
    f'<text x="160" y="150" font-size="22" fill="white" text-anchor="middle">{mood} {ok}/{len(urls)}</text></svg>')

rows = "\n".join(f"| {u} | {'✅' if r else '❌'} |" for u, r in results)
now = time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime())
open("README.md", "w", encoding="utf-8").write(
    f"# Ping Octopus\n\nSitelerin durumuna göre ruh hali değişen repo hayvanı.\n\n![pet](pet.svg)\n\n| Site | Durum |\n|---|---|\n{rows}\n\nSon kontrol: {now}\n")
