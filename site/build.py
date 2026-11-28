import sys, os, shutil, re
base = sys.argv[1].rstrip("/")
aw = sys.argv[2] if len(sys.argv) > 2 else ""
lbl_call = sys.argv[3] if len(sys.argv) > 3 else "__LBL_CALL__"
lbl_wa = sys.argv[4] if len(sys.argv) > 4 else "__LBL_WA__"
img = (sys.argv[5] if len(sys.argv) > 5 else "/img").rstrip("/")
out = "dist"
if os.path.exists(out): shutil.rmtree(out)
shutil.copytree("src", out)
shutil.copy("vercel.json", out)
gtag = ""
if aw:
    gtag = ('<script async src="https://www.googletagmanager.com/gtag/js?id=%s"></script>\n'
            '<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}'
            'gtag("js",new Date());gtag("config","%s");</script>' % (aw, aw))
for f in ["index.html","robots.txt","sitemap.xml","llms.txt"]:
    p = os.path.join(out, f)
    s = open(p, encoding="utf-8").read()
    s = s.replace("__BASE__", base).replace("__GTAG__", gtag).replace("__LBL_CALL__", lbl_call).replace("__LBL_WA__", lbl_wa).replace("__IMG__", img)
    open(p, "w", encoding="utf-8").write(s)
print("built", base, aw or "(no ads tag)")
