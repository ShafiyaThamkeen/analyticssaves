"""Rebuild every service page package: Word doc, standalone HTML and the preview HTML used for screenshots."""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
S = os.path.join(os.path.dirname(HERE), "build")
os.makedirs(S, exist_ok=True)
BASE = os.path.join(os.path.dirname(HERE), "Service Pages") + "/"
import docbuilder as b, impl, migr, extras6d, proven_all as pa

pages = [("implementation", "SugarAI Implementation", pa.apply_to(impl.IMPLEMENTATION, "implementation")),
         ("migration", "SugarAI Migration", pa.apply_to(migr.MIGRATION, "migration"))]
for p in extras6d.apply():
    pages.append((p["slug"], p["folder"], pa.apply_to(p, p["slug"])))

for slug, folder, p in pages:
    d = BASE + folder
    os.makedirs(d + "/images", exist_ok=True)
    b.build_page(p, f"{d}/{p['file']}")
    print(f"{slug:15} {b.copy_words(p)} words")

# preview HTML
subprocess.run([sys.executable, HERE + "/make_preview.py", S + "/sugarai-implementation-preview.html"], check=True)
subprocess.run([sys.executable, HERE + "/make_preview_migr.py", S + "/sugarai-migration-preview.html"], check=True)
os.makedirs(S, exist_ok=True)
os.makedirs(S + "/gen", exist_ok=True)
subprocess.run([sys.executable, HERE + "/render_generic.py", S + "/gen"], check=True)

jobs = []
for slug, folder, p in pages:
    src_path = {"implementation": S + "/sugarai-implementation-preview.html",
                "migration": S + "/sugarai-migration-preview.html"}.get(slug, f"{S}/gen/{slug}.html")
    src = open(src_path).read()
    title = re.search(r"<title>.*?</title>", src).group(0)
    body = src.replace(title, "", 1)
    out = f"{BASE}{folder}/sugarai-{slug}.html"
    open(out, "w").write(f'<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n{title}\n<style>[hidden]{{display:none!important}}img{{max-width:100%}}</style>\n</head>\n<body style="margin:0">\n{body}\n</body>\n</html>\n')
    jobs.append([BASE + folder, f"sugarai-{slug}.html", slug])
json.dump(jobs, open(S + "/jobs.json", "w"))
print("html done")
