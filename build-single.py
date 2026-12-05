# -*- coding: utf-8 -*-
"""Собирает все страницы прототипа в один HTML-файл."""
import glob, os, re, base64, json

files = sorted(glob.glob('*.html'))
files = [f for f in files if f != 'single.html']

def slug(f):
    return f[:-5]

# логотип в base64
with open('logo-mark.png','rb') as fh:
    logo_b64 = base64.b64encode(fh.read()).decode()

css = open('styles.css', encoding='utf-8').read()
js_common = ""
for jsf in ['phone.js','auth.js','cities.js']:
    if os.path.exists(jsf):
        js_common += "\n/* " + jsf + " */\n" + open(jsf, encoding='utf-8').read()

sections = []
for f in files:
    s = open(f, encoding='utf-8').read()
    body = re.search(r'<body[^>]*>(.*)</body>', s, flags=re.S)
    if not body:
        continue
    content = body.group(1)

    # ссылки на страницы -> хеш
    content = re.sub(r'href="([a-zA-Z0-9_\-]+)\.html(#[^"]*)?"',
                     lambda m: 'href="#' + slug(m.group(1)+'.html') + '"', content)

    # картинка логотипа -> base64
    content = content.replace('src="logo-mark.png"', 'src="data:image/png;base64,' + logo_b64 + '"')

    sections.append(f'<div class="ts-page" id="p-{slug(f)}" hidden>\n{content}\n</div>')

html = """<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Машрут — прототип</title>
<style>
""" + css + """
/* SPA-обёртка */
.ts-page[hidden]{display:none}
</style>
</head>
<body>
""" + "\n".join(sections) + """
<script>
""" + js_common + """
</script>
<script>
(function(){
  var pages = Array.prototype.slice.call(document.querySelectorAll('.ts-page'));
  function show(){
    var h = (location.hash || '#p-index').slice(1);
    if (h.charAt(0) !== 'p') h = 'p-' + h;
    var found = false;
    pages.forEach(function(p){
      var on = (p.id === h);
      p.hidden = !on;
      if (on) found = true;
    });
    if (!found) { location.hash = '#p-index'; }
    window.scrollTo(0,0);
  }
  window.addEventListener('hashchange', show);
  show();
})();
</script>
</body>
</html>
"""

open('single.html','w',encoding='utf-8').write(html)
print("готово:", len(html)//1024, "КБ,", len(sections), "страниц")
