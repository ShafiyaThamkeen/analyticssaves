"""Build one page: docx, HTML preview, standalone HTML, screenshots. Usage: python3 build_one.py <slug> [...]"""
import sys, os, re, json, shutil, subprocess, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import docbuilder as b, extras6d, proven_all as pa, render_generic as rg
SCR = os.environ.get("SCRATCH")
ALL = extras6d.apply()
for slug in sys.argv[1:]:
    P = [x for x in ALL if x["slug"] == slug][0]; pa.apply_to(P, slug)
    words = b.copy_words(P); t, d = P["meta"]["title"], P["meta"]["description"]
    print(f"{slug}: {words} words, title {len(t)}, meta {len(d)}")
    folder = os.path.normpath(os.path.join("..", "Service Pages", P["folder"]))
    os.makedirs(folder + "/images", exist_ok=True)
    b.build_page(P, os.path.join(folder, P["file"]))
    title = P["doc_title"].replace("SugarAI CRM - ", "SugarAI ").replace(" Sub-page", "")
    html = rg.render(P, title)
    os.makedirs("../build/gen", exist_ok=True)
    open(f"../build/gen/{slug}.html", "w").write(html)
    if SCR:
        shutil.copy(f"../build/gen/{slug}.html", f"{SCR}/gen/{slug}.html")
    tt = re.search(r"<title>.*?</title>", html).group(0); bd = html.replace(tt, "", 1)
    open(f"{folder}/sugarai-{slug}.html", "w").write(f'<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n{tt}\n<style>[hidden]{{display:none!important}}img{{max-width:100%}}</style>\n</head>\n<body style="margin:0">\n{bd}\n</body>\n</html>\n')
    jf = f"../build/jobs_{slug}.json"
    json.dump([[os.path.abspath(folder), f"sugarai-{slug}.html", slug]], open(jf, "w"))
    subprocess.run(["node", "shots.js", jf], check=True, stdout=subprocess.DEVNULL)
    from PIL import Image
    for f in glob.glob(f"{folder}/images/*-page-*.png"):
        Image.open(f).convert("RGB").save(f[:-4] + ".jpg", quality=85); os.remove(f)
    k = P["meta"]
    open(f"{folder}/README.txt", "w").write(f"""{title} - page package
{'=' * 50}

{P['file']}
    Page copy in the HLB HAMT sub-page format (metadata, {len(P['sections'])} sections, FAQ last).

sugarai-{slug}.html
    Standalone HTML preview of the page, laid out like the existing hlbhamt.com SugarAI pages.

images/
    {slug}-page-desktop.jpg    Full-page screenshot, desktop
    {slug}-page-mobile.jpg     Full-page screenshot, mobile
    {slug}-proven.png          The Proven section

Keywords
    Primary:   {k['primary']}
    Secondary: {k['secondary']}
    URL:       {k['url']}
""")
