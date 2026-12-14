#!/usr/bin/env python3
"""Проверка правил swiss-halftone-artifact. Запуск: python3 lint_swiss.py index.html
Выводит PASS / WARN / FAIL по каждому правилу. Код возврата 1, если есть FAIL."""
import re, sys

path = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(path, encoding="utf-8").read()
css = "\n".join(re.findall(r"<style>(.*?)</style>", s, re.S))
js = "\n".join(re.findall(r"<script>(.*?)</script>", s, re.S))
res = []

def ok(name, cond, level="FAIL", note=""):
    res.append(("PASS" if cond else level, name, "" if cond else note))

# --- стиль ---
ok("нет скруглений (border-radius только 0)", not re.search(r"border-radius\s*:\s*(?!0\b)[^;}]+", css), note="убери скругления")
ok("нет box-shadow и text-shadow", not re.search(r"(box|text)-shadow", css), note="убери тени")
ok("нет градиентов в CSS", not re.search(r"(linear|radial|conic)-gradient\(", css), note="градиенты только на canvas")
ok("нет эмодзи", not re.search("[\U0001F300-\U0001FAFF\u2600-\u27BF\u2B50\u2B06\u2B07]", s), note="убери эмодзи и символы-картинки")
upp = re.findall(r"([^{}]+)\{[^}]*text-transform\s*:\s*uppercase", css)
ok("капс только у названия проекта (.brand)", all("brand" in u for u in upp), note="uppercase разрешён только .brand")
ok("шрифт Inter Tight", "Inter" in s and "Tight" in s, note="подключи Inter Tight")
ok("красный акцент #F0402A", re.search(r"F0402A", s, re.I) is not None)
dark = re.findall(r"--paper\s*:\s*(#[0-9a-fA-F]{3,6})", css)
ok("фон тёмной темы не чисто чёрный", all(d.lower() not in ("#000", "#000000") for d in dark[1:]) if len(dark) > 1 else False, note="используй #141414")
ok("светлый фон не чисто белый", all(d.lower() not in ("#fff", "#ffffff") for d in dark[:1]) if dark else False, note="используй #F4F4F2")
hb = re.findall(r"(?<![\w.#-])header\s*\{[^}]*?border-bottom\s*:\s*([^;}]+)", css)   # последнее правило побеждает
ok("у шапки нет нижней линии", not hb or re.match(r"\s*(0|none)", hb[-1]) is not None, note="убери линию под шапкой")

# --- шапка и кнопки ---
ok("плашка версии (.vb)", 'class="vb"' in s and re.search(r'class="vb">v\d', s) is not None, note="добавь <span class=\"vb\">v1.0</span>")
ok("название проекта в шапке (.brand)", 'class="brand"' in s)
ok("логотип в шапке", 'class="logo"' in s, "WARN", "добавь логотип")
ok("одна кнопка языка (id=lg)", s.count('id="lg"') == 1)
ok("одна кнопка темы (id=th)", s.count('id="th"') == 1)
ok("нет групп кнопок RU/UK/EN", len(re.findall(r"<button[^>]*>\s*(?:RU|UA|UK|EN)\s*</button>", s)) <= 1, note="язык одной кнопкой с циклом")
ok("язык по умолчанию английский", re.search(r"let\s+LG\s*=\s*'en'", js) is not None, note="LG='en'")
ok("язык не определяется по браузеру", "navigator.language" not in js, "WARN", "по умолчанию английский, не по navigator.language")
ok("цикл языков en>ru>uk", re.search(r"en:'ru'.*ru:'uk'.*uk:'en'", js, re.S) is not None)
ok("меню-пункты панелей (#bS и #bM)", 'id="bS"' in s and 'id="bM"' in s, note="две панели управляются пунктами меню")
ok("справка (#hl) и раздел об авторе", 'id="hl"' in s and 'data-i="h3t"' in s, "WARN", "добавь справку и блок «Об авторе»")
ok("ссылка на unseenengine.tech", "unseenengine.tech" in s, "WARN")

# --- halftone ---
ok("halftone: canvas.bgd", 'class="bgd"' in s, note="нужно растровое пятно в панелях")
ok("halftone: функция dots()", "function dots(" in js)
ok("halftone: выходит за край панели", "calc(100% + 16px)" in css, "WARN", "пятно должно уходить под край панели")
ok("текст поверх пятна (--sub)", "--sub" in css, "WARN")

# --- i18n ---
m = re.search(r"const TX=\{(.*?)\};\s*\n", js, re.S)
if m:
    parts = re.split(r"\n(?=ru:\{|uk:\{)", "en:" + m.group(1).split("en:", 1)[-1])
    langs = [set(re.findall(r"(?<![\w])(\w+):'", p)) for p in parts]
    keys = set(re.findall(r'data-i="(\w+)"', s))
    miss = [(l, sorted(keys - k)) for l, k in zip(["en", "ru", "uk"], langs) if keys - k]
    ok("все data-i есть в en, ru, uk", len(langs) == 3 and not miss, note=str(miss))
else:
    ok("словарь TX", False, note="не найден const TX={...}")

# --- JS / внешние ресурсы ---
ids = set(re.findall(r"\$\('([\w-]+)'\)", js))
have = set(re.findall(r'id="([\w-]+)"', s))
ok("все $('id') существуют", not (ids - have), note=str(sorted(ids - have)))
for src in re.findall(r'<script[^>]+src="([^"]+)"', s):
    ok(f"версия скрипта закреплена: {src}", re.search(r"@\d+\.\d+\.\d+|/\d+\.\d+\.\d+/|/r\d+/", src) is not None, note="укажи точную версию")
ok("viewport-fit=cover", "viewport-fit=cover" in s)
ok("prefers-reduced-motion учтён", "prefers-reduced-motion" in js, "WARN", "не запускай автоанимацию при reduce")
ok("нет localStorage без try/catch", "localStorage" not in js, "WARN", "оберни в try/catch")

w = max(len(n) for _, n, _ in res)
for st, n, note in res:
    print(f"{st:5} {n:<{w}} {('— ' + note) if note else ''}")
fails = sum(1 for st, _, _ in res if st == "FAIL")
print(f"\n{len(res)-fails} из {len(res)} без FAIL, FAIL: {fails}, WARN: {sum(1 for st,_,_ in res if st=='WARN')}")
sys.exit(1 if fails else 0)
