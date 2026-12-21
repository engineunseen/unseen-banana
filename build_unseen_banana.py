import os, base64

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
REF_DIR = os.path.join(BASE_DIR, "swiss_ref")
DEMO_DIR = os.path.join(BASE_DIR, "assets_demo")
OUT_WEB = os.path.join(BASE_DIR, "index.html")
OUT_STANDALONE = os.path.join(BASE_DIR, "unseen_banana_preview.html")

logo_b64 = open(os.path.join(REF_DIR, "logo_b64.txt"), encoding="ascii").read().strip()

ASSET_FILES = {
    "s01_a": "s01_a.jpg",
    "s01_b": "s01_b.jpg",
    "s02_a": "s02_a.jpg",
    "s02_b": "s02_b.jpg",
    "s03_a": "s03_a.jpg",
    "s04_b": "s04_b.jpg",
    "s04_b_alt": "s04_b_alt.jpg",
    "s05_i2i_a": "s05_i2i_a.jpg",
    "s05_i2i_b": "s05_i2i_b.jpg",
    "s05_a": "s05_a.jpg",
    "s05_b": "s05_b.jpg",
    "s05_b_alt": "s05_b_alt.jpg",
    "s06_a": "s06_a.png",
    "s06_b": "s06_b.png",
    "s06_b_alt": "s06_b_alt.png",
    "s07_a": "s07_a.jpg",
    "s07_b": "s07_b.jpg",
    "s07_b_alt": "s07_b_alt.jpg",
    "s08_a": "s08_a.jpg",
    "s08_b": "s08_b.jpg",
    "s10_a": "s10_a.jpg",
    "s10_b": "s10_b.jpg",
    "s10_b_alt": "s10_b_alt.jpg",
    "s11_a": "s11_a.jpg",
    "s11_b": "s11_b.jpg",
    "s12_a": "s12_a.jpg",
    "s12_b": "s12_b.jpg",
    "s13_a": "s13_a.jpg",
    "s13_b": "s13_b.jpg",
    "s14_a": "s14_a.jpg",
    "s14_b": "s14_b.jpg",
    "s15_a": "s15_a.jpg",
    "s15_b": "s15_b.jpg",
    "s16_a": "s16_a.jpg",
    "s16_l0": "s16_layer_0.png",
    "s16_l1": "s16_layer_1.png",
    "s16_l2": "s16_layer_2.png",
    "s16_l3": "s16_layer_3.png",
    "s16_l4": "s16_layer_4.png",
    "s17_a": "s17_a.jpg",
    "s17_b": "s17_b.jpg",
    "s17_fx_a": "s17_fx_a.jpg",
    "s17_fx_b": "s17_fx_b.jpg",
    "s17_pouch": "s17_pouch.jpg",
    "s17_prism_svg": "s17_prism_rook.svg",
    "s18_a": "s18_a.jpg",
    "s19_a": "s19_a.jpg",
    "s19_b": "s19_b.jpg",
    "s20_a": "s20_a.jpg",
    "s20_b": "s20_b.jpg",
    "s20_f1": "s20_f1_near.jpg",
    "s20_f2": "s20_f2_mid.jpg",
    "s20_f3": "s20_f3_far.jpg",
    "s21_a": "s21_a.jpg",
    "s21_b": "s21_b.jpg",
}

def b64_asset(name):
    p = os.path.join(DEMO_DIR, name)
    nl = name.lower()
    mime = "image/svg+xml" if nl.endswith(".svg") else ("image/png" if nl.endswith(".png") else "image/jpeg")
    return f"data:{mime};base64," + base64.b64encode(open(p, "rb").read()).decode("ascii")

HTML = r'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="color-scheme" content="light dark">
<meta http-equiv="Content-Security-Policy" content="default-src 'self' data: blob:; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src https://fonts.gstatic.com data:; img-src 'self' data: blob:; connect-src 'self' https://generativelanguage.googleapis.com;">
<title>UNSEEN BANANA v1.13 — Nano Banana 3 God Mode Anthology</title>
<meta name="description" content="Complete interactive visual guide to Nano Banana 3 API capabilities, layers, masks, editable SVG, 8K upscale, multimodal text mode, and creative pipelines.">
<link rel="icon" type="image/png" href="data:image/png;base64,__LOGO_B64__">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@400;500;800&display=swap" rel="stylesheet">
<style>
:root{--paper:#F4F4F2;--ink:#141414;--mute:#6B6B69;--sub:#3B3B39;--panel:#E8E8E5;--ring:rgba(0,0,0,.3);--accent:#F0402A;--font:"Inter Tight","Helvetica Neue",Helvetica,Arial,sans-serif;box-sizing:border-box}
@media (prefers-color-scheme: dark){:root:not([data-theme="light"]){--paper:#141414;--ink:#F4F4F2;--mute:#9A9A97;--sub:#D2D2CE;--panel:#1F1F1F;--ring:rgba(244,244,242,.3)}}
:root[data-theme="dark"]{--paper:#141414;--ink:#F4F4F2;--mute:#9A9A97;--sub:#D2D2CE;--panel:#1F1F1F;--ring:rgba(244,244,242,.3)}
*,*::before,*::after{box-sizing:inherit}
html,body{height:100%;margin:0;overflow:hidden;background:var(--paper);color:var(--ink);font:17px/1.4 var(--font)}
header{position:fixed;top:0;left:0;right:0;z-index:5;display:flex;flex-wrap:wrap;align-items:center;gap:6px 12px;background:var(--paper);border-bottom:0;padding:calc(env(safe-area-inset-top,0px) + 10px) max(16px,env(safe-area-inset-right,0px)) 10px max(16px,env(safe-area-inset-left,0px))}
.bl{display:flex;align-items:center;gap:9px;order:1}.logo{width:26px;height:26px;display:block}
.brand{font-weight:800;font-size:clamp(16px,4.4vw,22px);letter-spacing:-.02em;line-height:1;text-transform:uppercase}
.vb{font-size:12px;font-weight:500;border:1.5px solid var(--ink);padding:1px 6px;line-height:1.3}
.nav{order:3;width:100%;display:flex;gap:18px}.tools{order:2;margin-left:auto;display:flex;gap:6px}
@media (min-width:760px){.nav{order:2;width:auto;flex:1;margin-left:28px}.tools{order:3}}
button{font:inherit;color:var(--ink);background:transparent;border:2px solid var(--ink);border-radius:0;padding:10px 14px;cursor:pointer;line-height:1.1;user-select:none;-webkit-user-select:none}
button:hover,button.on{background:var(--ink);color:var(--paper)}
button:focus-visible,input:focus-visible,select:focus-visible{outline:3px solid var(--accent);outline-offset:2px}
.tools button{font-size:15px;padding:6px 10px}
.nav button{border:0;border-bottom:3px solid transparent;background:none;padding:4px 0;font-weight:500}
.nav button:hover{background:none;color:var(--ink);border-bottom-color:var(--ring)}
.nav button.on{background:none;color:var(--ink);border-bottom-color:var(--accent)}
.btn-red{background:var(--accent);border-color:var(--accent);color:#fff}.btn-red:hover{background:var(--ink);border-color:var(--ink);color:var(--paper)}
.xl{width:100%;font-size:19px;font-weight:800;padding:14px 14px}.sm{font-size:13px;padding:5px 9px}
.sm,.slot-head button,.slot-head label{white-space:nowrap;flex-shrink:0;display:inline-flex;align-items:center;gap:4px}
.pn{position:fixed;z-index:4;left:0;right:0;bottom:0;max-height:52vh;overflow:auto;background:var(--paper);border-top:1px solid var(--ring);padding:16px max(16px,env(safe-area-inset-right,0px)) calc(16px + env(safe-area-inset-bottom,0px)) max(16px,env(safe-area-inset-left,0px));display:flex;flex-direction:column;gap:12px}
.pn.h{display:none}
@media (min-width:980px){.pn{top:var(--hh,52px);max-height:none;width:340px;right:auto;border-top:0}.pn.l{left:0;border-right:1px solid var(--ring)}.pn.r{left:auto;right:0;width:420px;border-left:1px solid var(--ring)}}
@media (min-width:1600px){.pn{width:380px}.pn.r{width:460px}}
.top{position:relative;display:flex;flex-direction:column;gap:10px}.top>*{position:relative}
.top>canvas.bgd{position:absolute;left:0;top:0;width:calc(100% + 16px);height:100%;pointer-events:none;z-index:0}
.sub{margin:0;color:var(--mute);font-size:15px}.top .sub{color:var(--sub)}
.head{display:flex;justify-content:space-between;align-items:center;gap:8px;border-top:2px solid var(--ink);padding-top:10px;margin-top:6px}
.head h2{margin:0;font-size:17px;font-weight:800;letter-spacing:-.015em;line-height:1.2}
.kpis{display:grid;grid-template-columns:1fr 1fr;gap:0 16px}.kpi{border-top:2px solid var(--ink);padding:8px 0 10px;min-width:0}
.kn{font-size:clamp(28px,6vw,44px);font-weight:800;letter-spacing:-.03em;line-height:1;font-variant-numeric:tabular-nums}
.kl{font-size:13px;font-weight:500;margin-top:6px;line-height:1.2;color:var(--mute)}
.actions{display:flex;flex-wrap:wrap;gap:8px;align-items:center}
/* Center horizontal slide stage + fixed bottom nav */
#stage{position:fixed;top:var(--hh,52px);bottom:0;left:0;right:0;overflow:hidden;padding:0;display:flex;flex-direction:column;gap:0;background:var(--paper)}
#stageScroll{flex:1 1 auto;overflow-y:auto;overflow-x:hidden;-webkit-overflow-scrolling:touch;padding:16px 24px 20px;display:flex;flex-direction:column;gap:14px}
@media (min-width:980px){
  body.l-open #stage{left:340px}
  body.r-open #stage{right:420px}
}
@media (min-width:1600px){
  body.l-open #stage{left:380px}
  body.r-open #stage{right:460px}
}
.slide-card{width:100%;flex:0 0 auto;margin:0 auto;border:2px solid var(--ink);background:var(--paper);display:flex;flex-direction:column;position:relative;overflow:hidden}
.slide-card>canvas.bgd{position:absolute;right:0;top:0;width:min(520px,46%);height:100%;pointer-events:none;z-index:0}
.slide-card>*:not(canvas.bgd){position:relative;z-index:1}
.slide-bar{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:10px 22px;border-bottom:2px solid var(--ink);background:var(--panel);font-size:15px;font-weight:500}
.slide-cat{color:var(--accent);font-weight:800}
.slide-main{flex:0 0 auto;padding:20px 26px;display:flex;flex-direction:column;gap:16px}
.slide-title{margin:0;font-size:clamp(24px,3.2vw,40px);font-weight:800;letter-spacing:-.025em;line-height:1.06}
.slide-lead{margin:0;font-size:clamp(15px,1.4vw,19px);color:var(--sub);line-height:1.42;max-width:86ch}
/* Visual placeholder / demo slots */
.slots{display:grid;grid-template-columns:1fr 1fr;gap:16px}
@media (max-width:760px){.slots{grid-template-columns:1fr}}
.slot{border:2px solid var(--ink);background:var(--panel);padding:14px 16px;min-height:210px;display:flex;flex-direction:column;justify-content:space-between;gap:8px}
.slot.single{grid-column:1/-1}
.slot-head{display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:6px;font-size:14px;font-weight:800;border-bottom:1px solid var(--ring);padding-bottom:8px}
.slot-tag{color:var(--accent)}
.slot-body{flex:1;display:flex;flex-direction:column;justify-content:center;gap:8px;padding:6px 0;font-size:15.5px;color:var(--sub)}
.slot-img{width:100%;height:auto;max-height:34vh;object-fit:contain;display:block;border:1px solid var(--ring);background:var(--paper)}
.slot-img.alpha-check{background-color:#e5e5e3;background-image:linear-gradient(45deg,#c9c9c6 25%,transparent 25%),linear-gradient(-45deg,#c9c9c6 25%,transparent 25%),linear-gradient(45deg,transparent 75%,#c9c9c6 75%),linear-gradient(-45deg,transparent 75%,#c9c9c6 75%);background-size:20px 20px;background-position:0 0,0 10px,10px -10px,-10px 0}
.slot-img.alpha-poster{background:repeating-linear-gradient(0deg,rgba(255,255,255,.16) 0 1px,transparent 1px 22px),repeating-linear-gradient(90deg,rgba(255,255,255,.16) 0 1px,transparent 1px 22px),linear-gradient(135deg,#F0402A 0%,#141414 100%)}
.audio-bar{display:flex;flex-wrap:wrap;gap:8px;align-items:center;padding:10px 12px;border:2px solid var(--ink);background:var(--panel)}
.svg-stage{position:relative;width:100%;aspect-ratio:4/3;max-height:34vh;margin:0 auto;border:1px solid var(--ring);background-color:#e5e5e3;background-image:linear-gradient(45deg,#c9c9c6 25%,transparent 25%),linear-gradient(-45deg,#c9c9c6 25%,transparent 25%),linear-gradient(45deg,transparent 75%,#c9c9c6 75%),linear-gradient(-45deg,transparent 75%,#c9c9c6 75%);background-size:18px 18px;background-position:0 0,0 9px,9px -9px,-9px 0;overflow:hidden}
.svg-stage img{position:absolute;inset:0;width:100%;height:100%;object-fit:contain;transition:opacity .18s ease}
.svg-stage img.off{opacity:0;pointer-events:none}
.layer-bar{display:flex;flex-wrap:wrap;gap:6px;align-items:center;padding:8px 10px;border:2px solid var(--ink);background:var(--panel)}
.svg-text-lab{border:2px solid var(--ink);background:var(--panel);padding:12px 14px;display:grid;grid-template-columns:1fr 1.15fr;gap:14px;align-items:center}
@media (max-width:760px){.svg-text-lab{grid-template-columns:1fr}}
.svg-ctrl{display:flex;flex-direction:column;gap:8px;font-size:14px}
.svg-ctrl input{font:14px var(--font);padding:7px 10px;border:2px solid var(--ink);background:var(--paper);color:var(--ink)}
.svg-live-wrap{border:2px solid var(--ink);background:var(--paper);overflow:hidden}
.svg-live-wrap svg{display:block;width:100%;height:auto}
.svg-lab-card{border:2px solid var(--ink);background:var(--panel);padding:12px 14px;display:flex;flex-direction:column;gap:10px}
.svg-lab-view{min-height:320px;max-height:58vh;display:flex;align-items:center;justify-content:center;background:#141414}
.svg-lab-view svg{max-height:56vh;width:100%;height:auto}
.mode-pills{display:flex;flex-direction:column;gap:8px}
.mode-pill{text-align:left;border:2px solid var(--ink);background:var(--paper);padding:9px 11px;display:flex;flex-direction:column;gap:2px}
.mode-pill strong{font-size:13.5px;font-family:Consolas,"Cascadia Code",monospace}
.mode-pill span{font-size:13px;opacity:.85}
.mode-pill.on{background:var(--ink);color:var(--paper)}
.q-list{display:flex;flex-direction:column;gap:8px}
.q-item{border:1.5px solid var(--ink);background:var(--paper);padding:8px 10px;display:flex;flex-direction:column;gap:5px;font-size:13.5px}
.q-top{display:flex;justify-content:space-between;align-items:center;gap:8px;font-weight:800}
.q-bar{height:6px;background:var(--panel);border:1px solid var(--ink);overflow:hidden}
.q-fill{height:100%;background:var(--accent);transition:width .3s ease}
.relight-box{position:relative;width:100%;aspect-ratio:3/2;max-height:34vh;border:2px solid var(--ink);background:#141414;overflow:hidden;cursor:crosshair}
.relight-box canvas{width:100%;height:100%;display:block}
#cpModal{position:fixed;z-index:30;inset:0;background:rgba(20,20,20,.65);display:none;align-items:center;justify-content:center;padding:16px}
#cpModal.on{display:flex}
.cp-card{width:min(620px,100%);background:var(--paper);border:2px solid var(--ink);padding:16px;display:flex;flex-direction:column;gap:10px}
.cp-card textarea{width:100%;min-height:180px;font:13px/1.45 Consolas,"Cascadia Code",monospace;padding:10px;border:2px solid var(--ink);background:var(--panel);color:var(--ink);resize:vertical}
.thought-box{display:flex;flex-direction:column;gap:8px;font-size:13.5px;line-height:1.4;color:var(--ink)}
.thought-step{border-left:3px solid var(--accent);padding:6px 10px;background:var(--paper)}
.thought-step strong{display:block;font-size:13px;color:var(--accent);margin-bottom:2px}
.slot-foot{font-size:13px;color:var(--mute);border-top:1px solid var(--ring);padding-top:8px}
.facts{margin:0;padding-left:20px;font-size:clamp(15px,1.25vw,18px);line-height:1.5}
.facts li{margin-bottom:6px}
.links-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:12px;flex:1;align-content:start}
.link-card{border:2px solid var(--ink);padding:14px 16px;display:flex;flex-direction:column;gap:6px;text-decoration:none;color:var(--ink);background:var(--panel)}
.link-card:hover{background:var(--ink);color:var(--paper)}
.link-card strong{font-size:16px;font-weight:800}
.link-card span{font-size:14px;opacity:.85}
.slide-nav{flex:0 0 auto;width:100%;margin:0;display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap;padding:10px 24px calc(10px + env(safe-area-inset-bottom,0px));border-top:2px solid var(--ink);background:var(--paper);z-index:3}
.widget-box{position:relative;width:100%;aspect-ratio:3/2;max-height:34vh;border:2px solid var(--ink);background:#141414;overflow:hidden}
.widget-box.light-grid{background-color:#eeeeec;background-image:linear-gradient(to right,rgba(0,0,0,.06) 1px,transparent 1px),linear-gradient(to bottom,rgba(0,0,0,.06) 1px,transparent 1px);background-size:20px 20px}
.widget-box canvas{width:100%;height:100%;display:block}
.sec-badge{border:2px solid var(--ink);background:var(--panel);padding:10px 12px;font-size:13.5px;line-height:1.45;display:flex;flex-direction:column;gap:6px}
.prompt-card{border:2px solid var(--ink);background:var(--panel);padding:10px 12px;font:13.5px/1.45 Consolas,"Cascadia Code",monospace;color:var(--ink);white-space:pre-wrap;word-break:break-word;user-select:text}
.prompt-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:10px}
.prompt-item{border:2px solid var(--ink);background:var(--paper);padding:10px 12px;display:flex;flex-direction:column;gap:8px;justify-content:space-between}
.prompt-item strong{font-size:13.5px;color:var(--accent)}
.prompt-item pre{margin:0;white-space:pre-wrap;word-break:break-word;font:12.5px/1.4 Consolas,"Cascadia Code",monospace;color:var(--ink)}
.mask-wrap{position:relative;display:inline-block;width:100%;max-height:34vh;border:1px solid var(--ring);background:#141414;overflow:hidden;touch-action:none}
.mask-wrap img{display:block;width:100%;height:auto;max-height:34vh;object-fit:contain;pointer-events:none;user-select:none}
.mask-wrap canvas{position:absolute;inset:0;width:100%;height:100%;cursor:crosshair}
.mask-bar,.lang-bar,.svg-dom-tools{display:flex;flex-wrap:wrap;gap:6px;align-items:center;padding:8px 10px;border:2px solid var(--ink);background:var(--panel);font-size:13px}
.ref-strip{display:grid;grid-template-columns:repeat(auto-fill,minmax(78px,1fr));gap:6px;margin-top:6px}
.ref-thumb{border:1.5px solid var(--ink);background:var(--paper);padding:3px;position:relative}
.ref-thumb img{width:100%;aspect-ratio:1/1;object-fit:cover;display:block}
.cta-bar{display:flex;flex-wrap:wrap;gap:8px;align-items:center}
.cta-link{display:inline-flex;align-items:center;gap:6px;padding:9px 14px;border:2px solid var(--accent);background:var(--accent);color:#fff !important;font-weight:800;font-size:14px;text-decoration:none !important}
.cta-link:hover{background:var(--ink);border-color:var(--ink);color:var(--paper) !important}
/* Left slide index */
.idx-list{display:flex;flex-direction:column;gap:4px}
.idx-btn{text-align:left;border:1px solid var(--ring);padding:7px 10px;font-size:14px;display:flex;gap:8px;align-items:baseline;background:transparent}
.idx-btn .n{font-weight:800;color:var(--accent);font-variant-numeric:tabular-nums;min-width:22px}
.idx-btn.on{border-color:var(--ink);background:var(--ink);color:var(--paper)}
.idx-btn.on .n{color:var(--paper)}
/* Right inspector: code + agent prompt + key */
pre.code{margin:0;padding:12px;background:var(--panel);border:2px solid var(--ink);font:12.5px/1.45 Consolas,"Cascadia Code",monospace;overflow-x:auto;white-space:pre-wrap;word-break:break-word}
.ap-box{border-left:3px solid var(--accent);padding:8px 10px;background:var(--panel);font-size:14px;line-height:1.45}
.key-row{display:flex;gap:6px}
.key-row input{flex:1;font:14px var(--font);padding:8px 10px;border:2px solid var(--ink);background:var(--paper);color:var(--ink);border-radius:0}
.toast{position:fixed;bottom:72px;right:20px;z-index:20;background:var(--ink);color:var(--paper);border:2px solid var(--accent);padding:8px 14px;font-size:14px;font-weight:800;display:none}
/* Help modal */
#hl{position:fixed;z-index:6;top:calc(var(--hh,52px) + 8px);left:50%;transform:translateX(-50%);width:min(520px,calc(100% - 24px));max-height:74vh;overflow:auto;background:var(--paper);border:2px solid var(--ink);padding:16px;display:flex;flex-direction:column;gap:14px}
#hl.h{display:none}#hl p{margin:0;font-size:15px}#hl h2{margin:0;font-size:17px;font-weight:800}
#hl section{display:flex;flex-direction:column;gap:6px;border-top:2px solid var(--ink);padding-top:10px}#hx{align-self:flex-end}
#hl a,.slide-main a{color:var(--ink);font-weight:500;text-decoration:underline;text-decoration-color:var(--accent);text-decoration-thickness:2px;text-underline-offset:3px}
@media (min-width:980px){#hl{display:grid;grid-template-columns:repeat(3,1fr);gap:22px 34px;width:min(1040px,calc(100% - 48px));padding:24px 28px 28px}
 #hx{grid-column:1/-1;justify-self:end}#hl p{font-size:16px;line-height:1.5}.ab{grid-column:1/-1}.ab p{max-width:74ch}}
</style>
</head>
<body class="l-open r-open">
<header id="hd">
  <div class="bl">
    <img class="logo" alt="ATDIGIT" src="data:image/png;base64,__LOGO_B64__">
    <span class="brand">UNSEEN BANANA</span>
    <span class="vb">v1.13</span>
  </div>
  <nav class="nav">
    <button id="bS" class="on" data-i="p1"></button>
    <button id="bM" class="on" data-i="p2"></button>
    <button id="bH" data-i="help"></button>
  </nav>
  <div class="tools">
    <button id="modeBtn" class="on"></button>
    <button id="lg">RU</button>
    <button id="th" data-i="theme"></button>
  </div>
</header>

<div id="hl" class="h">
  <button id="hx" class="sm" data-i="close"></button>
  <section><h2 data-i="h0t"></h2><p data-i="h0"></p></section>
  <section><h2 data-i="h1t"></h2><p data-i="h1"></p></section>
  <section><h2 data-i="h2t"></h2><p data-i="h2"></p></section>
  <section class="ab"><h2 data-i="h3t"></h2><p data-i="h3"></p><p><a href="https://banana.unseenengine.tech" target="_blank" rel="noopener">banana.unseenengine.tech</a> &middot; <a href="https://atdigit.unseenengine.tech" target="_blank" rel="noopener">atdigit.unseenengine.tech</a> &middot; <a href="https://www.youtube.com/@atdigit" target="_blank" rel="noopener">youtube.com/@atdigit</a></p></section>
</div>

<aside id="pS" class="pn l">
  <div class="top">
    <canvas class="bgd" id="d1"></canvas>
    <p class="sub" data-i="sub1"></p>
    <div class="actions"><button id="go" class="btn-red xl" data-i="go"></button></div>
  </div>
  <div class="kpis">
    <div class="kpi"><div class="kn" id="k1">01</div><div class="kl" data-i="k1"></div></div>
    <div class="kpi"><div class="kn" id="k2">27</div><div class="kl" data-i="k2"></div></div>
  </div>
  <div class="head"><h2 data-i="idxTitle"></h2></div>
  <div class="idx-list" id="idxList"></div>
</aside>

<main id="stage">
  <div id="stageScroll">
    <article class="slide-card" id="slideCard"></article>
  </div>
  <div class="slide-nav">
    <button id="prevBtn" data-i="prev"></button>
    <span id="navPos" style="font-weight:800;font-variant-numeric:tabular-nums">01 / 27</span>
    <button id="nextBtn" class="btn-red" data-i="next"></button>
  </div>
</main>

<aside id="pM" class="pn r">
  <p class="sub" data-i="sub2"></p>
  <div class="top">
    <canvas class="bgd" id="d2"></canvas>
    <div class="head"><h2 data-i="codeHead"></h2></div>
    <pre class="code" id="codeOut"></pre>
    <div class="actions">
      <button id="cpCode" class="sm" data-i="copyCode"></button>
      <button id="cpAgent" class="sm btn-red" data-i="copyAgent"></button>
    </div>
  </div>
  <div class="head"><h2 data-i="agentHead"></h2></div>
  <div class="ap-box" id="agentOut"></div>
  <div class="head"><h2 data-i="demoHead"></h2></div>
  <div id="keyConnectedBox" style="display:none;border:2px solid var(--accent);padding:10px 12px;background:var(--panel)">
    <strong id="keyConnTitle" style="color:var(--accent);display:block;font-size:14px;margin-bottom:4px"></strong>
    <span id="keyConnSub" class="sub" style="display:block;font-size:13px;margin-bottom:8px"></span>
    <div style="display:flex;gap:6px;flex-wrap:wrap">
      <button id="sideToggleDemo" class="sm" data-i="disconnect"></button>
      <button id="sideChangeKey" class="sm">Ввести ключ AI Studio</button>
    </div>
  </div>
  <div id="keyInputWrap">
    <p class="sub" data-i="demoNote"></p>
    <div class="key-row" style="margin-top:8px">
      <input id="apiKey" type="password" autocomplete="off" spellcheck="false" placeholder="AIza... (Google AI Studio)">
      <button id="saveKey" class="sm" data-i="connect"></button>
    </div>
  </div>
  <div class="sub" id="keyStatus"></div>
</aside>

<div class="toast" id="toast"></div>
<div id="cpModal">
  <div class="cp-card">
    <div style="display:flex;justify-content:space-between;align-items:center;gap:8px">
      <strong id="cpModalTitle" style="font-size:16px">Скопируй текст (Ctrl+C)</strong>
      <button id="cpModalClose" class="sm">Закрыть</button>
    </div>
    <p class="sub" id="cpModalHint">Нажми Ctrl+C (или Cmd+C) и вставь прямо в чат Google Antigravity.</p>
    <textarea id="cpModalText" readonly></textarea>
  </div>
</div>

<script>
const $=i=>document.getElementById(i);
const TX={
en:{p1:'Sections (27)',p2:'Code & Agent',help:'Help',theme:'Theme',close:'Close',
 sub1:'Interactive anthology of every Nano Banana 3 capability. Flip horizontally or jump to any case below.',
 go:'Next case',k1:'Current section',k2:'Total sections',idxTitle:'Anthology map',
 prev:'Previous',next:'Next section',
 sub2:'Every API capability is a plain switch. Copy the snippet or send the ready instruction to your Google Antigravity agent.',
 codeHead:'Official API snippet',copyCode:'Copy code',copyAgent:'Copy prompt for Antigravity',
 agentHead:'Ready agent instruction',demoHead:'Demo mode / Your API key',
 demoNote:'Demo mode works out of the box with visual examples. Paste your own Google AI Studio key only if you want to run live generations in your browser (RAM-only, direct to Google via x-goog-api-key header + strict CSP).',
 connect:'Connect API key',disconnect:'Switch to Demo',genBtn:'Generate',openCode:'Code & Agent prompt',
 modeDemo:'Demo',modeLive:'Live API',
 keyDemo:'Current mode: Demo (ready examples)',keyLive:'Current mode: Live API (key in session)',
 needKey:'Paste your Google AI Studio key in Section 03 to switch to Live API mode',
 copiedCode:'Code copied to clipboard!',copiedAgent:'Prompt copied! Paste into Google Antigravity chat',
 slotBefore:'Input / Before',slotAfter:'Output / After',slotPlaceholder:'Output / After (Placeholder)',slotReady:'Live sample attached',
 h0t:'Navigation',h0:'Use Left and Right arrow keys or the fixed buttons below the slide to flip through all 27 cards. Click any section in the left panel to jump directly.',
 h1t:'How to use without coding',h1:'Open the right panel, click "Copy prompt for Antigravity" on any card, and paste the instruction into Google Antigravity. Your agent will wire that exact Nano Banana 3 button into your app.',
 h2t:'Demo mode and privacy',h2:'Static client-only app with zero backend and zero bundled keys. Strict Content-Security-Policy allows network requests ONLY to generativelanguage.googleapis.com using the x-goog-api-key header. Full source code is open on GitHub.',
 h3t:'About ATDIGIT',h3:'Author: Andrew Turtsevych (ATDIGIT, atdigit.unseenengine.tech). Interactive guide and visual anthology for creators, designers, and 3D artists.'},
ru:{p1:'Разделы (27)',p2:'Код и Агент',help:'Справка',theme:'Тема',close:'Закрыть',
 sub1:'Полная интерактивная антология возможностей Nano Banana 3 для зрителей. Листай слайды или выбери нужный раздел ниже.',
 go:'Следующий раздел',k1:'Текущий раздел',k2:'Всего разделов',idxTitle:'Карта антологии',
 prev:'Назад',next:'Следующий раздел',
 sub2:'Каждая функция нейросети — это простая кнопка в скобках. Скопируй код или готовую инструкцию для агента в Google Antigravity.',
 codeHead:'Официальный фрагмент API',copyCode:'Скопировать код',copyAgent:'Скопировать для Antigravity',
 agentHead:'Инструкция для агента',demoHead:'Демо-режим / Твой API-ключ',
 demoNote:'По умолчанию включён безопасный Демо-режим. Свой ключ Google AI Studio вводи только для живых тестов: он живёт только в оперативной памяти вкладки и уходит строго на generativelanguage.googleapis.com (заголовок x-goog-api-key + жёсткий CSP).',
 connect:'Подключить API-ключ',disconnect:'Вернуться в Демо',genBtn:'Сгенерировать',openCode:'Код и промпт агенту',
 modeDemo:'Демо',modeLive:'API',
 keyDemo:'Текущий режим: Демо (готовые примеры)',keyLive:'Текущий режим: Живой API (ключ в памяти вкладки)',
 needKey:'Чтобы включить режим API, вставь свой ключ в Разделе 03',
 copiedCode:'Код скопирован в буфер!',copiedAgent:'Промпт скопирован! Вставь в чат Google Antigravity',
 slotBefore:'Исходник / До',slotAfter:'Результат / После',slotPlaceholder:'Результат / После (посадочное место)',slotReady:'Живой пример подключён',
 h0t:'Навигация',h0:'Листай все 27 карточек клавишами «Влево» и «Вправо» или фиксированными кнопками снизу. В левой панели можно мгновенно перейти на любой раздел.',
 h1t:'Как пользоваться без кода',h1:'Открой правую панель, нажми «Скопировать для Antigravity» на нужной карточке и вставь текст своему агенту — он сам встроит эту кнопку Nano Banana 3 в твоё приложение.',
 h2t:'Демо-режим и безопасность',h2:'Полностью статическая страница без бэкенда и встроенных ключей. Жёсткий Content-Security-Policy разрешает запросы ТОЛЬКО к generativelanguage.googleapis.com (ключ идёт в заголовке x-goog-api-key, а не в URL). Весь код открыт на GitHub.',
 h3t:'О проекте ATDIGIT',h3:'Автор: Андрей Турцевич (ATDIGIT, atdigit.unseenengine.tech). Открытая интерактивная антология Nano Banana 3 для дизайнеров, иллюстраторов и 3D-художников.'},
uk:{p1:'Розділи (27)',p2:'Код і Агент',help:'Довідка',theme:'Тема',close:'Закрити',
 sub1:'Повна інтерактивна антологія можливостей Nano Banana 3 для глядачів. Гортай слайди або обери потрібний розділ нижче.',
 go:'Наступний розділ',k1:'Поточний розділ',k2:'Усього розділів',idxTitle:'Мапа антології',
 prev:'Назад',next:'Наступний розділ',
 sub2:'Кожна функція нейромережі — це проста кнопка в дужках. Скопіюй код або готову інструкцію для агента в Google Antigravity.',
 codeHead:'Офіційний фрагмент API',copyCode:'Скопіювати код',copyAgent:'Скопіювати для Antigravity',
 agentHead:'Інструкція для агента',demoHead:'Демо-режим / Твій API-ключ',
 demoNote:'Типово увімкнено безпечний Демо-режим. Власний ключ Google AI Studio вставляй лише для живих тестів: він живе тільки в пам’яті вкладки та йде напряму до generativelanguage.googleapis.com (заголовок x-goog-api-key + суворий CSP).',
 connect:'Підключити API-ключ',disconnect:'Повернутися в Демо',genBtn:'Згенерувати',openCode:'Код і промпт агенту',
 modeDemo:'Демо',modeLive:'API',
 keyDemo:'Поточний режим: Демо (готові приклади)',keyLive:'Поточний режим: Живий API (ключ у пам’яті вкладки)',
 needKey:'Щоб увімкнути режим API, встав свій ключ у Розділі 03',
 copiedCode:'Код скопійовано!',copiedAgent:'Промпт скопійовано! Встав у чат Google Antigravity',
 slotBefore:'Початковий кадр / До',slotAfter:'Результат / Після',slotPlaceholder:'Результат / Після (посадкове місце)',slotReady:'Живий приклад підключено',
 h0t:'Навігація',h0:'Гортай усі 27 карток клавішами «Ліворуч» і «Праворуч» або фіксованими кнопками знизу. У лівій панелі можна миттєво перейти на будь-який розділ.',
 h1t:'Як користуватися без коду',h1:'Відкрий праву панель, натисни «Скопіювати для Antigravity» на потрібній картці та встав текст своєму агенту — він сам вбудує цю кнопку Nano Banana 3 у твій застосунок.',
 h2t:'Демо-режим і безпека',h2:'Повністю статична сторінка без бекенду та вбудованих ключів. Суворий Content-Security-Policy дозволяє запити ЛИШЕ до generativelanguage.googleapis.com через заголовок x-goog-api-key. Весь код відкритий на GitHub.',
 h3t:'Про проєкт ATDIGIT',h3:'Автор: Андрій Турцевич (ATDIGIT, atdigit.unseenengine.tech). Відкрита інтерактивна антологія Nano Banana 3 для дизайнерів, ілюстраторів і 3D-художників.'}};

const SLIDES=[
{num:'01',
 cat:{en:'01 // Introduction',ru:'01 // Введение',uk:'01 // Вступ'},
 title:{en:'Nano Banana 3 God Mode — Plain-Language Guide',ru:'Режим Бога Nano Banana 3 — понятный гид без кода',uk:'Режим Бога Nano Banana 3 — зрозумілий гід без коду'},
 lead:{en:'In the standard Gemini chat you only see a tiny fraction of Nano Banana 3. Behind the scenes, Google ships 20+ direct API switches — and you do not need to be a programmer to use them.',
       ru:'В обычном чате Gemini видна лишь верхушка айсберга. Под капотом Nano Banana 3 скрыто больше 20 прямых команд — и тебе не нужно учить программирование, чтобы ими пользоваться.',
       uk:'У звичайному чаті Gemini видно лише верхівку айсберга. Під капотом Nano Banana 3 приховано понад 20 прямих команд — і тобі не потрібно вчити програмування, щоб ними користуватися.'},
 facts:{
  en:['Every "coding" snippet in Google\'s official 89-cell notebook is simply a named button in brackets: task="svg_layering", task="upscale", background="transparent".','Three pillars set Nano Banana 3 apart: Layers (RGBA decomposition), Masks (hard & soft), and Vectors (editable layered SVG).','Copy any card\'s instruction and hand it to your agent in Google Antigravity — it builds the exact tool for you.'],
  ru:['Каждый «страшный» фрагмент кода из официального ноутбука Google на 89 ячеек — это обычная кнопка в скобках: task="svg_layering", task="upscale", background="transparent".','Три слона Nano Banana 3: Слои (разбивка на прозрачные RGBA-элементы), Маски (жёсткие и мягкие) и Векторы (многослойный SVG с живым текстом).','Выбери любую карточку, нажми «Сообщить агенту Antigravity» — и агент сам соберёт нужную кнопку в твоём приложении.'],
  uk:['Кожен фрагмент коду з офіційного блокнота Google на 89 комірок — це звичайна кнопка в дужках: task="svg_layering", task="upscale", background="transparent".','Три опори Nano Banana 3: Шари (розбивка на прозорі RGBA-елементи), Маски (жорсткі та м’які) і Вектори (багатошаровий SVG із живим текстом).','Обери будь-яку картку, натисни «Повідомити агенту Antigravity» — і агент сам збере потрібну кнопку у твоєму застосунку.']},
 labelA:'Кнопки в приложении = те же кнопки в API',
 labelB:'Три слона: Слои · Маски · Векторы',
 imgA:'__S01_A__',
 imgB:'__S01_B__',
 footA:'Один уровень сложности: в API кнопка просто записана строкой',
 footB:'Сгенерировано в Nano Banana 3 (Vertex AI)',
 slotA:'Чат Gemini (3 базовые кнопки) vs Режим Бога API (20+ команд)',
 slotB:'Коллаж «Три слона»: Прозрачные слои + Маска + Многослойный SVG',
 code:`# Все возможности Nano Banana 3 управляются простыми параметрами:
MODEL_ID = "gemini-nano-banana-3"
# 1. Прозрачный фон:     background="transparent"
# 2. Многослойный SVG:   task="svg_layering"
# 3. Апскейл 2K/4K/8K:   task="upscale"
# 4. Маска правки:       reference_type="mask"`,
 agent:'Собери простое веб-приложение на базе модели gemini-nano-banana-3, в котором скрытые параметры API выведены в понятные кнопки интерфейса (слои, маски, прозрачный фон, SVG и апскейл).'
},
{num:'02',
 cat:{en:'02 // Foundation',ru:'02 // Основа',uk:'02 // Основа'},
 title:{en:'What is Interactions API (in plain human language)',ru:'Что такое Interactions API (простыми словами)',uk:'Що таке Interactions API (простими словами)'},
 lead:{en:'Old generate_content worked like a one-shot photo booth: send prompt, get image, model forgets everything. Interactions API is a studio session with server-side memory.',
       ru:'Старый generate_content работал как одноразовый фотоавтомат: отправил запрос, получил картинку, модель всё забыла. Interactions API — это студийная сессия с памятью на сервере.',
       uk:'Старий generate_content працював як одноразовий фотоавтомат: надіслав запит, отримав картинку, модель усе забула. Interactions API — це студійна сесія з пам’яттю на сервері.'},
 facts:{
  en:['Every generation gets an interaction.id. To refine a detail, pass previous_interaction_id without re-uploading heavy images.','Supports background=True for heavy 4K/8K jobs, live thought streaming (stream=True), and direct cancel/delete control.','Existing generate_content integrations still work with gemini-nano-banana-3, so migration is optional.'],
  ru:['Каждая генерация получает свой interaction.id. Чтобы поправить деталь, передаёшь previous_interaction_id — не гоняя мегабайты картинок заново.','Поддерживает фоновый режим (background=True) для тяжёлых 4K/8K рендеров, потоковый вывод мыслей (stream=True), проверку статуса и отмену.','Старый generate_content тоже продолжает работать с gemini-nano-banana-3 — переходить на Interactions API можно постепенно.'],
  uk:['Кожна генерація отримує власний interaction.id. Щоб поправити деталь, передаєш previous_interaction_id без повторного завантаження важких зображень.','Підтримує фоновий режим (background=True) для важких 4K/8K рендерів, потоковий вивід думок (stream=True), перевірку статусу й скасування.','Старий generate_content також працює з gemini-nano-banana-3 — переходити можна поступово.']},
 labelA:'Шаг 1 // Turn 1 (создание сессии)',
 labelB:'Шаг 2 // previous_interaction_id',
 imgA:'__S02_A__',
 imgB:'__S02_B__',
 footA:'Базовый постер KOFFEE — сервер вернул interaction.id',
 footB:'Правка по ID: красный акцент #F0402A без искажения верстки',
 slotA:'Шаг 1: монохромный минималистичный постер KOFFEE',
 slotB:'Шаг 2: точечная правка цвета через previous_interaction_id',
 code:`# Шаг 1: создаём сессию с памятью на сервере
turn1 = client.interactions.create(
    model="gemini-nano-banana-3",
    input="Сделай минималистичный постер кофейни KOFFEE"
)
# Шаг 2: правим деталь по ID прошлой сессии
turn2 = client.interactions.create(
    model="gemini-nano-banana-3",
    input="Поменяй цвет акцента на красный #F0402A",
    previous_interaction_id=turn1.id
)`,
 agent:'Подключи в приложении Interactions API (client.interactions.create) для gemini-nano-banana-3, сохраняй interaction.id каждого шага и передавай previous_interaction_id для цепочки правок.'
},
{num:'03',
 cat:{en:'03 // Connection',ru:'03 // Подключение',uk:'03 // Підключення'},
 title:{en:'Connect your Google AI Studio key (or stay in Demo mode)',ru:'Подключи свой ключ Google AI Studio (или листай в Демо-режиме)',uk:'Підключи свій ключ Google AI Studio (або гортай у Демо-режимі)'},
 lead:{en:'Paste your Google AI Studio API key right here to unlock live "Generate" buttons on every section below. Without a key, every section works safely in Demo mode with ready visual examples.',
       ru:'Вставь свой ключ Google AI Studio прямо на этой странице, чтобы на каждом следующем разделе заработала кнопка «Сгенерировать». Без ключа всё руководство работает в безопасном Демо-режиме с готовыми примерами.',
       uk:'Встав свій ключ Google AI Studio просто на цій сторінці, щоб у кожному наступному розділі запрацювала кнопка «Згенерувати». Без ключа весь посібник працює у безпечному Демо-режимі з прикладами.'},
 isConnect:true,
 facts:{
  en:['Step 1: Open aistudio.google.com/apikey and create an API key (paid tier is required for Nano Banana 3).','Step 2: Paste the key above and click "Connect key" — it stays strictly in your browser session memory.','Step 3: Go to Section 04 and press "Generate" to run live calls straight from this guide.'],
  ru:['Шаг 1: Открой aistudio.google.com/apikey и создай ключ (для Nano Banana 3 нужен платный биллинг в AI Studio).','Шаг 2: Вставь ключ в поле выше (или подключи локальный Vertex AI прокси) — ключ хранится только в памяти текущей вкладки.','Шаг 3: Переходи к Разделу 04 и нажимай «Сгенерировать» прямо внутри карточек!'],
  uk:['Крок 1: Відкрий aistudio.google.com/apikey і створи ключ.','Крок 2: Встав ключ у поле вище — він зберігається лише в пам’яті вкладки.','Крок 3: Переходь до Розділу 04 і натискай «Згенерувати» прямо в картках!']},
 labelA:'Подключение API-ключа',
 imgA:'__S03_A__',
 footA:'Один ключ Google AI Studio открывает живую генерацию на всех карточках',
 slotA:'Подключение ключа Google AI Studio',
 slotB:'Интерактивная панель подключения ключа',
 code:`# Установка официального SDK Google:
# pip install --upgrade google-genai
from google import genai

# Подключение через свой ключ Google AI Studio:
client = genai.Client(api_key="ТВОЙ_КЛЮЧ_AI_STUDIO")
MODEL_ID = "gemini-nano-banana-3"`,
 agent:'Сделай в приложении экран настроек с безопасным полем для API-ключа Google AI Studio (хранить только в памяти сессии) и переключателем «Демо-режим / Живая генерация».'
},
{num:'04',
 cat:{en:'04 // Thinking',ru:'04 // Мысли модели',uk:'04 // Думки моделі'},
 title:{en:'Text-to-Image + Inspecting model thoughts',ru:'Генерация по тексту + подсмотреть мысли модели',uk:'Генерація за текстом + підглянути думки моделі'},
 lead:{en:'Nano Banana 3 is a thinking model: before rendering pixels, it plans lighting, typography, and layout. You can expose those intermediate thoughts directly in your interface.',
       ru:'Nano Banana 3 — думающая модель: перед отрисовкой пикселей она строит план композиции, света и шрифтов. В API эти промежуточные рассуждения можно вывести прямо на экран.',
       uk:'Nano Banana 3 — мисляча модель: перед малюванням пікселів вона будує план композиції, світла та шрифтів. В API ці проміжні міркування можна вивести просто на екран.'},
 facts:{
  en:['Set thinking_level to "medium" (fast) or "high" (complex scenes, dense text, strict physics).','Set thinking_summaries="auto" to read step.type == "thought" blocks (both text plans and draft images).','Every output carries an invisible SynthID watermark and C2PA Content Credentials.'],
  ru:['Уровень размышления thinking_level: "medium" для быстрой работы или "high" для сложных сцен, текста и физики.','Флаг thinking_summaries="auto" возвращает блоки step.type == "thought" — и текстовый план, и промежуточные эскизы.','Каждая картинка автоматически получает невидимую метку SynthID и метаданные C2PA.'],
  uk:['Рівень міркування thinking_level: "medium" для швидкої роботи або "high" для складних сцен, тексту й фізики.','Прапорець thinking_summaries="auto" повертає блоки step.type == "thought" — текстовий план і проміжні ескізи.','Кожна картинка автоматично отримує невидиму мітку SynthID і метадані C2PA.']},
 labelA:'Мысли модели (thinking_summaries="auto")',
 labelB:'Финальный рендер Nano Banana 3',
 canGenerate:true,
 thoughtA:[
   {t:'1. Plan editorial street scene',b:'Модель планирует композицию: совместить кинематографичные сумерки, мокрый асфальт и гигантские глянцевые надувные буквы «STYLE» вокруг силуэта с прозрачным зонтом.'},
   {t:'2. Deepen dusk and neon reflections',b:'Самокритика до финала: свет вышел слишком дневным — модель углубляет синий цвет сумерек, усиливает мадженту и бирюзу на мокром асфальте и разводит буквы по орбите.'},
   {t:'3. Verify letter sequence and atmosphere',b:'Финальная проверка орфографии: порядок букв S-T-Y-L-E подтверждён, прозрачность зонта и отражения проверены перед выдачей кадра.'}
 ],
 imgB:'__S04_B__',
 footA:'Реальная трассировка рассуждений из ответа API (thinking_level="high")',
 footB:'Живой рендер gemini-nano-banana-3 по этому запросу',
 prompt:'Уличное фото под дождём в сумерках, неоновые отражения на мокром асфальте, огромные белые глянцевые надувные буквы STYLE вокруг силуэта с прозрачным зонтом',
 demoVariants:[
  {
    prompt:'Уличное фото под дождём в сумерках, неоновые отражения на мокром асфальте, огромные белые глянцевые надувные буквы STYLE вокруг силуэта с прозрачным зонтом',
    imgB:'__S04_B__',
    thoughtA:[
      {t:'1. Plan editorial street scene',b:'Модель планирует композицию: совместить кинематографичные сумерки, мокрый асфальт и гигантские глянцевые надувные буквы «STYLE» вокруг силуэта с прозрачным зонтом.'},
      {t:'2. Deepen dusk and neon reflections',b:'Самокритика до финала: свет вышел слишком дневным — модель углубляет синий цвет сумерек, усиливает мадженту и бирюзу на мокром асфальте и разводит буквы по орбите.'},
      {t:'3. Verify letter sequence and atmosphere',b:'Финальная проверка орфографии: порядок букв S-T-Y-L-E подтверждён, прозрачность зонта и отражения проверены перед выдачей кадра.'}
    ]
  },
  {
    prompt:'Минималистичная архитектурная фотография в золотой час: кофемашина из матового титана на столе из травертина и парящая над ней матовая красная стеклянная сфера',
    imgB:'__S04_B_ALT__',
    thoughtA:[
      {t:'1. Design architectural scene and lighting',b:'Модель выстраивает баланс архитектурного минимализма и сюрреалистичного акцента: бетонные стены, тёплый травертин, вид на горы и титановая кофемашина.'},
      {t:'2. Refine architectural realism and lighting',b:'Самокритика материала: сфера сначала выглядела как резиновый мяч — модель заменяет материал на полупрозрачное матовое стекло с внутренним свечением.'},
      {t:'3. Revise machine geometry and shadow length',b:'Коррекция геометрии: модель убирает «бытовой пластик», делает строгие прямые грани из шлифованного титана и удлиняет тени закатного солнца.'}
    ]
  }
 ],
 slotA:'Уличное фото под дождём в сумерках, огромные белые надувные буквы STYLE вокруг силуэта с зонтом',
 slotB:'Финальный рендер Text-to-Image (сложная типографика + свет)',
 code:`interaction = client.interactions.create(
    model="gemini-nano-banana-3",
    input="Уличное фото под дождём, объёмные белые буквы STYLE вокруг силуэта",
    response_format=[
        interactions.TextResponseFormat(),
        interactions.ImageResponseFormat(aspect_ratio="3:2", image_size="2K"),
    ],
    generation_config=interactions.GenerationConfig(
        thinking_level="high", thinking_summaries="auto"
    ),
)`,
 agent:'Добавь генерацию по тексту на gemini-nano-banana-3 с выбором thinking_level (medium/high) и сворачиваемым блоком «Показать мысли модели» (thinking_summaries="auto").'
},
{num:'05',
 cat:{en:'05 // Image-to-Image',ru:'05 // Image-to-Image',uk:'05 // Image-to-Image'},
 title:{en:'Image-to-Image generation (1 photo or 2–6 references)',ru:'Генерация на основе картинки (Image-to-Image: 1 или 2–6 фото)',uk:'Генерація на основі зображення (Image-to-Image: 1 або 2–6 фото)'},
 lead:{en:'The core creative workflow of Nano Banana 3: upload 1 image (a photo, sketch, 3D grey-box render, or 1:1 UV map) OR 2–6 images together (for example, a 3D viewport screenshot + its 1:1 UV layout), keep exact proportions via Auto, and repaint materials, lighting, or style.',
       ru:'Главная базовая функция Nano Banana 3: загрузи 1 картинку (фото, эскиз, серый 3D-рендер или UV-карту 1:1) ИЛИ сразу 2–6 фото (например, скриншот 3D-модели + её квадратную UV-развёртку), сохрани точные пропорции через Auto и перерисуй материал, свет или стиль.',
       uk:'Головна базова функція Nano Banana 3: завантаж 1 зображення (фото, ескіз, 3D-рендер або UV-карту 1:1) АБО 2–6 фото (наприклад, скріншот 3D-моделі + її квадратну UV-розгортку), збережи точні пропорції через Auto і перемалюй матеріал, світло чи стиль.'},
 facts:{
  en:['1-image mode: upload a grey-box render, photo, or square 1:1 UV layout — Auto aspect ratio detects naturalWidth/naturalHeight so a 1024×1024 UV stays 1:1 without distortion.','2–6 image mode: pass both a 3D object screenshot AND its UV template (or product + moodboard) in one request so the model understands shape and layout together.','Quick tip for UV maps: always lock aspect_ratio="1:1" (or Auto), request "flat orthographic albedo, zero cast shadows, keep exact pixel positions", and pick 2K resolution.'],
  ru:['Режим 1 фото: загрузи серый 3D-рендер, набросок или квадратную UV-развёртку — переключатель Auto сам определит пропорции (например, 1024×1024 → 1:1) и не растянет картинку в 3:2.','Режим 2–6 фото: добавь сразу скриншот 3D-объекта + его UV-карту (или товар + референс материала) — оба файла уйдут в один запрос ImageContent.','Совет для UV-карт: ставь пропорции 1:1 (или Auto), разрешение 2K и проси «flat orthographic albedo, preserve exact 1:1 pixel coordinates, zero cast shadows».'],
  uk:['Режим 1 фото: завантаж сірий 3D-рендер, начерк або квадратну UV-розгортку — Auto сам визначить пропорції (наприклад, 1024×1024 → 1:1) без спотворення.','Режим 2–6 фото: додай скріншот 3D-об’єкта + його UV-карту — обидва файли підуть в один запит ImageContent.','Порада для UV-карт: обирай пропорції 1:1 (або Auto), роздільність 2K і додавай «flat orthographic albedo, zero cast shadows».']},
 canGenerate:true,
 allowUpload:true,
 isMultiRef:true,
 sendDefaultImg:true,
 hasFormatBar:true,
 defaultAspect:'auto',
 defaultSize:'2K',
 i2iPresets:[
  {label:'1 фото: материал / рендер',aspect:'auto',size:'2K',prompt:'Exact Image-to-Image material and lighting transformation of the uploaded image. Keep the exact camera angle, silhouette, geometry, and framing 100% identical. Transform the surface into brushed dark titanium, matte black anodized aluminum dials, one crimson-orange (#F0402A) accent ring, and realistic studio lighting.'},
  {label:'2 фото: 3D-вид + UV-карта (1:1)',aspect:'1:1',size:'2K',prompt:'Using the 3D object screenshot as a visual style reference and the square UV layout as the STRICT 1:1 pixel template, paint every single UV island in the exact original pixel coordinates (do NOT recenter, rescale, or crop). High-tech aerospace armor panels: brushed dark titanium, carbon-fiber hex weave, anodized gunmetal, CNC seams, glowing #F0402A and #00E5FF accent lines, micro-stencils. Flat orthographic albedo, zero cast shadows.'}
 ],
 labelA:'Вход: 1–6 фото (нажми «Загрузить 1–6 фото»)',
 labelB:'Выход: Image-to-Image с сохранением геометрии',
 imgA:'__S05_I2I_A__',
 imgB:'__S05_I2I_B__',
 footA:'Пример: серый clay-прототип камеры (замени своим фото или добавь 2–6 референсов)',
 footB:'Точная перерисовка материала в brushed titanium + #F0402A (угол и силуэт сохранены 1-в-1)',
 prompt:'Exact Image-to-Image material and lighting transformation of the uploaded image. Keep the exact camera angle, silhouette, geometry, and framing 100% identical. Transform the surface into brushed dark titanium, matte black anodized aluminum dials, one crimson-orange (#F0402A) accent ring, and realistic studio lighting.',
 slotA:'Вход: 1–6 изображений (фото, скетч, 3D-рендер или UV)',
 slotB:'Результат Image-to-Image',
 code:`# Универсальный Image-to-Image (1 или 2–6 изображений в одном запросе):
inputs = [interactions.ImageContent(data=b64, mime_type="image/png") for b64 in images_b64]
inputs.append(interactions.TextContent(
    text="Preserve exact geometry and 1:1 UV island coordinates. "
         "Repaint surface into brushed titanium with #F0402A accents."
))
interaction = client.interactions.create(
    model="gemini-nano-banana-3",
    input=inputs,
    response_format=interactions.ImageResponseFormat(
        aspect_ratio="1:1",   # "Auto" выбирает ближайший формат по загруженному фото!
        image_size="2K",
        mime_type="image/png",
    ),
)`,
 agent:'Добавь универсальный режим Image-to-Image с загрузкой 1–6 изображений, автоматическим определением aspect_ratio (Auto по naturalWidth/naturalHeight) и выбором размера 1K / 2K / 4K.'
},
{num:'06',
 cat:{en:'06 // Native Sizes',ru:'06 // Нативные размеры',uk:'06 // Нативні розміри'},
 title:{en:'Native generation sizes (1K / 2K / 4K) & canvas aspect ratios',ru:'Нативные размеры (1K / 2K / 4K) и пропорции холста',uk:'Нативні розміри (1K / 2K / 4K) та пропорції полотна'},
 lead:{en:'Generate directly at native 1K, 2K, or 4K resolution and choose exact canvas proportions (Auto from image, 1:1, 3:2, 4:3, 16:9, 9:16). Dedicated upscaling for any existing file is in Section 19.',
       ru:'На этом экране ты создаёшь кадр сразу в нужном нативном разрешении (1K, 2K или 4K) и с точными пропорциями холста (Auto по фото, 1:1, 3:2, 4:3, 16:9, 9:16). Отдельный апскейл готового файла без промпта — в Разделе 19.',
       uk:'На цьому екрані ти створюєш кадр одразу в потрібній нативній роздільності (1K, 2K або 4K) і з точними пропорціями полотна (Auto за фото, 1:1, 3:2, 4:3, 16:9, 9:16). Окремий апскейл готового файлу — у Розділі 19.'},
 facts:{
  en:['Auto aspect ratio matches your uploaded photo (e.g. 1:1 for square UV maps or avatars) so nothing gets stretched or cropped.','1K is fastest; 2K is Google\'s sweet spot for crisp text and micro-textures; 4K is built for large prints and tight 1:1 crops.','Both slots above show the EXACT same chameleon frame — the red box marks the 1:1 pixel crop shown on the right.'],
  ru:['Режим Auto автоматически считывает пропорции загруженного фото (например, 1:1 для квадратной UV-развёртки), чтобы картинка не искажалась и не обрезалась.','1K — самый быстрый черновик; 2K — оптимальный стандарт для чёткого текста и фактур; 4K — для печати и плотных кропов без мыла.','В обоих слотах выше — ОДИН И ТОТ ЖЕ хамелеон: красная рамка на кадре A показывает точную область кропа 1:1 справа.'],
  uk:['Режим Auto автоматично зчитує пропорції завантаженого фото (наприклад, 1:1 для квадратної UV-розгортки), щоб зображення не спотворювалося.','1K — швидкий чернетка; 2K — оптимальний стандарт для тексту й фактур; 4K — для друку та кропів.','В обох слотах вище — ОДИН І ТОЙ САМИЙ хамелеон: червона рамка ліворуч позначає точну область кропу праворуч.']},
 labelA:'Полный кадр (красная рамка = зона кропа 1:1)',
 labelB:'Точный 1:1 кроп глаза того же кадра',
 canGenerate:true,
 allowUpload:true,
 sendDefaultImg:false,
 hasFormatBar:true,
 defaultAspect:'3:2',
 defaultSize:'2K',
 imgA:'__S05_A__',
 imgB:'__S05_B__',
 footA:'Один исходный кадр (размер 2K) — красная рамка выделяет область проверки',
 footB:'Точная вырезка из красной рамки того же хамелеона (проверяй микрофактуру чешуек)',
 prompt:'National Geographic macro studio photograph of a turquoise panther chameleon perched on a mossy dark branch with glistening dew droplets on fine iridescent scales, crisp eye detail, shallow rainforest bokeh',
 slotA:'Полный кадр с выделенной зоной кропа',
 slotB:'Точный кроп 1:1 того же изображения',
 code:`interaction = client.interactions.create(
    model="gemini-nano-banana-3",
    input="Макрофотография бирюзового хамелеона на ветке со мхом",
    response_format=interactions.ImageResponseFormat(
        aspect_ratio="3:2",   # "1:1" | "3:2" | "4:3" | "16:9" | "9:16"
        image_size="2K",      # Нативно: "1K" | "2K" | "4K"
        mime_type="image/png",
    ),
)`,
 agent:'Сделай в интерфейсе выбор нативного разрешения (1K / 2K / 4K) и пропорций холста (Auto по загруженному фото, 1:1, 3:2, 4:3, 16:9, 9:16), чтобы при работе с квадратными изображениями (в т.ч. UV-картами) пропорции сохранялись 1-в-1.'
},
{num:'07',
 cat:{en:'07 // Alpha PNG',ru:'07 // Прозрачный фон',uk:'07 // Прозорий фон'},
 title:{en:'Native transparent background (Alpha PNG, no cutout hacks)',ru:'Нативный прозрачный фон (Alpha PNG без вырезания)',uk:'Нативний прозорий фон (Alpha PNG без вирізання)'},
 lead:{en:'A single switch generates objects directly on a true transparent alpha channel — not a white background that you have to cut out later.',
       ru:'Один параметр заставляет модель рисовать объект сразу на настоящем прозрачном фоне (альфа-канал PNG), а не на белой подложке, которую потом приходится вырезать.',
       uk:'Один параметр змушує модель малювати об’єкт одразу на справжньому прозорому тлі (альфа-канал PNG), а не на білій підкладці, яку потім доводиться вирізати.'},
 facts:{
  en:['Set background="transparent" with mime_type="image/png" to guarantee a true alpha channel.','Three modes exist: "transparent" (always alpha), "opaque" (always solid scene), and "auto" (model decides from prompt).','Handles semi-transparent glass, smoke, hair, stickers, icons, and game sprites cleanly.'],
  ru:['Задай background="transparent" и mime_type="image/png" — получишь гарантированный прозрачный альфа-канал.','Всего три режима: "transparent" (всегда прозрачный фон), "opaque" (всегда сплошной фон) и "auto" (модель решает сама).','Аккуратно сохраняет полупрозрачность стекла, дыма, волос — идеально для стикеров, иконок и спрайтов.'],
  uk:['Задай background="transparent" та mime_type="image/png" — отримаєш гарантований прозорий альфа-канал.','Усього три режими: "transparent" (завжди прозорий фон), "opaque" (завжди суцільний фон) та "auto" (модель вирішує сама).','Акуратно зберігає напівпрозорість скла, диму, волосся — ідеально для стікерів, іконок і спрайтів.']},
 labelA:'Стикер Alpha PNG (шахматка = прозрачность)',
 labelB:'Полупрозрачное стекло поверх цветного фона',
 canGenerate:true,
 imgA:'__S06_A__',
 imgB:'__S06_B__',
 clsA:'alpha-check',
 clsB:'alpha-poster',
 footA:'Настоящий альфа-канал (0..255) прямо из response_format.background="transparent"',
 footB:'Хрустальный флакон с полупрозрачными гранями поверх цветного градиентного фона',
 prompt:'Минималистичный хрустальный флакон-призма с красной крышкой на прозрачном фоне (background="transparent")',
 demoVariants:[
  {prompt:'Минималистичный хрустальный флакон-призма с красной крышкой на прозрачном фоне (background="transparent")',labelB:'Alpha PNG: хрустальный флакон на цветном фоне',footB:'Демо 1/2 · Полупрозрачное стекло поверх постера — нажми «Сгенерировать» для 2-го примера',imgB:'__S06_B__',clsB:'alpha-poster'},
  {prompt:'Минималистичная титановая дальномерная камера CH-RF01 с красным кольцом объектива (background="transparent")',labelB:'Alpha PNG: титановая камера на шахматке',footB:'Демо 2/2 · Настоящий альфа-канал PNG (0..255) — нажми «Сгенерировать» снова для флакона',imgB:'__S06_B_ALT__',clsB:'alpha-check'}
 ],
 slotA:'Стикер на прозрачной шахматке (Alpha PNG)',
 slotB:'Стеклянный объект поверх цветного постера',
 code:`interaction = client.interactions.create(
    model="gemini-nano-banana-3",
    input="Стикер взлетающей ретро-ракеты с аккуратным контуром",
    response_format=interactions.ImageResponseFormat(
        background="transparent",  # "transparent" | "opaque" | "auto"
        aspect_ratio="1:1",
        image_size="1K",
        mime_type="image/png",
    ),
)`,
 agent:'Добавь переключатель фона («Прозрачный PNG / Сплошной / Авто»), передающий параметр background в ImageResponseFormat, и показывай прозрачный результат на шахматной сетке.'
},
{num:'08',
 cat:{en:'08 // Grounding',ru:'08 // Живой интернет',uk:'08 // Живий інтернет'},
 title:{en:'Web Search & Image Search grounding inside generation',ru:'Подключение живого поиска (текст + картинки из Google)',uk:'Підключення живого пошуку (текст + зображення з Google)'},
 lead:{en:'Free web interfaces often block live search for image agents. In the API you explicitly turn on Google Web Search and Image Search so the model pulls fresh facts and real landmarks.',
       ru:'В бесплатных веб-интерфейсах поиск для генератора изображений часто отключён или ограничен. В режиме API ты явно включаешь Web Search и Image Search — и модель сама находит свежие факты, точные коды и реальные фото объектов.',
       uk:'У безкоштовних вебінтерфейсах пошук для генератора зображень часто вимкнений. У режимі API ти явно вмикаєш Web Search і Image Search — і модель сама знаходить свіжі факти та реальні фото об’єктів.'},
 facts:{
  en:['"web_search": pulls up-to-date events, product specs, weather, and exact color codes before drawing.','"image_search": fetches real visual references of a specific bridge, stadium, or device for documentary accuracy.','Combine both as search_types=["web_search", "image_search"] and inspect returned url_citation annotations for source attribution.'],
  ru:['"web_search": подтягивает актуальные новости, характеристики, погоду и точные цветовые коды до начала рисования.','"image_search": находит реальные фото конкретного моста, стадиона или гаджета для документальной точности.','Оба режима можно включить одновременно: search_types=["web_search", "image_search"], а список источников приходит в аннотациях url_citation.'],
  uk:['"web_search": підтягує актуальні новини, характеристики, погоду й точні коди кольорів до початку малювання.','"image_search": знаходить реальні фото конкретного моста, стадіону чи гаджета для документальної точності.','Обидва режими можна увімкнути одночасно, а джерела повертаються в аннотаціях url_citation.']},
 labelA:'Без поиска (абстрактный стальной мост)',
 labelB:'С Google Web + Image Search (реальный Lansdowne Bridge)',
 canGenerate:true,
 imgA:'__S07_A__',
 imgB:'__S07_B__',
 footA:'Без tools=[google_search] модель просто придумывает похожий мост',
 footB:'Живой поиск нашёл реальные башни Lansdowne Bridge (Суккур, 1889, река Инд)',
 prompt:'Акварельная иллюстрация реального моста Lansdowne Bridge в Суккуре (1889) на закате (web_search + image_search)',
 demoVariants:[
  {prompt:'Акварельная иллюстрация реального моста Lansdowne Bridge в Суккуре (1889) на закате (web_search + image_search)',labelB:'С Google Search: реальный Lansdowne Bridge (1889)',footB:'Демо 1/2 · Живой поиск нашёл реальные башни Lansdowne Bridge — нажми «Сгенерировать» для 2-го моста',imgB:'__S07_B__'},
  {prompt:'Акварельная иллюстрация реального моста Forth Bridge в Шотландии (1890) на закате (web_search + image_search)',labelB:'С Google Search: реальный Forth Bridge (1890)',footB:'Демо 2/2 · Живой поиск нашёл 3 красных ромба Forth Bridge (Шотландия) — нажми «Сгенерировать» снова',imgB:'__S07_B_ALT__'}
 ],
 slotA:'Генерация без поиска',
 slotB:'Генерация с web_search + image_search',
 code:`google_search = interactions.GoogleSearch(
    search_types=["web_search", "image_search"]
)
interaction = client.interactions.create(
    model="gemini-nano-banana-3",
    input="Акварельная иллюстрация реального моста Lansdowne Bridge",
    tools=[google_search],
    response_format=interactions.ImageResponseFormat(aspect_ratio="16:9"),
)`,
 agent:'Добавь два чекбокса «Поиск в сети» и «Поиск фото», передавая interactions.GoogleSearch(search_types=[...]) в tools, и выводи список найденных источников под картинкой.'
},
{num:'09',
 cat:{en:'09 // Video-to-Image',ru:'09 // Видео в картинку',uk:'09 // Відео в картинку'},
 title:{en:'Video-to-Image: 5 reasons to feed a video or YouTube URL',ru:'Видео в картинку: 5 задач, зачем модели смотреть ролик',uk:'Відео в картинку: 5 задач, навіщо моделі дивитися ролик'},
 lead:{en:'One of the most underrated features: pass a local MP4 or a direct YouTube link, and Nano Banana 3 analyzes the frames to synthesize brand-new visuals.',
       ru:'Одна из самых недооценённых фишек: ты передаёшь локальный MP4 или прямую ссылку на YouTube — и Nano Banana 3 смотрит кадры ролика, чтобы создать совершенно новое изображение.',
       uk:'Одна з найбільш недооцінених фішок: ти передаєш локальний MP4 або пряме посилання на YouTube — і Nano Banana 3 дивиться кадри ролика, щоб створити нове зображення.'},
 facts:{
  en:['1. Custom YouTube thumbnails directly from the finished video. 2. Topic infographics summarizing the whole clip.','3. Storyboards and comic strips from key scenes. 4. Character/style extraction into a clean poster. 5. Product hero shots pulled from a raw video review.'],
  ru:['1) Генерация обложки (thumbnail) прямо по готовому ролику. 2) Инфографика и визуальный конспект по всем темам видео.','3) Раскадровка (storyboard) или комикс по ключевым сценам. 4) Перенос персонажей и стиля из видео в постер. 5) Вытягивание товара из живого видеообзора в студийную рекламу.'],
  uk:['1) Генерація обкладинки (thumbnail) просто за готовим роликом. 2) Інфографіка та візуальний конспект за всіма темами відео.','3) Розкладання на кадри (storyboard) чи комікс. 4) Перенесення персонажів і стилю з відео у постер. 5) Витягування товару з відеоогляду в студійну рекламу.']},
 labelA:'Вход: YouTube-ролик или локальный MP4',
 labelB:'Выход: чистая редакционная инфографика по видео',
 canGenerate:true,
 hasVideoUrl:true,
 videoUrl:'https://youtu.be/vTMkn7pm74o',
 imgA:'__S08_A__',
 imgB:'__S08_B__',
 footA:'Модель сама анализирует ключевые кадры и речь из видео',
 footB:'Готовый визуальный конспект по темам ролика (1 запрос в API)',
 prompt:'Создай чистую минималистичную инфографику по главным темам этого YouTube-видео (Слои, Маски, Векторы)',
 slotA:'Вход: ссылка на YouTube-ролик или короткий клип MP4',
 slotB:'Выход: готовая инфографика по содержанию видео',
 code:`interaction = client.interactions.create(
    model="gemini-nano-banana-3",
    input=[
        interactions.VideoContent(
            uri="https://youtu.be/vTMkn7pm74o",
            mime_type="video/mp4",
        ),
        interactions.TextContent(
            text="Создай чистую инфографику по главным темам этого видео"
        ),
    ],
    response_format=interactions.ImageResponseFormat(mime_type="image/png"),
)`,
 agent:'Добавь режим «Видео в картинку» с полем для ссылки YouTube или загрузки MP4 и 5 пресетами кнопок: Обложка, Инфографика, Раскадровка, Постер персонажей, Студийный товар.'
},
{num:'10',
 cat:{en:'10 // Speed & Privacy',ru:'10 // Поток, фон и приватность',uk:'10 // Потік, фон і приватність'},
 title:{en:'Live streaming, background 8K queue, and private mode',ru:'Живой поток, фоновая очередь 8K и режим без сохранения',uk:'Живий потік, фонова черга 8K та режим без збереження'},
 lead:{en:'Three practical workflow switches that turn a slow script into a responsive studio app.',
       ru:'Три практических переключателя, которые превращают скрипт в отзывчивое студийное приложение без зависаний.',
       uk:'Три практичні перемикачі, які перетворюють скрипт на чутливий студійний застосунок без зависань.'},
 facts:{
  en:['stream=True: shows model thoughts in real time while the image renders.','background=True: launches heavy 4K/8K renders in the background; check status with get(id) or stop with cancel(id).','store=False: stateless private mode — nothing is saved on Google servers after the response returns.'],
  ru:['Живой поток (stream=True): пользователь сразу видит ход мыслей модели, не глядя на пустой экран.','Фоновая очередь (background=True): запускаешь пачку тяжёлых 4K/8K задач в фоне, проверяешь статус через get(id) или отменяешь через cancel(id).','Приватность без хранения (store=False): генерация не сохраняется на серверах Google.'],
  uk:['Живий потік (stream=True): користувач одразу бачить хід думок моделі, а не порожній екран.','Фонова черга (background=True): запускаєш важкі 4K/8K задачі у фоні, перевіряєш статус через get(id) або скасовуєш через cancel(id).','Приватність без збереження (store=False): генерація не зберігається на серверах Google.']},
 isQueue:true,
 labelA:'Очередь фоновых задач (background=True)',
 labelB:'Поток мыслей (stream=True) и приватность (store=False)',
 footA:'Кликай «Отменить» или «+ Новая 4K задача» прямо здесь',
 footB:'Переключатель store=False не сохраняет генерации на серверах Google',
 prompt:'Запустить фоновый 4K-рендер в очереди (background=True) с потоковым выводом мыслей (stream=True)',
 slotA:'Интерфейс очереди: 3 фоновых рендера 4K с кнопками «Статус» и «Отменить»',
 slotB:'Тумблер приватности (store=False) + потоковый вывод шагов генерации',
 code:`# Фоновая задача 4K (не блокирует интерфейс):
job = client.interactions.create(
    model="gemini-nano-banana-3", input=prompt, background=True,
    response_format=interactions.ImageResponseFormat(image_size="4K")
)
# Проверка, отмена или удаление с сервера:
status = client.interactions.get(id=job.id)
client.interactions.cancel(id=job.id)
client.interactions.delete(id=job.id)`,
 agent:'Добавь панель очереди фоновых задач (background=True) с кнопками «Проверить статус», «Отменить» (cancel) и тумблером приватности «Не сохранять на сервере» (store=False).'
},
{num:'11',
 cat:{en:'11 // Safety Controls',ru:'11 // Фильтры людей',uk:'11 // Фільтри людей'},
 title:{en:'People & public figures: how the safety switch really works',ru:'Люди и знаменитости: как на самом деле работает этот фильтр',uk:'Люди та знаменитості: як насправді працює цей фільтр'},
 lead:{en:'Important clarification: prominent_people is NOT a hack to bypass Google safety rules for home use. It is an extra guardrail for app developers.',
       ru:'Важное пояснение: параметр prominent_people — это НЕ «кнопка отключения цензуры для дома». Наоборот, это дополнительный корпоративный предохранитель для разработчиков приложений.',
       uk:'Важливе пояснення: параметр prominent_people — це НЕ «кнопка вимкнення цензури». Навпаки, це додатковий корпоративний запобіжник для розробників застосунків.'},
 facts:{
  en:['Google\'s core safety policies always apply. In API/Enterprise tiers, legitimate editorial depictions may be permitted by default, while prominent_people="block" lets developers strictly forbid photorealistic celebrities to avoid legal claims.','person_generation controls people in general: "allow_all", "allow_adult", or "allow_none" (strictly objects/landscapes).'],
  ru:['Базовые правила безопасности Google работают всегда. В API для бизнеса легитимные редакционные сценарии могут быть разрешены, а флаг prominent_people="block" позволяет разработчику жёстко заблокировать фотореалистичных знаменитостей, чтобы пользователи его сервиса не наделали дипфейков.','Флаг person_generation управляет людьми в кадре: "allow_all" (все), "allow_adult" (только взрослые) или "allow_none" (без людей).'],
  uk:['Базові правила безпеки Google діють завжди. В API для бізнесу легітимні редакційні сценарії можуть бути дозволені, а прапорець prominent_people="block" дає розробнику жорстко заблокувати фотореалістичних знаменитостей, щоб уникнути дипфейків.','Прапорець person_generation керує людьми в кадрі: "allow_all", "allow_adult" або "allow_none" (без людей).']},
 labelA:'Двухступенчатая схема безопасности API',
 labelB:'Результат с person_generation="allow_none"',
 canGenerate:true,
 imgA:'__S10_A__',
 imgB:'__S10_B__',
 footA:'Базовая политика Google работает всегда + поверх неё фильтр разработчика',
 footB:'Чистый коммерческий постер кроссовка — строго 0 людей в кадре',
 prompt:'Минималистичный рекламный постер футуристичного кроссовка на травертине (person_generation="allow_none")',
 demoVariants:[
  {prompt:'Минималистичный рекламный постер футуристичного кроссовка на травертине (person_generation="allow_none")',labelB:'Результат allow_none: постер кроссовка (0 людей)',footB:'Демо 1/2 · Строго 0 людей в кадре — нажми «Сгенерировать» для 2-го примера',imgB:'__S10_B__'},
  {prompt:'Минималистичный рекламный постер титановых студийных наушников T-01 на травертине (person_generation="allow_none")',labelB:'Результат allow_none: постер наушников T-01 (0 людей)',footB:'Демо 2/2 · Строго 0 людей в кадре — нажми «Сгенерировать» снова для кроссовка',imgB:'__S10_B_ALT__'}
 ],
 slotA:'Схема: Базовая политика Google -> Фильтр разработчика',
 slotB:'Рекламный постер строго без людей (allow_none)',
 code:`interaction = client.interactions.create(
    model="gemini-nano-banana-3",
    input="Рекламный постер новой коллекции кроссовок",
    response_modalities=["image", "text"],
    generation_config=interactions.GenerationConfig(
        image_config=interactions.ImageConfig(
            person_generation="allow_adult",  # allow_all | allow_adult | allow_none
            prominent_people="block",         # allow | block
        )
    ),
)`,
 agent:'Добавь в настройки безопасности приложения селекторы person_generation и prominent_people="block" для защиты коммерческого проекта от нежелательных генераций.'
},
{num:'12',
 cat:{en:'12 // Localization',ru:'12 // Перевод текста',uk:'12 // Переклад тексту'},
 title:{en:'Image text translation (pure prompt, no special button)',ru:'Перевод текста внутри картинки (чистый промпт без спецкнопки)',uk:'Переклад тексту всередині картинки (чистий промпт без спецкнопки)'},
 lead:{en:'Important note: there is no special translate=True API flag here. This is a specialized prompt workflow where Nano Banana 3 preserves exact fonts, lighting, and perspective.',
       ru:'Важное уточнение: отдельной кодовой кнопки translate=True в API нет. Это специализированный промпт-приём, который в третьей версии заработал с точным сохранением шрифтов, перспективы и фактуры.',
       uk:'Важливе уточнення: окремої кодової кнопки translate=True в API немає. Це спеціалізований промпт-прийом, який у третій версії запрацював із точним збереженням шрифтів, перспективи та фактури.'},
 facts:{
  en:['Feed any poster, street sign, packaging, or YouTube thumbnail + target language prompt.','Model rewrites only the typography while keeping curved surfaces, folds, and reflections intact.','Great for adapting one thumbnail design to English, Spanish, German, or Japanese channels in seconds.'],
  ru:['Передаёшь постер, упаковку, вывеску или обложку YouTube + промпт с целевым языком.','Модель перерисовывает только надписи, сохраняя изгибы мятого пакета, блики и стиль гарнитуры.','Идеально для мгновенной локализации обложек и рекламы на другие рынки.'],
  uk:['Передаєш постер, упаковку, вивіску чи обкладинку YouTube + промпт із цільовою мовою.','Модель перемальовує лише написи, зберігаючи вигини упаковки, відблиски та стиль гарнітури.','Ідеально для миттєвої локалізації обкладинок і реклами на інші ринки.']},
 labelA:'Исходник: изображение с текстом',
 labelB:'Результат: перевод текста с сохранением шрифта и света',
 canGenerate:true,
 allowUpload:true,
 sendDefaultImg:true,
 isTranslate:true,
 imgA:'__S11_A__',
 imgB:'__S11_B__',
 footA:'Оригинал: загрузи своё фото или тестируй на банке ALPINE ROAST',
 footB:'Image-to-Image перевод в Nano Banana 3 — шрифты, геометрия и тени сохраняются',
 prompt:'Translate ALL visible text in this uploaded image into Japanese, keeping the exact object, scene, fonts, metal reflections, lighting, and perspective identical.',
 slotA:'Исходник: фото с надписями на любом языке',
 slotB:'Результат: та же сцена с переведённым текстом',
 code:`# Отдельного флага API нет — работает специализированный промпт:
interaction = client.interactions.create(
    model="gemini-nano-banana-3",
    input=[
        interactions.ImageContent(data=image_b64, mime_type="image/png"),
        interactions.TextContent(
            text="Translate all text in this image from English to Japanese, "
                 "preserving exact fonts, colors, lighting, and perspective."
        ),
    ],
    response_format=interactions.ImageResponseFormat(mime_type="image/png"),
)`,
 agent:'Сделай кнопку «Локализовать картинку» с выбором языка из списка: отправляет текущее изображение в gemini-nano-banana-3 с готовым промптом перевода текста с сохранением типографики.'
},
{num:'13',
 cat:{en:'13 // Multi-Turn & Brand HEX',ru:'13 // Точный цвет и 5–10+ правок',uk:'13 // Точний колір і 5–10+ правок'},
 title:{en:'5–10+ sequential edits without drift + exact #HEX color matching',ru:'5–10+ правок подряд без «износа» картинки + точный цвет #HEX',uk:'5–10+ правок поспіль без «зносу» картинки + точний колір #HEX'},
 lead:{en:'Earlier models degraded after 3–4 edits. Nano Banana 3 locks character identity, room geometry, and exact brand #HEX colors across 5–10+ turns via previous_interaction_id.',
       ru:'Раньше после 3–4 правок картинка «плыла» и теряла резкость. Nano Banana 3 удерживает персонажа, геометрию сцены и точные брендовые цвета (#HEX) через 5–10+ последовательных итераций благодаря памяти сессии previous_interaction_id.',
       uk:'Раніше після 3–4 правок зображення «пливло» й втрачало різкість. Nano Banana 3 утримує персонажа, геометрію сцени та точні брендові кольори (#HEX) крізь 5–10+ послідовних ітерацій завдяки previous_interaction_id.'},
 facts:{
  en:['Multi-turn stability (5–10+ edits): chain steps with previous_interaction_id so the server preserves original structure instead of re-encoding pixels repeatedly.','Brand color precision: pass exact #HEX codes (e.g., #1626C7 or #F0402A) and font-family references directly in prompts for packaging, apparel, and UI.','Interactive history: store each turn\'s interaction.id in an undo timeline so designers can branch or roll back in one click.'],
  ru:['Устойчивость на дистанции 5–10+ правок: связывая шаги через previous_interaction_id, модель опирается на исходное состояние сессии на сервере и не «замыливает» детали при серии ревизий клиента.','Точное попадание в цвет по #HEX: указывай конкретный код из брендбука (например, #1626C7 или #F0402A) и название гарнитуры — модель перекрашивает только нужный элемент без сдвига палитры сцены.','Лента отката (Undo): сохраняй interaction.id каждого шага, чтобы в любой момент вернуться к удачной версии в 1 клик.'],
  uk:['Стійкість на дистанції 5–10+ правок: зв’язуючи кроки через previous_interaction_id, модель утримує стан сесії на сервері та не «замилює» деталі після 5–10 ревізій.','Точний колір за #HEX: передавай конкретний код брендбуку (#1626C7, #F0402A) та шрифт — модель перефарбовує лише потрібний елемент без зсуву палітри.','Стрічка історії: зберігай interaction.id кожного кроку для миттєвого відкату.']},
 labelA:'Шаг 1: персонаж держит сосну',
 labelB:'Шаг 2 (previous_interaction_id): цвет #F0402A без искажения',
 imgA:'__S12_A__',
 imgB:'__S12_B__',
 footA:'Базовый кадр сессии (interaction.id сохранён на сервере)',
 footB:'Заменён только предмет и задан точный #F0402A — поза, контур и фон #141414 сохранены',
 prompt:'Замени только зелёную сосну в руках персонажа на зонт цвета #F0402A, не меняя позу и фон',
 slotA:'Шаг 1: стартовый персонаж держит сосну',
 slotB:'Шаг 2: замена только сосны на зонт #F0402A',
 code:`turn1 = client.interactions.create(
    model="gemini-nano-banana-3",
    input="Спортивный логотип: персонаж держит сосну на тёмном фоне"
)
# Даже на 5-м и 10-м шаге геометрия и точный HEX-цвет не плывут:
turn2 = client.interactions.create(
    model="gemini-nano-banana-3",
    input="Замени только сосну на зонт точного цвета #F0402A, сохранив остальное 1-в-1.",
    previous_interaction_id=turn1.id
)`,
 agent:'Сделай в приложении историю шагов (timeline) на базе previous_interaction_id для 5–10+ правок без потери качества и добавь пипетку/поле ввода точного #HEX-цвета бренда.'
},
{num:'14',
 cat:{en:'14 // Masks & Interactive Edit',ru:'14 // Маски и интерактивный выбор',uk:'14 // Маски та інтерактивний вибір'},
 title:{en:'Hard & soft masks + interactive tap/doodle selection',ru:'Жёсткие и мягкие маски + интерактивные пометки и референс',uk:'Жорсткі та м’які маски + інтерактивні позначки й референс'},
 lead:{en:'Target an exact region using a binary mask, feathered soft mask, or simple doodles/arrows drawn straight over the image, and inject a product from a reference photo.',
       ru:'Выдели точную область чёрно-белой маской, мягкой растушёвкой (feather) или прямо нарисованной поверх кадра стрелкой/обводкой — и подставь конкретный товар с референсного фото.',
       uk:'Виділи точну ділянку чорно-білою маскою, м’яким розтушуванням або просто намальованою поверх кадру стрілкою/обведенням — і підстав конкретний товар із референсу.'},
 facts:{
  en:['Hard mask API: tag inputs via ImageMetadata with reference_type="base_image" and reference_type="mask" (lossless PNG, keep base at 2K or under; transparent base images are not supported, and masks pair per-turn).','Interactive / Soft-mask editing: annotate an image directly with taps, sketches, arrows, or bounding boxes to isolate one object without manual alpha cutouts; showcase apps also support batch editing up to 5 images at once.','Browser brush UI: your agent adds an HTML5 Canvas brush with size and feather sliders in 1 minute.'],
  ru:['Жёсткая маска: передай метки ImageMetadata — reference_type="base_image", reference_type="mask" (независимый PNG-файл, база до 2K). В отличие от координат текстом, нарисованная маска точно фиксирует границы на уровне пикселей — и её можно скачать отдельно!','Мягкая маска (Feather): ползунок мягкости (0–40 px) рисует плавный градиент прозрачности в PNG-маске (от белого к чёрному) для мягкого смешивания света и теней на краях.','Сброс к учебному примеру: в шапке слота A есть кнопка «↺ Исходник», а в верхней полосе слайда — «↺ Сбросить слайд», чтобы вернуть все правки к оригиналу.'],
  uk:['Жорстка маска: передай мітки ImageMetadata — reference_type="base_image", reference_type="mask" (lossless PNG, база до 2K; прозорі базові зображення не підтримуються) та фото-референс предмета.','Інтерактивні позначки (Soft mask): поверх кадру можна просто намалювати обведення або стрілку — модель локально змінить об’єкт зі світлом і тінями.','Пензель у браузері: агент за хвилину додасть HTML5 Canvas-пензель із налаштуванням м’якості.']},
 labelA:'Вход: базовое фото + кисть маски (нарисуй область)',
 labelB:'Результат: точечная замена внутри маски со светом и тенью',
 canGenerate:true,
 allowUpload:true,
 isMaskPaint:true,
 sendDefaultImg:true,
 imgA:'__S13_A__',
 imgB:'__S13_B__',
 footA:'Закрась кистью область правки (или загрузи своё фото — маска меняет только закрашенную зону)',
 footB:'Модель меняет только маску, сохраняя остальной кадр и свет',
 prompt:'Вставь матовую керамическую кружку цвета #F0402A строго в закрашенную область маски, сохранив весь остальной стол и естественный свет из окна',
 slotA:'Вход: Базовое фото + Маска (белая зона с мягким краем)',
 slotB:'Результат: Товар естественно вписан в зону маски',
 code:`interaction = client.interactions.create(
    model="gemini-nano-banana-3",
    input=[
        interactions.ImageContent(data=base_b64, mime_type="image/jpeg",
            annotations=[interactions.ImageMetadata(reference_type="base_image")]),
        interactions.ImageContent(data=mask_b64, mime_type="image/png",
            annotations=[interactions.ImageMetadata(reference_type="mask")]),
        interactions.ImageContent(data=ref_b64, mime_type="image/jpeg"),
        interactions.TextContent(text="Вставь предмет с референса в область маски."),
    ],
)`,
 agent:'Сделай поверх картинки Canvas-кисть для рисования маски (ползунки размера и мягкости/скругления края), конвертируй её в PNG и отправляй с reference_type="base_image" и reference_type="mask".'
},
{num:'15',
 cat:{en:'15 // Multi-Reference',ru:'15 // Множественные референсы',uk:'15 // Множинні референси'},
 title:{en:'Multiple reference images (virtual try-on & brand catalogs)',ru:'Множественные референсы (примерка образов и брендбук)',uk:'Множинні референси (примірка образів і брендбук)'},
 lead:{en:'Send 6 to 14 separate reference photos in a single request — model, boots, bag, jacket, pants, and style guide — and compose one consistent studio shot.',
       ru:'Отправь сразу от 6 до 14 отдельных фото в одном запросе — модель, обувь, сумку, куртку, брюки и стиль фона — и получи цельную студийную композицию.',
       uk:'Надішли одразу від 6 до 14 окремих фото в одному запиті — модель, взуття, сумку, куртку, штани та стиль фону — і отримай цілісну студійну композицію.'},
 facts:{
  en:['Simply pass an array of ImageContent blocks followed by one TextContent prompt explaining how to combine them.','Preserves character identity, garment textures, logos, and color palettes across a full catalog series.'],
  ru:['Просто передаёшь массив блоков ImageContent и один текстовый промпт, как их соединить.','Сохраняет черты персонажа, фактуры одежды, логотипы и палитру для целой серии карточек товаров или обложек.'],
  uk:['Просто передаєш масив блоків ImageContent і один текстовий промпт, як їх поєднати.','Зберігає риси персонажа, фактури одягу, логотипи та палітру для цілої серії карток товарів чи обкладинок.']},
 labelA:'Вход: набор фото-референсов (2–6 изображений)',
 labelB:'Результат: единый кадр со всеми референсами',
 canGenerate:true,
 allowUpload:true,
 isMultiRef:true,
 sendDefaultImg:true,
 hasFormatBar:true,
 defaultAspect:'auto',
 defaultSize:'2K',
 imgA:'__S14_A__',
 imgB:'__S14_B__',
 footA:'Загрузи 2–6 отдельных фото (модель, одежда, предмет, фон) — все уйдут в один запрос',
 footB:'Все переданные референсы объединены в одну консистентную сцену',
 prompt:'Combine the person, outfit items, and setting from ALL uploaded reference images into one cohesive editorial studio photograph while preserving faces, logos, and textures.',
 slotA:'Вход: 6 отдельных фото-референсов',
 slotB:'Результат: Единый журнальный кадр',
 code:`inputs = [interactions.ImageContent(uri=u, mime_type="image/jpeg") for u in ref_urls]
inputs.append(interactions.TextContent(
    text="Собери образ из всех референсов на модели в стиле журнального коллажа."
))
interaction = client.interactions.create(
    model="gemini-nano-banana-3", input=inputs
)`,
 agent:'Добавь в приложение панель «Галерея референсов» (перетаскивание до 10 картинок), которые передаются списком ImageContent в один запрос gemini-nano-banana-3.'
},
{num:'16',
 cat:{en:'16 // RGBA Layer Decomposition',ru:'16 // Разбивка на слои RGBA',uk:'16 // Розбивка на шари RGBA'},
 title:{en:'Image decomposition: split any flat photo into RGBA layers',ru:'Разбивка на слои: раскладываем плоскую картинку на RGBA',uk:'Розбивка на шари: розкладаємо плоску картинку на RGBA'},
 lead:{en:'Layer decomposition needs NO special API flag and works in ANY Nano Banana 3 interface (Gemini, Flow, API, or your own app): send a clean decomposition prompt and Nano Banana 3 returns an inpainted background plus transparent RGBA layers.',
       ru:'Разбивка на слои НЕ требует спецфлага API и работает в ЛЮБОМ интерфейсе с Nano Banana 3 (Gemini, Flow, API или твоё приложение): передаёшь короткий промпт декомпозиции — и модель возвращает чистый дорисованный фон плюс отдельные прозрачные RGBA-слои.',
       uk:'Розбивка на шари не потребує спецпрапорця API й працює в будь-якому інтерфейсі з Nano Banana 3: передаєш промпт декомпозиції — і модель повертає чисте домальоване тло та окремі прозорі RGBA-шари.'},
 isAcetate:true,
 facts:{
  en:['Works everywhere via pure prompt: send "Decompose the layers in this image. Display only each individual layer." — in the API read all returned image blocks from interaction.steps (model_output).','Visual example above (from Google AI Studio\'s Acetate viewer): Z3 Frosted branch -> Z2 Snowboarder -> Z1 Snow spray -> Z0 Inpainted Alpine background.','Copy the ready prompt below to test decomposition in any Nano Banana 3 tool, or open the Acetate viewer in a new tab to inspect Z-layers interactively.'],
  ru:['Работает везде через обычный промпт: скопируй промпт выше и используй в Gemini, Flow или своём API-приложении (в API все PNG-слои приходят в interaction.steps).','На скриншоте выше показан наглядный разбор Z-слоёв: Z3 ветка → Z2 сноубордист → Z1 снежная пыль → Z0 полностью дорисованный горный фон.','При желании можно открыть в новой вкладке визуальный просмотрщик слоёв Acetate в Google AI Studio, чтобы просто покрутить пример Z0–Z3.'],
  uk:['Працює скрізь через звичайний промпт: скопіюй промпт нижче та використовуй у Gemini, Flow чи власному API-застосунку.','На прикладі вище показано розбір Z0–Z3 із повністю домальованим фоном.','За бажанням можна відкрити переглядач шарів Acetate у новій вкладці.']},
 labelA:'Исходник: плоское фото (1 слой)',
 labelB:'Результат: 4 отдельных прозрачных RGBA-слоя (Z0–Z3)',
 imgA:'__S15_A__',
 imgB:'__S15_B__',
 footA:'Обычное плоское изображение на входе',
 footB:'Z3 Ветка · Z2 Сноубордист · Z1 Снежная пыль · Z0 Дорисованный фон',
 prompt:'Decompose the layers in this image. Display only each individual layer.',
 slotA:'Acetate: плоский кадр с выделением объекта',
 slotB:'Acetate Explode 100: 4 точных прозрачных слоя',
 code:`interaction = client.interactions.create(
    model="gemini-nano-banana-3",
    input=[
        interactions.ImageContent(data=image_b64, mime_type="image/png"),
        interactions.TextContent(
            text="Decompose the layers in this image. Display only each individual layer."
        ),
    ],
    response_format=[interactions.TextResponseFormat(), interactions.ImageResponseFormat(mime_type="image/png")],
    generation_config=interactions.GenerationConfig(thinking_level="high"),
)`,
 agent:'Сделай кнопку «Разбить на слои (RGBA)» в стиле Acetate: отправляет фото с промптом декомпозиции, раскладывает полученные PNG по Z-слоям с ползунком Explode 0..100, включением/скрытием слоёв и выгрузкой в ZIP.'
},
{num:'17',
 cat:{en:'17 // Editable SVG',ru:'17 // Многослойный SVG и <text>',uk:'17 // Багатошаровий SVG і <text>'},
 title:{en:'SVG Layering: PSD-level layers + live editable <text> in one SVG',ru:'Многослойный SVG: слои уровня PSD и живой <text> в одном файле',uk:'Багатошаровий SVG: шари рівня PSD і живий <text> в одному файлі'},
 lead:{en:'One flag — task="svg_layering" — returns a self-contained SVG (image/svg+xml) with named groups, embedded transparent PNG layers, and live editable <text> elements.',
       ru:'Один флаг — task="svg_layering" — возвращает самодостаточный файл .svg (image/svg+xml) с именованными группами слоёв, встроенными прозрачными PNG и живым редактируемым текстом <text>.',
       uk:'Один прапорець — task="svg_layering" — повертає самодостатній файл .svg (image/svg+xml) з іменованими групами шарів, вбудованими прозорими PNG і живим редагованим текстом <text>.'},
 facts:{
  en:[
    'How many layers does Nano Banana 3 create & can you control the count? Google\'s API has NO numeric max_layers parameter — the model determines semantic layer count automatically from scene complexity (typically 3–6 layers in practice: background, midground, 1–3 subjects, and text). You can guide grouping in the prompt (e.g. "split into 3 layers: background, car, foreground"), whereas requesting 15+ micro-layers is not guaranteed and minor objects get merged.',
    'How to get live editable <text> vs pure vector <path>: list exact titles/subtitles in your prompt + pass task="svg_layering" so text lands in editable <text> tags while complex artwork stays in transparent raster <image> layers. Need 100% pure Bezier <path> logos/icons? Request raw <svg> code in text mode (response_modalities=["text"]).',
    '3 ready prompts below (Text->SVG, Image->SVG Layers, Editable <text> Cover) + live Explode 3D & downloadable .svg! Illustrator v25 fix: replace SVG 2 href="data:..." with xlink:href=.'
  ],
  ru:[
    'Сколько слоёв делает Nano Banana 3 и можно ли задать их число? Числового параметра max_layers в API Google НЕТ — модель сама решает, сколько смысловых слоёв выделить по сложности сцены (на практике обычно 3–6 слоёв: фон, средний план, 1–3 главных объекта и текст). Укрупнить или направить разбивку можно словами в промпте («разбей на 3 слоя: фон, персонаж, передний план»), но если попросить «15 слоёв», гарантии нет — мелкие детали всё равно объединятся.',
    'Как получить живой <text> и делает ли модель чистый вектор <path>? В task="svg_layering" сложные рисунки и фото всегда идут прозрачными PNG-слоями (<image>), а текст, который ты явно указал в промпте, ложится в настоящие редактируемые теги <text>. Если нужен 100% чистый вектор из кривых <path> (логотип, иконка, схема) — проси SVG-код в текстовом режиме response_modalities=["text"].',
    'Выше доступны 3 реальных режима task="svg_layering": 1) Из текста → SVG с нуля и живым <text> (без фото), 2) Из твоего фото → только слои SVG, 3) Из твоего фото → слои SVG + твой редактируемый <text>.'
  ],
  uk:[
    'Скільки шарів робить Nano Banana 3? Числового параметра max_layers в API немає — модель сама визначає кількість за складністю сцени (зазвичай 3–6 шарів). Керувати групуванням можна в промпті («розбий на 3 шари»), але запит «15 шарів» не гарантований.',
    'У task="svg_layering" складні ілюстрації йдуть PNG-шарами (<image>), а вказаний у промпті текст — живими тегами <text>. Для 100% чистого вектора (<path>) проси код SVG у режимі response_modalities=["text"].',
    'Нижче — 3 готові промпти для копіювання, Explode 3D і завантаження .svg! Для Illustrator v25 заміни href= на xlink:href=.'
  ]},
 isSvgLayers:true,
 canGenerate:true,
 allowUpload:true,
 sendDefaultImg:true,
 apiTask:'svg_layering',
 labelA:'Исходник: акварель «Девушка и кот в машине»',
 labelB:'Интерактивные 5 слоёв из реального nb3_car_cat_0.svg',
 imgA:'__S16_A__',
 footA:'Один плоский JPG-файл (загрузи свой или тестируй на акварели)',
 footB:'Кликай слои, двигай Explode 3D или нажми «Сгенерировать» для живого SVG (task="svg_layering")',
 prompt:'Convert this illustration into a layered SVG (task="svg_layering") with separate background, subject layers, and editable <text> headline "CITY DRIVE" and subtitle "ISSUE 04".',
 svgLayers:[
  {id:'bg',name:'1 · Город (фон)',src:'__S16_L4__'},
  {id:'int',name:'2 · Салон',src:'__S16_L0__'},
  {id:'cat',name:'3 · Кот',src:'__S16_L1__'},
  {id:'woman',name:'4 · Девушка',src:'__S16_L2__'},
  {id:'car',name:'5 · Кузов',src:'__S16_L3__'}
 ],
 slotA:'Исходник: акварель «Девушка и кот в машине»',
 slotB:'Живой результат nb3_car_cat_0.svg: 5 именованных слоёв',
 code:`# Чтобы получить редактируемый <text> в SVG, просто укажи нужные надписи в промпте + task="svg_layering":
interaction = client.interactions.create(
    model="gemini-nano-banana-3",
    input=[
        interactions.ImageContent(data=source_b64, mime_type="image/png"),
        interactions.TextContent(
            text="Сделай журнальную обложку в SVG с живым редактируемым заголовком "
                 "'CITY DRIVE' и подзаголовком 'ISSUE 04', разложи иллюстрацию на слои."
        ),
    ],
    response_modalities=["text", "image"],
    generation_config=interactions.GenerationConfig(
        image_config=interactions.ImageConfig(
            aspect_ratio="4:3", image_size="1K", task="svg_layering"
        )
    ),
)`,
 agent:'Добавь кнопку «Экспорт в многослойный SVG» (task="svg_layering"): сохраняй .svg, показывай чекбоксы видимости и Explode 3D для каждой группы <g id="...">, редактор <text> и кнопку «Очистить C2PA для Adobe Illustrator».'
},
{num:'18',
 cat:{en:'18 // SVG Scene-Aware Effects',ru:'18 // Scene-Aware эффекты в SVG',uk:'18 // Scene-Aware ефекти в SVG'},
 title:{en:'Wrapping text, crystal refraction & adaptive light in live SVG (task="svg_layering")',ru:'Обтекание складок, преломление текста и свет внутри SVG (task="svg_layering")',uk:'Обтікання складок, заломлення тексту й світло всередині SVG (task="svg_layering")'},
 lead:{en:'Each example in DeepMind\'s "Vector graphics" showcase is its own standalone .svg built by gemini-nano-banana-3 via task="svg_layering". Below the reference slots is a live ATDIGIT PRISM crystal-rook SVG you can move, edit, refract, and download right now!',
       ru:'Каждый из 6 примеров в разделе «Vector graphics» на сайте DeepMind — это ОТДЕЛЬНЫЙ .svg-файл, который целиком генерирует сама модель gemini-nano-banana-3 по параметру task="svg_layering". Скриншоты DeepMind сверху остаются нетронутыми, а в большом окне под ними уже загружен наш авторский SVG PRISM — двигай слои, меняй текст и скачивай!',
       uk:'Кожен із 6 прикладів у розділі «Vector graphics» на DeepMind — це ОКРЕМИЙ .svg-файл, який генерує сама модель gemini-nano-banana-3 за параметром task="svg_layering". У великому вікні під референсами вже завантажений наш авторський SVG PRISM — рухай шари, редагуй текст і завантажуй!'},
 isSvgEffectsLab:true,
 canGenerate:true,
 allowUpload:true,
 hideDownload:true,
 apiTask:'svg_layering',
 svgPresets:[
  {id:'prism',label:'Хрустальная ладья (PRISM — преломление)',prompt:'Create a dark editorial layered SVG with giant bold white editable SVG <text> "PRISM" centered behind a translucent faceted dark-crystal chess rook foreground group <g> that refracts and disperses the letters passing behind the glass via embedded normal-map <feDisplacementMap> and subtle RGB channel shift.'},
  {id:'pouch',label:'Крафтовый пакет (SOLAR ROAST — складки)',prompt:'Create a layered SVG of a matte olive-green crumpled coffee bean pouch centered on a warm limestone studio backdrop. Put bold cream-white editable SVG <text> "SOLAR ROAST" wrapped across the pouch folds using embedded surface mask and <feDisplacementMap> displacement shading.'},
  {id:'lamp',label:'Настольная лампа (адаптивный свет)',prompt:'Create an interactive layered SVG architect desk interior on warm terracotta walls with a sketchbook, brass pens, and a glowing brass banker desk lamp as an independent movable <g> group paired with warm wall glow and desk shadow masks.'},
  {id:'can',label:'Матовая банка (KINETIC — по цилиндру)',prompt:'Create a studio product layered SVG of a condensation-covered matte coral-terracotta metallic energy drink can on a dark slate backdrop, with crisp live editable SVG <text> "KINETIC" wrapped seamlessly around the curved cylindrical can body.'}
 ],
 facts:{
  en:[
    'Each DeepMind card is a separate .svg generated by task="svg_layering": Nano Banana 3 itself builds <defs> groups, surface masks, normal maps (<feImage>), and <feDisplacementMap> inside the SVG.',
    '1. Glass refraction (our PRISM rook lab above): <use href="#title-prism"> sits in two masked passes — sharp outside the crystal, and warped through an embedded normal-map <feDisplacementMap> + RGB chromatic dispersion inside the glass silhouette.',
    '2. Fold wrapping (SOLAR ROAST) & Adaptive light (Lamp): the model embeds surface displacement maps for folds or separates light emitters + glow masks into movable <g> groups.',
    'In the big SVG window above you can move both text and foreground crystal groups together with their optical refraction masks, edit <text>, generate brand-new SVGs from our 4 presets, and export .svg (Standard / Illustrator v25).'
  ],
  ru:[
    'Каждый пример генерируется как отдельный .svg через task="svg_layering": модель САМА создаёт <g>-группы внутри <defs>, маски силуэтов, карты нормалей (<feImage>) и фильтры преломления (<feDisplacementMap>).',
    '1. Преломление через хрусталь (стенд PRISM выше): <use href="#title-prism"> рендерится в два прохода — чётко снаружи ладьи и с оптическим сдвигом + RGB-дисперсией сквозь встроенную normal-map внутри маски фигуры.',
    '2. Текст по складкам (SOLAR ROAST) и адаптивный свет (Лампа): в первом случае к тексту применяется встроенная карта нормалей складок, во втором — лампа вынесена в <g> со связанными масками тени и свечения.',
    'В большом окне выше уже загружен наш авторский SVG PRISM: двигай текст или ладью (маска преломления смещается вместе со стеклом!), меняй буквы, тестируй 4 оригинальных пресета и скачивай .svg!'
  ],
  uk:[
    'Кожен приклад генерується як окремий .svg через task="svg_layering": модель САМА створює <g>-групи всередині <defs>, маски, карти нормалей і фільтри <feDisplacementMap>.',
    '1. Заломлення крізь кришталь (стенд PRISM вище): <use href="#title-prism"> рендериться у два проходи — чітко ззовні та з оптичним викривленням + RGB-дисперсією всередині скла.',
    '2. Текст по складках (SOLAR ROAST) і світло (Лампа): модель вбудовує карти нормалей складок або окрему групу джерела світла з градієнтами.',
    'У великому вікні вище вже завантажено авторський SVG PRISM: рухай шари разом із маскою заломлення, редагуй <text> і завантажуй .svg!'
  ]},
 labelA:'Референсы DeepMind (не заменяются при генерации)',
 labelB:'Референсы DeepMind: примеры возможностей Vector Graphics',
 imgA:'__S17_FX_A__',
 imgB:'__S17_FX_B__',
 footA:'Скриншоты с deepmind.google — для визуального ориентира',
 footB:'Новые генерации и готовый авторский PRISM работают в отдельном окне ниже!',
 prompt:'Create a dark editorial layered SVG with giant bold white editable SVG <text> "PRISM" centered behind a translucent faceted dark-crystal chess rook foreground group <g> that refracts and disperses the letters passing behind the glass via embedded normal-map <feDisplacementMap> and subtle RGB channel shift.',
 slotA:'DeepMind showcase: Editable text & Adaptive lighting',
 slotB:'DeepMind showcase: Refraction, Shadows, Wrapping & Layers',
 code:`# Каждый из эффектов генерируется напрямую параметром task="svg_layering":
interaction = client.interactions.create(
    model="gemini-nano-banana-3",
    input=[
        interactions.TextContent(
            text="Create a dark editorial layered SVG with giant bold white editable "
                 "<text> 'PRISM' centered behind a translucent faceted dark-crystal chess "
                 "rook <g> that refracts the letters via normal-map <feDisplacementMap>."
        ),
    ],
    response_modalities=["text", "image"],
    generation_config=interactions.GenerationConfig(
        image_config=interactions.ImageConfig(
            aspect_ratio="4:3", image_size="1K", task="svg_layering"
        )
    ),
)`,
 agent:'Сделай отдельное большое окно SVG-стенда под слотами референсов: предзагружай готовый .svg (task="svg_layering"), двигай <defs> > <g> группы синхронно с масками и <feImage> фильтров преломления, редактируй <text> и скачивай .svg (Standard и Illustrator v25).'
},
{num:'19',
 cat:{en:'19 // Upscale',ru:'19 // Апскейл 2K / 4K / 8K',uk:'19 // Апскейл 2K / 4K / 8K'},
 title:{en:'Image Upscaling: 2K / 4K / 8K for ANY photo or 3D render',ru:'Прямой апскейл до 2K / 4K / 8K для любой картинки',uk:'Прямий апскейл до 2K / 4K / 8K для будь-якої картинки'},
 lead:{en:'Unlike native generation (Section 06), task="upscale" takes ANY existing image — an old photo, a screenshot, or a Blender render — and reconstructs crisp 2K, 4K, or 8K detail.',
       ru:'В отличие от нативной генерации (Раздел 06), команда task="upscale" берёт ЛЮБУЮ картинку — старое фото, скриншот, чужую генерацию или рендер из Blender — и достраивает детализацию до 2K, 4K или 8K.',
       uk:'На відміну від нативної генерації (Розділ 06), команда task="upscale" бере БУДЬ-ЯКУ картинку — старе фото, скріншот чи рендер із Blender — і добудовує деталізацію до 2K, 4K або 8K.'},
 canGenerate:true,
 allowUpload:true,
 sendDefaultImg:true,
 apiTask:'upscale',
 isUpscale:true,
 facts:{
  en:['Strict API rule: task="upscale" accepts ONLY image input with NO text prompt (sending any text causes INVALID_ARGUMENT).','Critical API rule: for 8K upscaling, input must already be >= ~2K (upscale tiny inputs to 2K first, then optionally run a second pass to 8K).'],
  ru:['Важное правило API: команда task="upscale" принимает СТРОГО изображение БЕЗ текстового промпта — поэтому здесь только выбор фото и размера (2K / 4K).','Правило для 8K: для 8K входной файл должен быть не меньше ~2K; мелкие фото сначала поднимаем до 2K, и уже при желании вторым проходом до 8K.'],
  uk:['Важливе правило API: команда task="upscale" приймає ЛИШЕ зображення БЕЗ текстового промпту — тому тут лише вибір фото й розміру (2K / 4K).','Правило для 8K: вхідний файл має бути щонайменше ~2K; дрібні фото спочатку піднімаємо до 2K, а за потреби другим кроком — до 8K.']},
 labelA:'Вход: загрузи любое фото или используй тестовый кадр',
 labelB:'Выход task="upscale": повышение чёткости и деталей',
 imgA:'__S17_A__',
 imgB:'__S17_B__',
 footA:'Любое фото низкого разрешения на входе (нажми «Загрузить фото» сверху)',
 footB:'Результат task="upscale" строго для загруженного тобой кадра (2K / 4K)',
 prompt:'',
 slotA:'Вход: размытое фото низкого разрешения',
 slotB:'Выход task="upscale": чёткая микрофактура',
 code:`# Универсальный апскейл — текстовый промпт НЕ нужен! Работает для любого фото:
interaction = client.interactions.create(
    model="gemini-nano-banana-3",
    input=[interactions.ImageContent(data=image_b64, mime_type="image/jpeg")],
    response_format=interactions.ImageResponseFormat(image_size="2K"),
    generation_config=interactions.GenerationConfig(
        image_config=interactions.ImageConfig(task="upscale")
    ),
)`,
 agent:'Добавь кнопку «Апскейл 2K / 4K / 8K» (task="upscale"). Если пользователь выбрал 8K для картинки меньше 2K, автоматически запускай двухступенчатый апскейл (2K -> 8K).'
},
{num:'20',
 cat:{en:'20 // Workflows: AI + Code',ru:'20 // Workflows: связка ИИ + Код',uk:'20 // Workflows: зв’язка ШІ + Код'},
 title:{en:'Workflows: pairing Nano Banana 3 G-Buffer maps with browser code',ru:'Workflows: как связка «Nano Banana 3 + код» даёт 60 FPS переосвещение и параллакс',uk:'Workflows: як зв’язка «Nano Banana 3 + код» дає 60 FPS світло і паралакс'},
 lead:{en:'Important distinction: Nano Banana 3 itself outputs static pixel-aligned G-Buffer maps (Albedo, Depth, Normal), and then a small WebGL/GLSL shader in your app turns those maps into real-time 60 FPS relighting and 3D website parallax.',
       ru:'Принцип связки «ИИ + код»: сама нейросеть Nano Banana 3 генерирует выровненные по пикселям карты (Albedo, Depth Map, Normal Map), а уже 30 строк WebGL/GLSL-кода в браузере превращают эти карты в 60 FPS переосвещение и 3D-параллакс.',
       uk:'Принцип зв’язки «ШІ + код»: сама Nano Banana 3 генерує вирівняні за пікселями карти (Albedo, Depth, Normal), а 30 рядків WebGL-коду у браузері перетворюють їх на 60 FPS світло та паралакс.'},
 isWorkflowCard:true,
 facts:{
  en:['Step 1 (Nano Banana 3): request a pixel-aligned Metric Depth Map and Camera-Space Normal Map from any 2D photo or 3D grey-box render.','Step 2 (Your WebGL / Three.js code): feed Albedo + Depth + Normal into a GLSL fragment shader for real-time light movement, shadows, and mouse-driven parallax (see Google\'s Arch Build Engine in AI Studio Showcase).'],
  ru:['Шаг 1 (Nano Banana 3): запрашиваешь выровненные по пикселям карту глубины (Depth Map) и карту нормалей (Normal Map) по 2D-фото.','Шаг 2 (Код WebGL / Three.js): передаёшь Фото + Depth + Normal в шейдер — именно так работают интерактивные 3D-витрины и приложение Arch Build Engine в галерее Google AI Studio.'],
  uk:['Крок 1 (Nano Banana 3): запитуєш карти Depth Map і Normal Map за 2D-фото.','Крок 2 (Код WebGL / Three.js): передаєш їх у шейдер — саме так працює Arch Build Engine у галереї Google AI Studio.']},
 labelA:'Выход Nano Banana 3: Albedo · Depth · Normal (G-Buffer)',
 labelB:'Архитектура связки «Nano Banana 3 + WebGL»',
 imgA:'__S18_A__',
 footA:'3 выровненные по пикселям карты из одного промпта Nano Banana 3',
 footB:'Готовый живой пример такого подхода — Arch Build Engine в Google AI Studio',
 prompt:'Generate a pixel-aligned metric depth map (grayscale, white=near) and camera-space normal map matching every pixel of the input photo.',
 slotA:'G-Buffer: Albedo + Depth + Normal',
 slotB:'Схема связки ИИ + Код',
 code:`# Workflow (Nano Banana 3 + WebGL):
# Шаг 1 (ИИ): запрашиваем pixel-aligned карты G-Buffer (Depth + Normal)
prompt = (
    "Generate a pixel-aligned metric depth map (grayscale, white=near) "
    "and camera-space normal map matching every pixel of the input photo."
)
# Шаг 2 (Код): передай Albedo + Depth + Normal в GLSL-шейдер (uLightPos, uMouse) -> 60 FPS!`,
 agent:'Собери Workflow «Свет и Параллакс»: 1) сгенерируй в gemini-nano-banana-3 карты Depth и Normal для загруженного фото, 2) отрендери их на WebGL-холсте с интерактивным источником света и 3D-параллаксом от мыши.'
},
{num:'21',
 cat:{en:'21 // Showcases & Focus Stack',ru:'21 // Витрины и Focus Stack',uk:'21 // Вітрини та Focus Stack'},
 title:{en:'Interactive product showcases, 8K zoom & multi-frame Focus Stack',ru:'Интерактивные витрины, 8K-зум и перефокусировка Focus Stack',uk:'Інтерактивні вітрини, 8K-зум і перефокусування Focus Stack'},
 lead:{en:'How creators build live jewelry and product showcases in the browser: lock the camera via previous_interaction_id, generate material variants + a Focus Stack series across depths, and scrub focus smoothly with a slider.',
       ru:'Как создатели делают «живые» витрины ювелирных украшений: фиксируют камеру через previous_interaction_id, генерируют серию кадров Focus Stack (фокус в разных плоскостях глубины) и собирают интерактивный зум и ползунок перефокусировки в браузере.',
       uk:'Як творці роблять «живі» вітрини прикрас: фіксують камеру через previous_interaction_id, генерують серію кадрів Focus Stack (фокус на різній глибині) і збирають плавний повзунок перефокусування у браузері.'},
 isFocusStack:true,
 focusPrompts:[
  {step:'1 · Базовый кадр (Base Turn 1)',prompt:'Macro studio photograph of a brushed titanium ring with a square-cut emerald on dark wet slate stone, side window lighting, full depth, camera fixed straight on.'},
  {step:'2 · Передний план (previous_interaction_id=base.id)',prompt:'Keep framing, ring geometry and lighting 100% identical. Shift optical focus sharply onto the foreground wet black slate texture in front of the ring; softly blur the emerald and background.'},
  {step:'3 · Изумруд в центре (previous_interaction_id=base.id)',prompt:'Keep framing 100% identical. Rack sharp macro focus strictly onto the center emerald facets and titanium prongs; blur both foreground slate and far background.'},
  {step:'4 · Задний план (previous_interaction_id=base.id)',prompt:'Keep framing 100% identical. Shift sharp focus onto the stone backdrop behind the ring while foreground slate and center emerald fall smoothly out of focus.'}
 ],
 facts:{
  en:['Focus Stack is ALWAYS a multi-prompt sequence (not 1 prompt!): first render the fixed base shot, then pass previous_interaction_id across 3–4 depth turns (foreground -> center gemstone -> background).','Copy all 4 sequential prompts above, generate the 4 PNG frames, and stack/crossfade them in HTML5 Canvas or CSS with a range slider!'],
  ru:['Focus Stack НЕ делается одним промптом — это серия из 4 последовательных запросов через previous_interaction_id с фиксированной камерой: 1) базовый кадр → 2) фокус на передний сланец → 3) фокус на изумруд → 4) фокус на задний фон.','Как собрать воедино: сохраняешь все 4 кадра одинакового размера и в коде (Canvas / CSS opacity + clip или плавный кроссфейд по значению ползунка 0..100) переключаешь резкие зоны глубины (все 4 промпта скопируй выше)!'],
  uk:['Focus Stack НЕ робиться одним промптом — це серія з 4 послідовних запитів через previous_interaction_id з фіксованою камерою: 1) базовий кадр → 2) передній план → 3) смарагд → 4) задній фон.','Як зібрати докупи: усі 4 вирівняні кадри накладаються в Canvas/CSS, а повзунок 0..100 плавно перемикає площини різкості (усі 4 промпти вище)!']},
 labelA:'Базовый макро-рендер кольца с изумрудом',
 labelB:'Интерактивный Focus Stack (реальный кроссфейд 3 кадров)',
 imgA:'__S20_F2__',
 focusFrames:['__S20_F1__','__S20_F2__','__S20_F3__'],
 footA:'Фиксированная камера (base.id для шагов 2, 3 и 4)',
 footB:'3 реальных кадра фокусировки из Nano Banana 3 (previous_interaction_id)',
 prompt:'',
 slotA:'Витрина: макро-рендер ювелирного изделия',
 slotB:'Интерактивная перефокусировка (Focus Stack)',
 code:`# Серия кадров Focus Stack + смена вариантов на одном ракурсе:
f_near = client.interactions.create(
    model="gemini-nano-banana-3",
    input="Focus strictly on the foreground black slate edge, softly blur the ring and background.",
    previous_interaction_id=base.id,
)
f_gem = client.interactions.create(
    model="gemini-nano-banana-3",
    input="Rack focus onto the center emerald facets, keep framing 100% identical.",
    previous_interaction_id=base.id,
)`,
 agent:'Собери интерактивную витрину товара: генерация серии вариантов материала и 3–5 кадров Focus Stack через previous_interaction_id с плавным ползунком глубины резкости и 8K-зумом.'
},
{num:'22',
 cat:{en:'22 // Sprite Sheets & Animation',ru:'22 // Спрайт-листы и анимация 2D/2.5D',uk:'22 // Спрайт-аркуші та анімація 2D/2.5D'},
 title:{en:'Sprite sheets & 2D/2.5D animation (Grid + Code pipeline)',ru:'Спрайт-листы и 2D/2.5D-анимация: пайплайн «Сетка + Код»',uk:'Спрайт-аркуші та 2D/2.5D-анімація: пайплайн «Сітка + Код»'},
 lead:{en:'Important fact: Nano Banana 3 does NOT have a built-in task="animation" video/GIF button (only task="svg_layering" and "upscale"). Official apps like Sprite Hop & Zoetrope generate an N-frame sprite sheet grid and slice it into animation in code.',
       ru:'Важное уточнение: встроенного флага «сделай готовый GIF/видео» (как task="animation") в API Nano Banana 3 НЕТ (поддерживаются только task="svg_layering" и "upscale"). Официальные приложения Sprite Hop и Zoetrope делают так: модель рисует ровную сетку кадров на прозрачном фоне, а JS/Python нарезает её в живую анимацию.',
       uk:'Важливе уточнення: вбудованого прапорця task="animation" в API Nano Banana 3 НЕМАЄ (підтримуються лише task="svg_layering" і "upscale"). Застосунки Sprite Hop і Zoetrope працюють через генерацію сітки кадрів (спрайт-аркуша) з наступним нарізанням у JS/Python.'},
 isSpriteAnim:true,
 facts:{
  en:['Official 3-step pipeline: (1) Prompt an N-frame sprite sheet grid (e.g. 6 walk-cycle frames) with background="transparent" and thinking_level="high" -> (2) Slice uniform cells in JS Canvas or Python PIL -> (3) Play loop at 4–12 FPS or export GIF/Unity/Godot sprite sheet!','2.5D shader bonus: pass the finished sprite sheet back via previous_interaction_id to generate matching Normal & Roughness maps in the exact same grid for dynamic 2D game lighting.'],
  ru:['Официальный пайплайн (Sprite Hop / Zoetrope): (1) Просишь ровную сетку из 6–8 кадров цикла ходьбы с background="transparent" и thinking_level="high" → (2) Нарезаешь ячейки в JS Canvas или Python PIL → (3) Крутишь цикл на сайте или грузишь в Unity / Godot / Unreal!','Нажми Play и меняй FPS в живом плеере под спрайт-листом выше — он прямо сейчас нарезает 6 кадров из картинки слева в реальную анимацию.'],
  uk:['Офіційний пайплайн (Sprite Hop / Zoetrope): (1) Генеруєш рівну сітку з 6–8 кадрів із background="transparent" → (2) Нарізаєш клітинки в JS Canvas або Python PIL → (3) Відтворюєш анімацію чи експортуєш у Unity / Godot!','Натисни Play та перемикай FPS у живому плеєрі вище — він нарізає 6 кадрів із картинки ліворуч у реальному часі.']},
 labelA:'Сгенерированный спрайт-лист (6 кадров ходьбы)',
 labelB:'Живой Canvas-плеер (нарезка кадров 01..06 в цикле)',
 imgA:'__S19_B__',
 footA:'Ровная 6-кадровая сетка из gemini-nano-banana-3 (один стиль и пропорции)',
 footB:'Нарезка ячеек в браузере (Play / Pause · 4 / 8 / 12 FPS)',
 prompt:'2D animated sprite sheet of a minimalist white-and-red retro robot walking, 6 consistent side-view frames in a uniform horizontal grid',
 slotA:'Спрайт-лист (6 кадров)',
 slotB:'Живой предпросмотр анимации',
 code:`# Встроенного task="animation" в API нет — генерируем сетку с background="transparent":
sprites = client.interactions.create(
    model="gemini-nano-banana-3",
    input="2D sprite sheet of a retro robot walking, 6 uniform side-view frames in 1 row",
    response_format=interactions.ImageResponseFormat(
        background="transparent", aspect_ratio="3:2", image_size="2K", mime_type="image/png"
    ),
    generation_config=interactions.GenerationConfig(thinking_level="high"),
)
# Далее 15 строк JS Canvas (drawImage с sx, sy, sw, sh) или Python PIL нарезают кадры в анимацию!`,
 agent:'Добавь генератор 2D/2.5D-анимации: запрашивай у gemini-nano-banana-3 ровную сетку спрайтов с background="transparent", автоматически нарезай кадры на HTML5 Canvas с кнопками Play/Pause, FPS (4/8/12) и экспортом кадров.'
},
{num:'23',
 cat:{en:'23 // 3D, Render Passes & Blender',ru:'23 // 3D-пайплайн и Blender',uk:'23 // 3D-пайплайн і Blender'},
 title:{en:'3D workflows & ATDIGIT Nano Banana Studio v2.7.1 for Blender',ru:'3D и Blender: как реально работает связка с Nano Banana 3 (Nano Banana Studio v2.7.1)',uk:'3D і Blender: як реально працює зв’язка з Nano Banana 3 (Nano Banana Studio v2.7.1)'},
 lead:{en:'Clarification: Nano Banana 3 is a 2D image model, NOT a native 3D UV-atlas engine. Feeding a complex fragmented UV map with dozens of tiny islands risks seam drift — here is what actually works reliably in Blender today.',
       ru:'Важное техническое уточнение: Nano Banana 3 — это 2D-модель, а не 3D-движок топологии. Если скормить ей сложную дробную UV-развёртку из десятков мелких островков, модель часто смещает границы швов. Вот два проверенных способа, которые реально работают в Blender уже сегодня!',
       uk:'Важливе технічне уточнення: Nano Banana 3 — це 2D-модель, а не 3D-рушій топології. Складна дрібна UV-розгортка з десятками острівців часто втрачає межі швів. Ось два підходи, які реально працюють у Blender уже сьогодні!'},
 isBlenderNbs:true,
 facts:{
  en:[
    '1. Viewport Post-Render + Normal/Transparent/Layers (shipped in Nano Banana Studio v2.7.1): render your Blender camera/greybox scene and pass it through Nano Banana Studio — get photorealistic renders, Transparent RGBA cutouts, and split BG/L1..LN Layers (Save Set PNG) directly inside Blender 4.2–5.2!',
    '2. Clean Tileable Materials & Orthographic Projections: instead of feeding fragmented UV atlases, generate seamless 4K tileable 2D textures (stone, metal, fabric) or orthographic views and project/bake them onto UVs natively inside Blender Cycles.',
    'Download ATDIGIT Nano Banana Studio v2.7.1 on Superhive Market using the button below (supports all 6 current Gemini / Nano Banana models via Google AI Studio & Vertex AI).'
  ],
  ru:[
    '1. Пост-рендер вьюпорта + режимы Normal / Transparent / Layers (работает в Nano Banana Studio v2.7.1): отправляешь камеру/геометрию из Blender и получаешь фотореалистичный свет, вырезку на прозрачном фоне (Transparent) или авторазбивку сцены на слои (BG + L1..LN с кнопкой Save Set PNG) прямо в интерфейсе Blender 4.2–5.2!',
    '2. Бесшовные 2D-материалы и орто-проекции для UV: вместо сложной рваной UV-сетки генерируй ровную бесшовную 4K-текстуру (камень, титан, ткань) или ортографический вид — а саму проекцию и запекание на UV делай нативно средствами Blender.',
    'Наше расширение Nano Banana Studio v2.7.1 (6 моделей через AI Studio и Vertex AI) уже доступно на Superhive Market по кнопке выше!'
  ],
  uk:[
    '1. Пост-рендер в’юпорта + режими Normal / Transparent / Layers (працює в Nano Banana Studio v2.7.1): передаєш сцену з Blender та отримуєш AI-рендери, прозорий фон (Transparent) або розбивку на шари (BG + L1..LN, Save Set PNG) усередині Blender 4.2–5.2!',
    '2. Безшовні 2D-матеріали й орто-проєкції для UV: генеруй безшовну 4K-текстуру або ортографічний вигляд і проєктуй/запікай на UV засобами самого Blender.',
    'Наше розширення Nano Banana Studio v2.7.1 уже доступне на Superhive Market за кнопкою вище!'
  ]},
 labelA:'Вход: 3D-геометрия / концепт из вьюпорта Blender',
 labelB:'Выход: AI-рендеринг и слои в Nano Banana Studio v2.7.1',
 imgA:'__S20_A__',
 imgB:'__S20_B__',
 footA:'Исходный 3D-объект или рендер вьюпорта Blender',
 footB:'Студийный AI-рендер и разложенные слои (Nano Banana Studio v2.7.1)',
 prompt:'',
 slotA:'Вход: 3D-модель / вьюпорт Blender',
 slotB:'Результат: AI-рендер и 2D-материалы в Nano Banana Studio',
 code:`# Проверенный 3D-пайплайн для Blender (входит в ATDIGIT Nano Banana Studio v2.7.1):
# 1. Режим Normal / Studio Render: фотореалистичный рендер прямо с камеры Blender
# 2. Режим Transparent: вырезка 3D-объекта на прозрачном фоне PNG
# 3. Режим Layers: автоматическая разбивка сцены (BG + L1..LN -> Save Set PNG)
# 4. Бесшовные 4K PBR-текстуры (Seamless Tileable): генерация ровной 2D-фактуры
#    и нативная проекция/запекание на UV-карту средствами Blender.
# Расширение: https://superhivemarket.com/products/nano-banana-studio-ai-rendering-blender`,
 agent:'Добавь в Blender-инструмент кнопку генерации бесшовной 4K 2D-текстуры и пост-рендера камеры вьюпорта (Normal / Transparent / Layers).'
},
{num:'24',
 cat:{en:'24 // Sound via Spectrogram',ru:'24 // Генерация звука',uk:'24 // Генерація звуку'},
 title:{en:'How Nano Banana 3 generates sound (via spectrogram images)',ru:'Как Nano Banana 3 генерирует звук (через спектрограмму)',uk:'Як Nano Banana 3 генерує звук (через спектрограму)'},
 lead:{en:'Nano Banana 3 is an image model — yet it can synthesize real sound effects! The trick: ask it to draw a scientific audio spectrogram (frequency vs time), then convert pixels back to audio in the browser.',
       ru:'Nano Banana 3 рисует картинки — но умеет создавать реальные звуки! Секрет: модель генерирует научную спектрограмму (частота по вертикали, время по горизонтали), а браузер за 30 строк Web Audio API превращает яркие пиксели обратно в звук.',
       uk:'Nano Banana 3 малює зображення — але вміє створювати реальні звуки! Секрет: модель генерує наукову спектрограму, а браузер через Web Audio API перетворює яскраві пікселі назад у звук.'},
 isAudio:true,
 facts:{
  en:['Step 1 (Nano Banana 3): prompt a clean 0–8 kHz spectrogram image with clear harmonic bands (bell chime, sonar pulse, analog synth sweep).','Step 2 (Web Audio / Griffin-Lim): scan columns left-to-right and map bright pixel rows to oscillator frequencies and volume — instant playable audio!','Try the interactive player above right now — it synthesizes each of the 3 spectrogram segments live in your browser.'],
  ru:['Шаг 1 (Nano Banana 3): просишь модель нарисовать чистую спектрограмму 0–8 кГц с гармониками нужных звуков (колокольчик, сонар, аналоговый синт).','Шаг 2 (Браузер / Web Audio API или Griffin-Lim): скрипт читает колонки пикселей слева направо и превращает яркость по высоте в частоту и громкость реального звука.','Нажми кнопки проигрывателя выше прямо сейчас — браузер синтезирует каждый из 3 сегментов спектрограммы в реальном времени!'],
  uk:['Крок 1 (Nano Banana 3): просиш модель намалювати чисту спектрограму 0–8 кГц із гармоніками потрібних звуків.','Крок 2 (Браузер / Web Audio API): скрипт читає колонки пікселів зліва направо і перетворює яскравість на частоту та гучність реального звуку.','Натисни кнопки плеєра вище — браузер синтезує кожен із 3 сегментів у реальному часі!']},
 labelA:'3 источника звука (оригинальный стенд)',
 labelB:'Спектрограмма Nano Banana 3 (0–8 кГц, 6 сек)',
 imgA:'__S21_A__',
 imgB:'__S21_B__',
 footA:'1 · Chime (латунный звонок) · 2 · Pulse (сонар) · 3 · Sweep (синт)',
 footB:'Сгенерировано в gemini-nano-banana-3 — нажми ▶ ниже, чтобы услышать!',
 prompt:'Научная аудио-спектрограмма на чёрном фоне 0–8 кГц: 1) гармоника латунного звонка, 2) три импульса сонара, 3) плавный восходящий синт-свип',
 slotA:'3 источника звука: Chime / Pulse / Sweep',
 slotB:'Спектрограмма Nano Banana 3',
 code:`# Шаг 1: генерируем картинку-спектрограмму в Nano Banana 3
spec = client.interactions.create(
    model="gemini-nano-banana-3",
    input="Scientific audio spectrogram (0-8 kHz, black background, inferno colormap): "
          "1) brass bell chime harmonic, 2) three sonar pulse blips, 3) rising synth sweep",
    response_format=interactions.ImageResponseFormat(aspect_ratio="3:2", image_size="1K"),
)
# Шаг 2: в браузере Web Audio API (или Python librosa.griffinlim) читает яркость пикселей и играет звук!`,
 agent:'Сделай модуль «Звук из спектрограммы»: генерируй спектрограмму в gemini-nano-banana-3, читай яркость пикселей через Canvas и воспроизводи звук в браузере с помощью Web Audio API.'
},
{num:'25',
 cat:{en:'25 // Text-Only & Multimodal',ru:'25 // Чистый текст без рендера',uk:'25 // Чистий текст без рендеру'},
 title:{en:'Pure text answers without generating an image (response_modalities)',ru:'Чистый текст без картинки: как модель сама решает, рисовать или отвечать',uk:'Чистий текст без картинки: як модель сама вирішує, малювати чи відповідати'},
 lead:{en:'Nano Banana 3 is a native multimodal Gemini model, not a blind pixel generator. Ask a design question and it answers in pure text automatically — or lock response_modalities explicitly in the API.',
       ru:'Nano Banana 3 — нативно мультимодальная модель семейства Gemini, а не просто «генератор пикселей». Если задать ей вопрос по дизайну или композиции, она сама поймёт, что картинка не нужна, и ответит текстом — а в API этим можно управлять жёстко.',
       uk:'Nano Banana 3 — нативно мультимодальна модель родини Gemini. Якщо поставити їй питання з дизайну, вона сама відповість чистим текстом без рендеру — а в API цим можна керувати явно.'},
 isTextMode:true,
 facts:{
  en:['Default response_modalities=["text", "image"]: model decides autonomously — conceptual questions return pure text, visual requests return images + commentary.','Set response_modalities=["text"] to force text-only mode: critique layouts, check spelling on posters, or refine prompts without paying for image generation.','Set response_modalities=["image"] to suppress chatty text and return pure image bytes for automated pipelines.'],
  ru:['Режим по умолчанию response_modalities=["text", "image"]: модель сама решает — на вопрос «зачем совмещать вектор и растр в SVG?» даст развёрнутый текст без картинки, а на задачу рисования выдаст рендер.','Флаг response_modalities=["text"] принудительно включает чисто текстовый режим: разбор композиции, аудит макета и доработка промпта без траты токенов на рендер картинки.','Флаг response_modalities=["image"] отключает лишний текст и возвращает только картинку — удобно для автоматических пайплайнов.'],
  uk:['Типово response_modalities=["text", "image"]: модель сама вирішує, відповісти текстом чи згенерувати зображення.','Прапорець response_modalities=["text"] примусово вмикає текстовий режим для критики макетів без витрат на рендер.','Прапорець response_modalities=["image"] повертає лише зображення без зайвого тексту.']},
 labelA:'Выбери режим response_modalities (кликай)',
 labelB:'Ответ Nano Banana 3 в выбранном режиме',
 footA:'Один параметр API задаёт поведение модели: Авто / Только текст / Только картинка',
 footB:'Переключай режимы слева — модель меняет формат ответа без генерации лишних картинок',
 prompt:'Объясни дизайнеру, в каких случаях растровые слои внутри SVG оправданы, а когда это псевдовектор (без генерации картинки)',
 slotA:'Переключатель response_modalities',
 slotB:'Ответ модели',
 code:`# 1. Авто-режим (модель сама решает: текст или картинка):
response_modalities=["text", "image"]

# 2. Только текст (аудит макета, критика, советы — без цены рендера):
interaction = client.interactions.create(
    model="gemini-nano-banana-3",
    input="Разбери композицию этого постера и предложи 3 правки типографики",
    response_modalities=["text"],
)

# 3. Только картинка (без текстовых комментариев для пайплайнов):
response_modalities=["image"]`,
 agent:'Добавь в приложение переключатель режима ответа («Авто / Только текст / Только картинка»), передающий response_modalities в gemini-nano-banana-3, чтобы дизайнеры могли сначала обсуждать и критиковать макет текстом, а затем рендерить финал.'
},
{num:'26',
 cat:{en:'26 // Essential Google & ATDIGIT Links',ru:'26 // Главные ссылки Google и ATDIGIT',uk:'26 // Головні посилання Google та ATDIGIT'},
 title:{en:'Essential Google docs, Colab notebook & flagship ATDIGIT tools',ru:'Главные первоисточники Google, блокнот Colab и флагманы ATDIGIT',uk:'Головні першоджерела Google, блокнот Colab і флагмани ATDIGIT'},
 lead:{en:'Every primary official Nano Banana 3 developer resource (DeepMind, Google Cloud Developer\'s Guide, GitHub/Colab 89-cell notebook, AI Studio Showcase) alongside ATDIGIT\'s flagship Nano Banana Studio for Blender and Web.',
       ru:'Все ключевые первоисточники Google (DeepMind, блог для разработчиков, блокнот Colab/GitHub на 89 ячеек, галерея AI Studio) вместе с нашими флагманскими инструментами Nano Banana Studio для Blender и веба.',
       uk:'Усі ключові першоджерела Google (DeepMind, гайд для розробників, блокнот Colab/GitHub на 89 комірок, галерея AI Studio) разом із флагманськими інструментами ATDIGIT.'},
 isLinks:true,
 links:[
  {name:'Google DeepMind — Nano Banana 3',url:'https://deepmind.google/models/nano-banana/nano-banana-3/',
   desc:{en:'Official model presentation, benchmarks, and creator showcases',
         ru:'Официальная презентация Nano Banana 3, примеры и демонстрации DeepMind',
         uk:'Офіційна презентація Nano Banana 3, приклади та демонстрації DeepMind'}},
  {name:'Developer\'s Guide (Google Cloud Blog)',url:'https://cloud.google.com/blog/topics/developers-practitioners/devs-guide-to-nano-banana-3',
   desc:{en:'Official developer guide to every Nano Banana 3 API feature',
         ru:'Официальный гайд Google для разработчиков по всем возможностям API',
         uk:'Офіційний гайд Google для розробників за всіма можливостями API'}},
  {name:'Google Colab / GitHub Notebook (89 API cells)',url:'https://github.com/GoogleCloudPlatform/generative-ai/blob/main/vision/getting-started/gemini_nano_banana_3_image_gen.ipynb',
   desc:{en:'Official 89-cell Jupyter/Colab notebook with all working API snippets',
         ru:'Официальный блокнот GitHub/Colab на 89 ячеек со всеми рабочими командами API',
         uk:'Офіційний блокнот GitHub/Colab на 89 комірок з усіма командами API'}},
  {name:'Interactions API Reference',url:'https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api',
   desc:{en:'Official stateful Interactions API documentation',
         ru:'Документация нового Interactions API с памятью сессий',
         uk:'Документація нового Interactions API із пам’яттю сесій'}},
  {name:'Google AI Studio Showcase (8 apps)',url:'https://aistudio.google.com/apps?source=showcase&showcaseTag=all',
   desc:{en:'Official Google AI Studio gallery: NB3 Playground, Acetate, Sprite Hop, Arch Build Engine',
         ru:'Галерея готовых демо-приложений Google AI Studio (NB3 Playground, Acetate, Sprite Hop и др.)',
         uk:'Галерея готових демо-застосунків Google AI Studio'}},
  {name:'Nano Banana Studio для Blender (ATDIGIT)',url:'https://superhivemarket.com/products/nano-banana-studio-ai-rendering-blender',
   desc:{en:'Our flagship AI rendering & layer breakdown add-on for Blender on Superhive Market',
         ru:'Наше флагманское расширение AI-рендеринга и слоёв для Blender на Superhive Market',
         uk:'Наше флагманське розширення AI-рендерингу та шарів для Blender на Superhive Market'}},
  {name:'Nano Banana Studio (Web · ATDIGIT)',url:'https://ai.studio/apps/9c86c170-4415-421d-a0dd-3a743e8ad4ae?fullscreenApplet=true',
   desc:{en:'Cloud web rendering engine by ATDIGIT in Google AI Studio',
         ru:'Облачное веб-приложение Nano Banana Studio от ATDIGIT (обновляется под NB3)',
         uk:'Хмарний веб-застосунок Nano Banana Studio від ATDIGIT'}},
  {name:'Видео ATDIGIT про Nano Banana (YouTube)',url:'https://youtu.be/lb4GsQlpI8g?si=8nqg5HkyHFBJuSUv',
   desc:{en:'Flagship video breakdown of Nano Banana on the @atdigit channel',
         ru:'Фирменный видеоразбор Nano Banana на канале @atdigit',
         uk:'Фірмовий відеорозбір Nano Banana на каналі @atdigit'}}
 ],
 code:`# Главные первоисточники Nano Banana 3:
# DeepMind:    https://deepmind.google/models/nano-banana/nano-banana-3/
# Dev Guide:   https://cloud.google.com/blog/topics/developers-practitioners/devs-guide-to-nano-banana-3
# Notebook:    https://github.com/GoogleCloudPlatform/generative-ai/blob/main/vision/getting-started/gemini_nano_banana_3_image_gen.ipynb
# Blender:     https://superhivemarket.com/products/nano-banana-studio-ai-rendering-blender`,
 agent:'Собери справочный экран ссылок на официальную документацию Nano Banana 3 (DeepMind, Developer Guide, GitHub Notebook) и инструменты ATDIGIT.'
},
{num:'27',
 cat:{en:'27 // ATDIGIT Ecosystem & Videos',ru:'27 // Фирменные приложения и видео ATDIGIT',uk:'27 // Фірмові застосунки та відео ATDIGIT'},
 title:{en:'ATDIGIT Nano Banana apps, Blender add-on & YouTube channel',ru:'Фирменные приложения ATDIGIT, расширение для Blender и видео по Nano Banana',uk:'Фірмові застосунки ATDIGIT, розширення для Blender і відео про Nano Banana'},
 lead:{en:'All tools built by ATDIGIT around Nano Banana — including our Blender add-on, cloud web apps, open-source GitHub repo of this anthology, and video tutorials.',
       ru:'Все фирменные разработки ATDIGIT на базе Nano Banana: расширение для Blender, веб-инструменты, главный сайт, открытый код этого стенда на GitHub и подборка видео на YouTube.',
       uk:'Усі фірмові розробки ATDIGIT на базі Nano Banana: розширення для Blender, веб-інструменти, головний сайт, відкритий код на GitHub та добірка відео на YouTube.'},
 isLinks:true,
 links:[
  {name:'Nano Banana Studio для Blender (Superhive)',url:'https://superhivemarket.com/products/nano-banana-studio-ai-rendering-blender',
   desc:{en:'AI rendering, relighting & layer workflows directly inside Blender — try our flagship add-on',
         ru:'AI-рендеринг, стили и работа со слоями прямо внутри Blender — наше главное расширение',
         uk:'AI-рендеринг, стилі та робота із шарами прямо всередині Blender'}},
  {name:'ATDIGIT AI Vision Lab (Главный сайт)',url:'https://atdigit.unseenengine.tech',
   desc:{en:'All ATDIGIT creative apps, interactive simulations, and Blender extensions',
         ru:'Главный портал со всеми приложениями, симуляциями и расширениями ATDIGIT',
         uk:'Головний портал з усіма застосунками, симуляціями та розширеннями ATDIGIT'}},
  {name:'Nano Banana Studio (Web)',url:'https://ai.studio/apps/9c86c170-4415-421d-a0dd-3a743e8ad4ae?fullscreenApplet=true',
   desc:{en:'Cloud web renderer by ATDIGIT (upcoming Nano Banana 3 update)',
         ru:'Облачный веб-рендерер ATDIGIT в Google AI Studio',
         uk:'Хмарний веб-рендерер ATDIGIT у Google AI Studio'}},
  {name:'Nano Banana Camera',url:'https://ai.studio/apps/drive/1iXog0AirgwtpyB63eiulyFcfzWuTUY8C',
   desc:{en:'Smart visual capture and AI generation by ATDIGIT',
         ru:'Умный визуальный захват и генерация от ATDIGIT',
         uk:'Розумне візуальне захоплення та генерація від ATDIGIT'}},
  {name:'Nano Banana Pro Restorer',url:'https://ai.studio/apps/a5cea4aa-9961-4b0d-a50c-319481877e82?fullscreenApplet=true',
   desc:{en:'High-precision photo restoration app by ATDIGIT',
         ru:'Высокоточная реставрация фотографий от ATDIGIT',
         uk:'Високоточна реставрація фотографій від ATDIGIT'}},
  {name:'NanoFusion + Agent',url:'https://ai.studio/apps/c4f9e547-8d33-4309-9d65-62a01fe1484d?fullscreenApplet=true',
   desc:{en:'Multimodal AI generation with built-in assistant agent',
         ru:'Мультимодальная AI-генерация со встроенным агентом',
         uk:'Мультимодальна AI-генерація із вбудованим агентом'}},
  {name:'Видео ATDIGIT: Nano Banana',url:'https://youtu.be/lb4GsQlpI8g?si=8nqg5HkyHFBJuSUv',
   desc:{en:'Watch our flagship Nano Banana video on YouTube',
         ru:'Смотри наш главный видеоразбор Nano Banana на YouTube',
         uk:'Дивись наш головний відеорозбір Nano Banana на YouTube'}},
  {name:'Все видео про Nano Banana (@atdigit)',url:'https://www.youtube.com/@atdigit/search?query=nano%20banana',
   desc:{en:'Full playlist of Nano Banana tutorials, tests, and workflows on @atdigit',
         ru:'Все ролики, тесты и разборы по Nano Banana на канале @atdigit',
         uk:'Усі ролики, тести та розбори про Nano Banana на каналі @atdigit'}},
  {name:'UNSEEN BANANA (GitHub Open Source)',url:'https://github.com/engineunseen/unseen-banana',
   desc:{en:'Open-source code of this anthology (index.html) — inspect security, star & fork',
         ru:'Открытый исходный код этого стенда — проверь безопасность, поставь звезду и форкни',
         uk:'Відкритий код цього стенда — перевір безпеку, постав зірку та форкни'}}
 ],
 code:`# Полная антология UNSEEN BANANA v1.13 (ATDIGIT)
# Адрес стенда:     https://banana.unseenengine.tech
# Blender-аддон:    https://superhivemarket.com/products/nano-banana-studio-ai-rendering-blender
# Главный сайт:     https://atdigit.unseenengine.tech
# Видео @atdigit:   https://www.youtube.com/@atdigit/search?query=nano%20banana
# Исходный код:     https://github.com/engineunseen/unseen-banana`,
 agent:'Опубликуй интерактивную антологию UNSEEN BANANA v1.13 (ATDIGIT) на banana.unseenengine.tech со всеми 27 разделами.'
}
];

let LG='ru',PAL={},CUR=0,USER_KEY='',LIVE_MODE=false,LOCAL_VERTEX=false,DEMO_VAR={},SVG_VIS={bg:true,int:true,cat:true,woman:true,car:true},SVG_EXP=0,SVG_PRESET=0,SVG_HEAD='CITY DRIVE',SVG_SUB='ISSUE 04 · LIVE VECTOR <TEXT>',SVG_COL='#F0402A',TEXT_MODE=0,Q_STORE=false,Q_JOBS=[
  {id:'job_4k_01',label:'4K Архитектурный рендер (Minimal Pavilion)',pct:100,st:'Готово'},
  {id:'job_8k_02',label:'8K Апскейл макро-часов (task="upscale")',pct:68,st:'В работе...'},
  {id:'job_svg_03',label:'SVG-слои иллюстрации (task="svg_layering")',pct:34,st:'В очереди'}
],RELIGHT_RAF=0,SPRITE_RAF=0,SPRITE_PLAY=true,SPRITE_FPS=8,SPRITE_IDX=0,FOCUS_VAL=50,UPLOADED_IMG={},MULTI_REFS={},MASK_BRUSH=28,MASK_FEATHER=14,MASK_STROKES={},MASK_DATA_B64={},SVG16_MODE=0,CUSTOM_PROMPTS={},UPSCALE_SIZE='2K',SLIDE_AR={},SLIDE_SIZE={},LIVE_SVG_XML={},GEN_PENDING={},GEN_RESULT={},AUDIO_CTX=null,AUDIO_NODES=[],FORCE_SHOW_KEY_BOX=false;
const SVG16_MODES=[
  {label:'1 · Из текста → SVG с нуля + <text>',useImage:false,hint:'Фото НЕ отправляется — модель с нуля рисует полноценный многослойный .svg с живым <text>!',prompt:'Create a full editorial illustration in layered SVG (task="svg_layering") of a vintage racing car on a misty coastal road, with separate background, road, car layers, and live editable SVG <text> headline "COASTAL RUN" and subtitle "ISSUE 04".'},
  {label:'2 · Из фото → Слои SVG (без текста)',useImage:true,hint:'Отправляется фото из слота A (твоё или пример) — модель раскладывает его на слои SVG без добавления надписей.',prompt:'Decompose this uploaded image into clean named layered SVG groups (background, midground, subjects) with an inpainted background and NO added text (task="svg_layering").'},
  {label:'3 · Из фото → Слои SVG + свой <text>',useImage:true,hint:'Отправляется фото из слота A — модель раскладывает его на слои SVG И добавляет указанный в промпте живой <text>.',prompt:'Decompose this uploaded image into separate named SVG layers AND add clean live editable SVG <text> headline "ATDIGIT STUDIO" and subtitle "LIVE VECTOR LAYERS" matching the scene composition (task="svg_layering").'}
];
function isSlideDirty(num){
  const slObj=SLIDES.find(x=>x.num===num);
  return Boolean(UPLOADED_IMG[num]||(MULTI_REFS[num]&&MULTI_REFS[num].length)||MASK_STROKES[num]||GEN_RESULT[num]||((!slObj||!slObj.isSvgEffectsLab)&&LIVE_SVG_XML[num])||CUSTOM_PROMPTS[num]!==undefined||SLIDE_AR[num]!==undefined||SLIDE_SIZE[num]!==undefined);
}
function resetSlideState(num){
  const slObj=SLIDES.find(x=>x.num===num);
  delete UPLOADED_IMG[num];delete MULTI_REFS[num];delete MASK_STROKES[num];delete MASK_DATA_B64[num];delete GEN_RESULT[num];delete CUSTOM_PROMPTS[num];delete LIVE_SVG_XML[num];delete SLIDE_AR[num];delete SLIDE_SIZE[num];
  if(slObj&&slObj.isSvgLayers)SVG16_MODE=0;
  renderSlide();showToast('Слайд возвращён к исходному примеру');
}
function buildMaskPngDataUrl(mc,w,h){
  const mTmp=document.createElement('canvas');mTmp.width=w;mTmp.height=h;
  const mg=mTmp.getContext('2d');
  const srcData=mc.getContext('2d').getImageData(0,0,w,h);
  const dst=mg.createImageData(w,h);
  for(let i=0;i<srcData.data.length;i+=4){
    const a=srcData.data[i+3];
    const v=MASK_FEATHER>0?Math.min(255,Math.round(a*1.35)):(a>12?255:0);
    dst.data[i]=v;dst.data[i+1]=v;dst.data[i+2]=v;dst.data[i+3]=255;
  }
  mg.putImageData(dst,0,0);
  return mTmp.toDataURL('image/png');
}
const PROXY_BASE='http://127.0.0.1:8787';
const DEFAULT_SVG_SRC='__S17_PRISM_SVG__';
const IS_LOCAL_HOST=(location.hostname==='127.0.0.1'||location.hostname==='localhost'||location.protocol==='file:');
const escXml=v=>String(v==null?'':v).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');
const fmtFact=f=>escXml(f).replace(/&lt;(\/?(?:text|image|path|svg|g|rect|filter|feDisplacementMap|feGaussianBlur|radialGradient|clipPath))&gt;/g,'<code>&lt;$1&gt;</code>');
const nf=(x,d=0)=>{const s=x.toFixed(d);return LG=='en'?s:s.replace('.',',')};
function canLive(){return Boolean(USER_KEY||LOCAL_VERTEX)}
async function ensureLabSvg(num){
  if(LIVE_SVG_XML[num])return LIVE_SVG_XML[num];
  const slObj=SLIDES.find(x=>x.num===num);
  if(!slObj||!slObj.isSvgEffectsLab)return null;
  let txt='';
  const m=String(DEFAULT_SVG_SRC||'').match(/^data:image\/svg\+xml;base64,(.+)$/);
  if(m){
    const bin=atob(m[1]),bytes=Uint8Array.from(bin,c=>c.charCodeAt(0));
    txt=new TextDecoder('utf-8').decode(bytes);
  }else if(DEFAULT_SVG_SRC&&!DEFAULT_SVG_SRC.startsWith('__')){
    const r=await fetch(DEFAULT_SVG_SRC);
    if(r.ok)txt=await r.text();
  }
  if(txt)LIVE_SVG_XML[num]=sanitizeSvgXml(txt);
  return LIVE_SVG_XML[num]||null;
}
function stopAllAudio(){
  AUDIO_NODES.forEach(n=>{try{n.stop();n.disconnect()}catch(_){}});
  AUDIO_NODES=[];
  if($('stopAudio'))$('stopAudio').classList.remove('on');
}
async function imgSrcToB64(src){
  if(!src)return null;
  const m=String(src).match(/^data:([^;]+);base64,(.+)$/);
  if(m)return{mime:m[1],b64:m[2],dataUrl:src};
  const r=await fetch(src);
  const blob=await r.blob();
  const dataUrl=await new Promise((res,rej)=>{const fr=new FileReader();fr.onload=()=>res(String(fr.result||''));fr.onerror=rej;fr.readAsDataURL(blob)});
  const m2=dataUrl.match(/^data:([^;]+);base64,(.+)$/);
  return m2?{mime:m2[1],b64:m2[2],dataUrl}:null;
}
const NB3_RATIOS=[['1:1',1],['4:3',4/3],['3:4',3/4],['3:2',1.5],['2:3',2/3],['4:5',0.8],['5:4',1.25],['16:9',16/9],['9:16',9/16],['21:9',21/9]];
function closestRatio(w,h){
  if(!w||!h)return '3:2';
  const r=w/h;
  let best='1:1',bd=1e9;
  for(const [lbl,val] of NB3_RATIOS){
    const d=Math.abs(Math.log(r/val));
    if(d<bd){bd=d;best=lbl;}
  }
  return best;
}
function getImgDims(src){
  return new Promise(res=>{
    if(!src){res(null);return;}
    const im=new Image();
    im.onload=()=>res({w:im.naturalWidth,h:im.naturalHeight,ratio:closestRatio(im.naturalWidth,im.naturalHeight)});
    im.onerror=()=>res(null);
    im.src=src;
  });
}
async function detectBestAspectRatio(src){
  const d=await getImgDims(src);
  return d?d.ratio:'3:2';
}
async function svgPrepareExport(svgEl,forIllustrator){
  const clone=svgEl.cloneNode(true);
  const imgs=Array.from(clone.querySelectorAll('image'));
  for(const im of imgs){
    const rawHref=im.getAttribute('href')||im.getAttribute('xlink:href')||'';
    if(rawHref&&!rawHref.startsWith('data:')&&!rawHref.startsWith('#')){
      try{
        const enc=await imgSrcToB64(rawHref);
        if(enc){im.setAttribute('href',enc.dataUrl)}
      }catch(_){}
    }
  }
  if(forIllustrator){
    const vb=(clone.getAttribute('viewBox')||'0 0 1200 900').trim().split(/[\s,]+/);
    clone.setAttribute('xmlns','http://www.w3.org/2000/svg');
    clone.setAttribute('xmlns:xlink','http://www.w3.org/1999/xlink');
    clone.setAttribute('width',vb[2]||'1200');
    clone.setAttribute('height',vb[3]||'900');
    clone.removeAttribute('style');
    const hasHeavyFx=Boolean(clone.querySelector('defs filter, defs mask, use'));
    if(hasHeavyFx){
      const doc=clone.ownerDocument;
      const flatLayers=[];
      const bg=Array.from(clone.children).find(el=>el.tagName.toLowerCase()==='g'&&(el.id||'').toLowerCase().includes('background'));
      if(bg){
        const bgC=bg.cloneNode(true);
        bgC.removeAttribute('filter');bgC.removeAttribute('mask');
        flatLayers.push(bgC);
      }
      const defs=clone.querySelector('defs');
      const defsGrps=defs?Array.from(defs.querySelectorAll('g[id]')):[];
      const textGrps=defsGrps.filter(g=>Boolean(g.querySelector('text'))||/(title|text|head|caption|word)/i.test(g.id||''));
      const otherGrps=defsGrps.filter(g=>!textGrps.includes(g));
      const appendCleanGrp=g=>{
        const gc=g.cloneNode(true);
        gc.removeAttribute('filter');gc.removeAttribute('mask');
        const uses=Array.from(clone.querySelectorAll(`use[href="#${g.id}"], use[xlink\\:href="#${g.id}"]`));
        const fillHint=uses.map(u=>u.getAttribute('fill')).find(Boolean)||'#F5F6F8';
        gc.querySelectorAll('text').forEach(t=>{if(!t.getAttribute('fill'))t.setAttribute('fill',fillHint)});
        gc.querySelectorAll('[filter],[mask],[style]').forEach(el=>{
          el.removeAttribute('filter');el.removeAttribute('mask');
          const st=el.getAttribute('style')||'';
          if(st.includes('mix-blend-mode'))el.removeAttribute('style');
        });
        flatLayers.push(gc);
      };
      textGrps.forEach(appendCleanGrp);
      otherGrps.forEach(appendCleanGrp);
      while(clone.firstChild)clone.removeChild(clone.firstChild);
      flatLayers.forEach(l=>clone.appendChild(l));
    }else{
      clone.querySelectorAll('filter,mask,style').forEach(el=>el.remove());
      clone.querySelectorAll('[filter],[mask]').forEach(el=>{el.removeAttribute('filter');el.removeAttribute('mask')});
    }
    clone.querySelectorAll('image,feImage,use').forEach(el=>{
      const h=el.getAttribute('href')||el.getAttribute('xlink:href')||'';
      if(h){el.removeAttribute('href');el.setAttribute('xlink:href',h)}
    });
    clone.querySelectorAll('[fill^="rgba"]').forEach(el=>{
      const m=String(el.getAttribute('fill')||'').match(/rgba\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*,\s*([0-9.]+)\s*\)/);
      if(m){
        const hex='#'+[m[1],m[2],m[3]].map(n=>(+n).toString(16).padStart(2,'0')).join('');
        el.setAttribute('fill',hex);el.setAttribute('fill-opacity',m[4]);
      }
    });
  }
  return '<?xml version="1.0" encoding="UTF-8"?>\n'+clone.outerHTML;
}
function sanitizeSvgXml(xml){
  if(!xml)return '';
  const clean=String(xml).replace(/<script[\s\S]*?<\/script>/gi,'').replace(/\son[a-z]+\s*=\s*("[^"]*"|'[^']*')/gi,'');
  return clean;
}
function triggerDownloadText(filename,text,mime){
  const blob=new Blob([text],{type:mime||'image/svg+xml;charset=utf-8'});
  const url=URL.createObjectURL(blob);
  const a=document.createElement('a');a.href=url;a.download=filename;
  document.body.appendChild(a);a.click();document.body.removeChild(a);
  setTimeout(()=>URL.revokeObjectURL(url),1200);
}
function syncKeyPanel(){
  const connected=LIVE_MODE&&canLive();
  const cBox=$('keyConnectedBox'),inBox=$('keyInputWrap');
  if(!cBox||!inBox)return;
  if(connected&&!FORCE_SHOW_KEY_BOX){
    cBox.style.display='block';inBox.style.display='none';
    const isVtx=LOCAL_VERTEX&&!USER_KEY;
    $('keyConnTitle').textContent=isVtx?'Подключён локальный Vertex AI (127.0.0.1:8787)':'Подключён личный API-ключ Google AI Studio';
    $('keyConnSub').textContent=isVtx?'Реальная генерация, маски, апскейл и SVG (task="svg_layering") работают напрямую без ввода ключа AI Studio.':'Ключ живёт только в RAM текущей вкладки и уходит строго на generativelanguage.googleapis.com.';
  }else{
    cBox.style.display='none';inBox.style.display='block';
  }
}
function syncModeBtn(){
  const t=TX[LG],b=$('modeBtn');
  if(!b)return;
  b.textContent=LIVE_MODE?(LOCAL_VERTEX&&!USER_KEY?'Vertex API':t.modeLive):t.modeDemo;
  b.classList.toggle('btn-red',LIVE_MODE);
  b.classList.toggle('on',!LIVE_MODE);
}
async function probeLocalVertex(){
  if(!IS_LOCAL_HOST)return;
  try{
    const ac=new AbortController();
    const tm=setTimeout(()=>ac.abort(),500);
    const r=await fetch(PROXY_BASE+'/api/health',{signal:ac.signal});
    clearTimeout(tm);
    if(r.ok){
      const j=await r.json();
      if(j&&j.ok){LOCAL_VERTEX=true;if(!USER_KEY)LIVE_MODE=true;renderSlide();}
    }
  }catch(_){}
}
function readPal(){const cs=getComputedStyle(document.documentElement),g=k=>cs.getPropertyValue(k).trim();PAL={ink:g('--ink'),mute:g('--mute'),accent:g('--accent'),panel:g('--panel'),ring:g('--ring')}}
function prep(c,h){const d=devicePixelRatio||1,w=c.clientWidth||300;c.width=Math.round(w*d);c.height=Math.round(h*d);const g=c.getContext('2d');g.setTransform(d,0,0,d,0,0);return[g,w]}
const vh=(x,y)=>{const h=Math.sin(x*127.1+y*311.7)*43758.5453;return h-Math.floor(h)};
function vnz(x,y){const i=Math.floor(x),j=Math.floor(y),fx=x-i,fy=y-j,u=fx*fx*(3-2*fx),v=fy*fy*(3-2*fy);return(vh(i,j)*(1-u)+vh(i+1,j)*u)*(1-v)+(vh(i,j+1)*(1-u)+vh(i+1,j+1)*u)*v}
function dots(c,seed){const h=c.clientHeight||180,[g,w]=prep(c,h),st=6;g.fillStyle=PAL.mute;g.globalAlpha=.36;
 for(let r=0,y=st/2;y<h;y+=st*.866,r++)for(let x=(r%2)*st/2+st/2;x<w;x+=st){
  const nz=vnz(x*.02+seed,y*.02+seed*2)*.6+vnz(x*.06+seed,y*.06)*.4,e=(x/w)*1.1-.15-Math.abs(y/h-.5)*.5,v=Math.max(0,Math.min(1,(e+nz*.7-.45)*1.6));
  if(v<.1)continue;g.beginPath();g.arc(x,y,st*.34*v,0,7);g.fill()}g.globalAlpha=1}

const hid=id=>$(id).classList.contains('h'),wide=()=>window.innerWidth>=980;
function sync(){
  const lOpen=!hid('pS'),rOpen=!hid('pM');
  $('bS').classList.toggle('on',lOpen);$('bM').classList.toggle('on',rOpen);
  if($('openCodeBtn'))$('openCodeBtn').classList.toggle('on',rOpen);
  document.body.classList.toggle('l-open',lOpen);document.body.classList.toggle('r-open',rOpen);
}
function tgl(a,b){$(a).classList.toggle('h');if(!hid(a)&&!wide())$(b).classList.add('h');sync();drawAll()}
$('bS').onclick=()=>tgl('pS','pM');$('bM').onclick=()=>tgl('pM','pS');
$('bH').onclick=()=>{$('hl').classList.toggle('h');$('bH').classList.toggle('on',!hid('hl'))};
$('hx').onclick=()=>{$('hl').classList.add('h');$('bH').classList.remove('on')};
$('th').onclick=()=>{const cur=document.documentElement.dataset.theme||(matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light');document.documentElement.dataset.theme=cur=='dark'?'light':'dark';readPal();drawAll()};
matchMedia('(prefers-color-scheme: dark)').addEventListener('change',()=>{if(!document.documentElement.dataset.theme){readPal();drawAll()}});

function showToast(msg){const t=$('toast');t.textContent=msg;t.style.display='block';clearTimeout(window._tT);window._tT=setTimeout(()=>t.style.display='none',2200)}
function copyText(txt,okMsg){
  const fallback=()=>{
    try{
      const ta=document.createElement('textarea');
      ta.value=txt;ta.setAttribute('readonly','');
      ta.style.cssText='position:fixed;left:-9999px;top:0;opacity:0';
      document.body.appendChild(ta);ta.focus();ta.select();ta.setSelectionRange(0,txt.length);
      const ok=document.execCommand('copy');
      document.body.removeChild(ta);
      if(ok){showToast(okMsg);return}
    }catch(_){}
    $('cpModalText').value=txt;
    $('cpModal').classList.add('on');
    setTimeout(()=>{$('cpModalText').focus();$('cpModalText').select()},30);
    showToast('Нажми Ctrl+C в открытом окне');
  };
  if(navigator.clipboard&&typeof navigator.clipboard.writeText==='function'){
    navigator.clipboard.writeText(txt).then(()=>showToast(okMsg)).catch(fallback);
  }else{fallback()}
}
$('cpModalClose').onclick=()=>$('cpModal').classList.remove('on');
$('cpModal').onclick=e=>{if(e.target===$('cpModal'))$('cpModal').classList.remove('on')};
function renderIndex(){
  const box=$('idxList');box.innerHTML='';
  SLIDES.forEach((s,i)=>{
    const b=document.createElement('button');
    b.className='idx-btn'+(i===CUR?' on':'');
    const stBadge=GEN_PENDING[s.num]
      ?'<span style="margin-left:auto;color:var(--accent);font-weight:800" title="Генерируется в фоне">&#9203;</span>'
      :((GEN_RESULT[s.num]||(!s.isSvgEffectsLab&&LIVE_SVG_XML[s.num]))
        ?'<span style="margin-left:auto;color:var(--accent);font-weight:800" title="Готово">&#10003;</span>':'');
    b.innerHTML=`<span class="n">${s.num}</span><span>${escXml(s.title[LG])}</span>${stBadge}`;
    b.onclick=()=>goSlide(i);
    box.appendChild(b);
  });
}
function renderSlide(){
  const s=SLIDES[CUR],t=TX[LG];
  const isPend=Boolean(GEN_PENDING[s.num]),genRes=GEN_RESULT[s.num]||null;
  let activeImgA=s.imgA||'';
  $('k1').textContent=s.num;$('k2').textContent=String(SLIDES.length);
  $('navPos').textContent=`${s.num} / ${SLIDES.length}`;
  $('codeOut').textContent=s.code;
  $('agentOut').textContent=s.agent;
  $('keyStatus').textContent=LIVE_MODE?(LOCAL_VERTEX&&!USER_KEY?'Активен локальный Vertex AI (gemini-nano-banana-3)':t.keyLive):t.keyDemo;
  syncKeyPanel();
  syncModeBtn();

  let extra='';
  if(s.isGallery){
    const cards=s.apps.map(a=>{
      const d=(a.desc&&typeof a.desc==='object')?(a.desc[LG]||a.desc.en||''):(a.desc||'');
      const href=a.url||'https://aistudio.google.com/apps?source=showcase&showcaseTag=all';
      return `<a class="link-card" href="${escXml(href)}" target="_blank" rel="noopener"><strong>${escXml(a.name)}</strong><span>${escXml(d)}</span></a>`;
    }).join('');
    extra=`<div class="links-grid">${cards}</div>`;
  }else if(s.isLinks){
    const cards=s.links.map(l=>{
      const d=(l.desc&&typeof l.desc==='object')?(l.desc[LG]||l.desc.en||''):(l.desc||'');
      return `<a class="link-card" href="${escXml(l.url)}" target="_blank" rel="noopener"><strong>${escXml(l.name)}</strong><span>${escXml(d)}</span></a>`;
    }).join('');
    extra=`<div class="links-grid">${cards}</div>`;
  }else if(s.isConnect){
    const lis=(s.facts[LG]||[]).map(f=>`<li>${fmtFact(f)}</li>`).join('');
    const bodyA=s.imgA?`<img class="slot-img" alt="API Key" src="${s.imgA}">`:escXml(s.slotA);
    const localBox=LOCAL_VERTEX?`
      <div style="border:2px solid var(--accent);padding:10px 12px;margin-bottom:10px;background:var(--paper)">
        <strong style="color:var(--accent)">Локальный Vertex AI обнаружен (127.0.0.1:8787)</strong>
        <p style="margin:4px 0 8px;font-size:13.5px">Можешь тестировать реальную генерацию <code>gemini-nano-banana-3</code> прямо сейчас без покупки отдельного ключа AI Studio.</p>
        <button id="useVertexBtn" class="${LIVE_MODE?'':'btn-red'} sm">${LIVE_MODE?t.disconnect:'Включить живой Vertex AI'}</button>
      </div>`:'';
    const secTitle={en:'Security audit & zero-trust verification',ru:'Проверка безопасности ключа (BYOK)',uk:'Перевірка безпеки ключа (BYOK)'}[LG];
    const secBody={
      en:'Static HTML with zero backend. Your key stays in RAM (cleared on tab close), travels via x-goog-api-key header (never in URL), and strict CSP blocks all connections except generativelanguage.googleapis.com.',
      ru:'Полностью статический HTML без бэкенда. Ключ хранится только в оперативной памяти вкладки (исчезает при закрытии), передаётся в заголовке x-goog-api-key (не в URL), а жёсткий CSP блокирует любые запросы, кроме generativelanguage.googleapis.com.',
      uk:'Повністю статичний HTML без бекенду. Ключ живе лише в оперативній пам’яті вкладки, передається в заголовку x-goog-api-key (не в URL), а суворий CSP блокує всі запити, крім generativelanguage.googleapis.com.'
    }[LG];
    const secLink={en:'Inspect index.html source on GitHub ->',ru:'Проверить исходный код index.html на GitHub ->',uk:'Перевірити код index.html на GitHub ->'}[LG];
    extra=`<div class="slots">
      <div class="slot"><div class="slot-head"><span>Google AI Studio</span><span class="slot-tag">API KEY</span></div>
        <div class="slot-body">
          ${localBox}
          <p style="margin:0 0 8px"><strong>${LIVE_MODE?(LOCAL_VERTEX&&!USER_KEY?'Текущий режим: Живой Vertex AI (локальный стенд)':t.keyLive):t.keyDemo}</strong></p>
          <div class="key-row"><input id="cardKey" type="password" autocomplete="off" spellcheck="false" value="${escXml(USER_KEY)}" placeholder="AIza... (Google AI Studio)"><button id="cardConnect" class="btn-red">${t.connect}</button></div>
          ${LIVE_MODE&&USER_KEY?`<div style="margin-top:8px"><button id="cardDemo" class="sm">${t.disconnect}</button></div>`:''}
          <p style="margin:8px 0 0;font-size:13px"><a href="https://aistudio.google.com/apikey" target="_blank" rel="noopener">Получить ключ в Google AI Studio &rarr;</a></p>
        </div>
        <div class="slot-foot">Ключ хранится только в оперативной памяти вкладки</div>
      </div>
      <div class="slot"><div class="slot-head"><span>${escXml(s.labelA||t.slotBefore)}</span><span class="slot-tag">A</span></div><div class="slot-body">${bodyA}</div><div class="slot-foot">${escXml(s.footA||'atdigit.unseenengine.tech')}</div></div>
    </div>
    <div class="sec-badge"><strong>${secTitle}</strong><span>${secBody}</span><a href="https://github.com/engineunseen/unseen-banana/blob/main/index.html" target="_blank" rel="noopener">${secLink}</a></div>
    <ul class="facts">${lis}</ul>`;
  }else{
    const lis=(s.facts[LG]||[]).map(f=>`<li>${fmtFact(f)}</li>`).join('');
    const isCase=parseInt(s.num,10)>=4 && parseInt(s.num,10)<=25;
    const vIdx=(s.demoVariants&&s.demoVariants.length)?(DEMO_VAR[s.num]||0)%s.demoVariants.length:-1;
    const activeV=vIdx>=0?s.demoVariants[vIdx]:null;
    const liveThoughts=(s.thoughtA&&genRes&&genRes.thoughts&&genRes.thoughts.length)?genRes.thoughts.slice(0,3).map((th,idx)=>{
      const lines=String(th||'').trim().split('\n').filter(Boolean);
      const title=(lines[0]||`Step ${idx+1}`).replace(/\*\*/g,'');
      const bodyT=lines.slice(1).join(' ')||title;
      return {t:`${idx+1}. ${title}`,b:bodyT};
    }):null;
    const activeThoughts=liveThoughts||(activeV&&activeV.thoughtA?activeV.thoughtA:s.thoughtA);
    const upObj=UPLOADED_IMG[s.num]||null;
    activeImgA=(upObj&&upObj.dataUrl)||(activeV&&activeV.imgA)||s.imgA||'';
    const activeImgB=(activeV&&activeV.imgB)||s.imgB;
    const activeClsB=(activeV&&activeV.clsB)||s.clsB||'';
    const defaultPrompt=(s.isSvgLayers&&SVG16_MODES[SVG16_MODE])?SVG16_MODES[SVG16_MODE].prompt:((activeV&&activeV.prompt!==undefined)?activeV.prompt:(s.prompt!==undefined?s.prompt:''));
    const activePrompt=(CUSTOM_PROMPTS[s.num]!==undefined)?CUSTOM_PROMPTS[s.num]:defaultPrompt;
    const TM_MODES=[
      {code:'response_modalities=["text", "image"]',label:'Авто-выбор модели (по умолчанию)',
       out:'<strong>Nano Banana 3 → Чистый текст (без картинки):</strong><span>«Векторный контейнер SVG оправдан, когда поверх растрового фото или акварели лежат живые редактируемые шрифты &lt;text&gt;, логотипы и плашки — как в журнальной вёрстке. А вот просто обернуть плоский JPEG в &lt;image&gt; без векторных слоёв — действительно псевдовектор.»</span>'},
      {code:'response_modalities=["text"]',label:'Только текст (аудит макета без рендера)',
       out:'<strong>Nano Banana 3 → Текстовый разбор (0 затрат на рендер):</strong><span>«1) Увеличь контраст заголовка на +25%. 2) Смести акцентный объект на правую треть кадра. 3) Для печати в Illustrator запроси task="svg_layering", чтобы шрифт остался живым.»</span>'},
      {code:'response_modalities=["image"]',label:'Только картинка (чистый пайплайн)',
       out:'<strong>Nano Banana 3 → Только бинарное изображение:</strong><span>Текстовые комментарии отключены. API возвращает строго готовый PNG/JPEG — удобно для пакетной генерации карточек, спрайтов и авто-вёрстки.</span>'}
    ];
    const refsArr=s.isMultiRef?(MULTI_REFS[s.num]||[]):[];
    const bodyA=s.isTextMode
      ? `<div class="mode-pills">${TM_MODES.map((m,idx)=>`<button class="mode-pill ${TEXT_MODE===idx?'on':''}" data-tm="${idx}"><strong>${escXml(m.code)}</strong><span>${escXml(m.label)}</span></button>`).join('')}</div>`
      : (s.isQueue
      ? `<div class="q-list">${Q_JOBS.map((j,idx)=>`<div class="q-item"><div class="q-top"><span>${escXml(j.label)}</span><span style="color:var(--accent)">${escXml(j.st)} (${j.pct}%)</span></div><div class="q-bar"><div class="q-fill" style="width:${j.pct}%"></div></div><div style="display:flex;gap:6px"><button class="sm" data-q-step="${idx}">Обновить статус</button><button class="sm" data-q-del="${idx}">cancel(id)</button></div></div>`).join('')}</div>`
      : (activeThoughts
        ? `<div class="thought-box">${activeThoughts.map(x=>`<div class="thought-step"><strong>${escXml(x.t)}</strong><span>${escXml(x.b)}</span></div>`).join('')}</div>`
        : (s.isMaskPaint
          ? `<div class="mask-wrap" id="maskWrap"><img id="maskBaseImg" alt="Base" src="${activeImgA}"><canvas id="maskCanvas"></canvas></div>
             <div class="mask-bar">
               <strong style="font-size:12px">Кисть:</strong>
               <input id="maskBrushIn" type="range" min="10" max="80" value="${MASK_BRUSH}" style="width:74px;accent-color:var(--accent)">
               <span id="maskBrushLbl" style="min-width:30px;font-weight:700">${MASK_BRUSH}px</span>
               <strong style="font-size:12px;margin-left:4px">Мягкость:</strong>
               <input id="maskFeatherIn" type="range" min="0" max="40" value="${MASK_FEATHER}" style="width:74px;accent-color:var(--accent)">
               <span id="maskFeatherLbl" style="min-width:30px;font-weight:700">${MASK_FEATHER}px</span>
               <button id="maskDlBtn" class="sm">&#11015; Скачать маску (.png)</button>
               <button id="maskClearBtn" class="sm">Очистить</button>
               <span id="maskInfoLbl" style="color:var(--accent);font-weight:700;margin-left:auto">${MASK_STROKES[s.num]?'Маска готова':'Закрась область'}</span>
             </div>`
          : (s.isMultiRef && refsArr.length===1
            ? `<div style="display:flex;justify-content:space-between;align-items:center;gap:8px;margin-bottom:4px">
                 <strong style="font-size:12.5px">1 фото: ${escXml(refsArr[0].name)}${refsArr[0].w?` (${refsArr[0].w}×${refsArr[0].h} → Auto ${refsArr[0].ratio})`:''}</strong>
                 <button id="clearRefsBtn" class="sm">Сбросить</button>
               </div>
               <img class="slot-img" alt="${escXml(refsArr[0].name)}" src="${refsArr[0].dataUrl}">`
            : (s.isMultiRef && refsArr.length>1
            ? `<div style="display:flex;justify-content:space-between;align-items:center;gap:8px;margin-bottom:4px">
                 <strong style="font-size:13px">Загружено фото: ${refsArr.length} / 6${refsArr[refsArr.length-1].w?` (посл.: ${refsArr[refsArr.length-1].w}×${refsArr[refsArr.length-1].h} → Auto ${refsArr[refsArr.length-1].ratio})`:''}</strong>
                 <button id="clearRefsBtn" class="sm">Сбросить</button>
               </div>
               <div class="ref-strip">${refsArr.map((r,idx)=>`<div class="ref-thumb" title="${escXml(r.name)}"><img src="${r.dataUrl}" alt="${escXml(r.name)}"><span style="display:block;font-size:10px;text-align:center;color:var(--mute)">${idx+1}${r.ratio?' · '+r.ratio:''}</span></div>`).join('')}</div>`
            : (activeImgA?`<img class="slot-img ${s.clsA||''}" alt="Before" src="${activeImgA}">`:escXml(s.slotA)))))));
    const hasLiveSvg=!s.isSvgEffectsLab&&Boolean(LIVE_SVG_XML[s.num]);
    const rawBodyB=hasLiveSvg
      ? `<div class="svg-live-wrap" id="apiSvgHost"></div>`
      : (s.isTextMode
      ? `<div class="thought-box"><div class="thought-step">${TM_MODES[TEXT_MODE].out}</div><div class="thought-step"><strong>Почему это работает?</strong><span>Nano Banana 3 построена на нативно мультимодальной архитектуре Gemini: понимание текста и генерация пикселей живут в одной модели.</span></div></div>`
      : (s.isQueue
      ? `<div class="thought-box">
          <div class="thought-step"><strong>store=${Q_STORE?'True (сохранять сессию)':'False (приватный режим — 0 следов на сервере)'}</strong><span>Переключи режим хранения данных на сервере Google одним кликом.</span><div style="margin-top:6px"><button id="qStoreBtn" class="sm ${Q_STORE?'':'btn-red'}">${Q_STORE?'Включить приватность (store=False)':'Приватность активна (store=False)'}</button></div></div>
          <div class="thought-step"><strong>stream=True // Живой поток мыслей</strong><span>1. Планирую 4K свет → 2. Проверяю геометрию → 3. Рендерю финальные пиксели...</span></div>
        </div>`
      : (s.isWorkflowCard
        ? `<div class="thought-box">
            <div class="thought-step"><strong>1. Nano Banana 3 → G-Buffer</strong><span>Генерирует 3 выровненные по пикселям карты: цвет (Albedo), глубину (Depth Map) и нормали (Normal Map).</span></div>
            <div class="thought-step"><strong>2. Код (WebGL / Three.js) → 60 FPS</strong><span>Лёгкий GLSL-шейдер читает эти карты и двигает свет или 3D-параллакс за курсором без повторных вызовов ИИ.</span></div>
            <div class="thought-step"><strong>Живой пример Google:</strong><span><a href="https://aistudio.google.com/apps?source=showcase&showcaseTag=all" target="_blank" rel="noopener">Открыть Arch Build Engine в Google AI Studio Showcase &rarr;</a></span></div>
          </div>`
        : (s.isFocusStack
          ? `<div class="widget-box" id="focusBox"><canvas id="focusCanvas"></canvas></div>`
          : (s.isSpriteAnim
            ? `<div class="widget-box light-grid" id="spriteBox"><canvas id="spriteCanvas"></canvas></div>`
            : (s.isSvgLayers
              ? `<div class="svg-stage" id="svgStage">${s.svgLayers.map((l,idx)=>`<img data-lid="${l.id}" data-lidx="${idx}" class="${SVG_VIS[l.id]===false?'off':''}" alt="${escXml(l.name)}" src="${l.src}">`).join('')}</div>`
              : (activeImgB?`<img class="slot-img ${activeClsB}" alt="After" src="${activeImgB}">`:escXml(s.slotB))))))));
    const bodyB=(!s.isSvgEffectsLab&&isPend)
      ? `<div style="padding:28px 12px;text-align:center;font-weight:800;color:var(--accent)">Генерация идёт в фоне…<div style="font-size:13px;font-weight:500;color:var(--sub);margin-top:6px">Можешь свободно листать другие разделы — результат сохранится здесь</div></div>`
      : ((!s.isSvgEffectsLab&&genRes&&genRes.image_b64)
        ? `<img class="slot-img" alt="Live Result" src="data:${genRes.mime||'image/png'};base64,${genRes.image_b64}">`
        : ((!s.isSvgEffectsLab&&genRes&&genRes.error)
          ? `<div style="padding:18px;color:var(--accent);font-size:13.5px">${escXml(genRes.error)}</div>`
          : rawBodyB));
    const acetateUI=s.isAcetate?`
      <div class="cta-bar">
        <a class="cta-link" href="https://aistudio.google.com/apps/bundled/acetate?showPreview=true&showAssistant=true" target="_blank" rel="noopener">Открыть пример просмотрщика слоёв (Acetate) в новой вкладке &rarr;</a>
      </div>`:'';
    const svgFxUI=s.isSvgEffectsLab?`
      <div class="layer-bar" style="flex-direction:column;align-items:stretch;gap:8px">
        <strong style="font-size:14px">4 оригинальных пресета Scene-Aware SVG (реальный вызов <code>task="svg_layering"</code>):</strong>
        <div style="display:flex;flex-wrap:wrap;gap:6px">
          ${s.svgPresets.map((p,idx)=>`<button class="sm ${SVG_PRESET===idx?'btn-red':''}" data-svg-preset="${idx}">${escXml(p.label)}</button>`).join('')}
        </div>
        <span style="font-size:12.5px;color:var(--sub)">Выбери эффект — промпт подставится в поле под кнопками. Нажми «Сгенерировать» (с Vertex API или AI Studio), и новый <code>.svg</code> появится в большом интерактивном окне ниже (скриншоты DeepMind сверху остаются нетронутыми).</span>
      </div>`:'';
    const svgLabCardUI=s.isSvgEffectsLab?`
      <div class="svg-lab-card" id="svgGenCard">
        <div class="layer-bar" style="justify-content:space-between;border:0;padding:0">
          <strong style="font-size:14.5px">Большой живой SVG-стенд Nano Banana 3 (<code>task="svg_layering"</code>)</strong>
          <div style="display:flex;gap:6px;flex-wrap:wrap">
            <button id="labResetBtn" class="sm">&#8634; Авторский пример (PRISM)</button>
            <button id="labDlStd" class="sm btn-red">&#11015; Скачать .svg (Standard)</button>
            <button id="labDlAi" class="sm">&#11015; Для Illustrator v25</button>
          </div>
        </div>
        <span style="font-size:12px;color:var(--mute)">Двигай слои ползунками или мышкой прямо по сцене &middot; Standard .svg — с полными SVG-фильтрами преломления (Chrome / Inkscape / Google Flow); Для Illustrator v25 — чистые слои и живой &lt;text&gt; без фильтров, т.к. AI v25 не исполняет &lt;feDisplacementMap&gt;.</span>
        <div class="svg-live-wrap svg-lab-view" id="svgLabHost"><div style="color:#E8E8E5;padding:24px;font-weight:700">Загрузка живого SVG...</div></div>
        <div id="svgLabToolsHost"></div>
      </div>`:'';
    const svgLiveToolsUI=s.isSvgLayers?`<div id="svgLiveToolsHost"></div>`:'';
    const focusUI=s.isFocusStack?`
      <div class="layer-bar">
        <strong style="font-size:13.5px">Focus Stack (глубина резкости):</strong>
        <input id="focusSlider" type="range" min="0" max="100" value="${FOCUS_VAL}" style="flex:1;min-width:150px;accent-color:var(--accent)">
        <span id="focusLabel" style="font-size:13px;font-weight:800;min-width:140px;text-align:right">Изумруд (центр)</span>
      </div>
      ${s.focusFrames?`
      <div class="layer-bar" style="gap:8px">
        <strong style="font-size:13px">3 реальных кадра:</strong>
        <button class="sm" data-foc-step="0">Кадр 1 · Передний сланец</button>
        <button class="sm" data-foc-step="50">Кадр 2 · Изумруд (центр)</button>
        <button class="sm" data-foc-step="100">Кадр 3 · Задний фон</button>
      </div>`:''}`:'';
    const focusPromptsUI=(s.isFocusStack&&s.focusPrompts)?`
      <div class="layer-bar" style="flex-direction:column;align-items:stretch;gap:10px">
        <strong style="font-size:14px">Все 4 промпта для разных плоскостей фокуса (через <code>previous_interaction_id</code>):</strong>
        <div class="prompt-grid">
          ${s.focusPrompts.map((fp,idx)=>`
            <div class="prompt-item">
              <strong>${escXml(fp.step)}</strong>
              <pre>${escXml(fp.prompt)}</pre>
              <button class="sm" data-cp-txt="${escXml(fp.prompt)}">Скопировать шаг ${idx+1}</button>
            </div>`).join('')}
        </div>
        <div class="sec-badge">
          <strong>Как собрать кадры воедино в браузере:</strong>
          <span>1) Сгенерируй Шаг 1 и сохрани его <code>base.id</code>. 2) Отправь Шаги 2, 3 и 4 с <code>previous_interaction_id=base.id</code> (камера и геометрия остаются 100% идентичными). 3) Наложи выровненные кадры на HTML5 Canvas и привяжи ползунок 0..100 к плавному кроссфейду <code>globalAlpha</code>.</span>
        </div>
      </div>`:'';
    const spriteUI=s.isSpriteAnim?`
      <div class="layer-bar">
        <strong style="font-size:13.5px">Плеер спрайт-листа:</strong>
        <button id="sprPlayBtn" class="sm btn-red">${SPRITE_PLAY?'&#10074;&#10074; Пауза':'&#9654; Play'}</button>
        <button class="sm ${SPRITE_FPS===4?'on':''}" data-spr-fps="4">4 FPS</button>
        <button class="sm ${SPRITE_FPS===8?'on':''}" data-spr-fps="8">8 FPS</button>
        <button class="sm ${SPRITE_FPS===12?'on':''}" data-spr-fps="12">12 FPS</button>
        <span id="sprFrameLbl" style="margin-left:auto;font-size:13px;font-weight:800;font-variant-numeric:tabular-nums">Кадр 1 / 6</span>
      </div>`:'';
    const blenderUI=s.isBlenderNbs?`
      <div class="cta-bar">
        <a class="cta-link" href="https://superhivemarket.com/products/nano-banana-studio-ai-rendering-blender" target="_blank" rel="noopener">Открыть ATDIGIT Nano Banana Studio для Blender (Superhive Market) &rarr;</a>
      </div>`:'';
    const svgUI=s.isSvgLayers?`
      <div class="layer-bar">
        <strong style="font-size:13.5px;margin-right:4px">Готовый разбор (5 слоёв):</strong>
        ${s.svgLayers.map(l=>`<button class="sm ${SVG_VIS[l.id]!==false?'on':''}" data-svg-tgl="${l.id}">${escXml(l.name)}</button>`).join('')}
        <button id="svgAllBtn" class="sm btn-red">Показать все 5</button>
        <span style="font-size:13px;font-weight:800;margin-left:8px">Explode 3D:</span>
        <input id="svgExpSlider" type="range" min="0" max="100" value="${SVG_EXP}" style="width:110px;accent-color:var(--accent)">
      </div>
      <div class="layer-bar" style="flex-direction:column;align-items:stretch;gap:8px">
        <strong style="font-size:14px">Реальная студия <code>task="svg_layering"</code> — выбери режим работы:</strong>
        <div style="display:flex;flex-wrap:wrap;gap:6px">
          ${SVG16_MODES.map((m,idx)=>`<button class="sm ${SVG16_MODE===idx?'btn-red':''}" data-svg16-mode="${idx}">${escXml(m.label)}</button>`).join('')}
        </div>
        <span style="font-size:12.5px;color:var(--sub)">${escXml(SVG16_MODES[SVG16_MODE].hint)}</span>
      </div>`:'';
    const audioUI=s.isAudio?`
      <div class="audio-bar">
        <strong style="font-size:14px;margin-right:4px">Web Audio плеер:</strong>
        <button id="playAll" class="btn-red sm">&#9654; Вся спектрограмма (6 с)</button>
        <button id="play1" class="sm">&#9654; 1 &middot; Chime</button>
        <button id="play2" class="sm">&#9654; 2 &middot; Pulse</button>
        <button id="play3" class="sm">&#9654; 3 &middot; Sweep</button>
        <button id="stopAudio" class="sm" style="margin-left:auto">&#9632; Стоп</button>
      </div>`:'';
    const headA=(activeV&&activeV.labelA)||s.labelA||t.slotBefore;
    const headB=(activeV&&activeV.labelB)||s.labelB||(activeImgB||s.isSvgLayers||s.isFocusStack||s.isSpriteAnim?t.slotAfter:t.slotPlaceholder);
    const footA=(activeV&&activeV.footA)||s.footA||'Nano Banana 3 &middot; atdigit.unseenengine.tech';
    const footB=isPend
      ?'Запрос выполняется в фоне — можно спокойно листать остальные разделы'
      :((genRes&&genRes.status)?genRes.status:(LIVE_MODE
        ?(LOCAL_VERTEX&&!USER_KEY?'Готово к живой генерации через Vertex AI':'Готово к живой генерации через Google AI Studio API')
        :((activeV&&activeV.footB)||(s.demoVariants?`Демо-пример ${vIdx+1} из ${s.demoVariants.length} — нажми «Сгенерировать» для другого примера`:(s.footB||'Демо-пример (переключи «Демо / API» в шапке для живого запуска)')))));
    const promptVal=escXml(activePrompt);
    const canGen=Boolean(s.canGenerate);
    const rOpen=!hid('pM');
    const vidBar=s.hasVideoUrl?`
      <div style="display:flex;gap:8px;align-items:center;flex-wrap:wrap">
        <strong style="font-size:13px">Ссылка YouTube:</strong>
        <input id="videoUrlIn" type="text" style="flex:1;min-width:220px;font:13.5px Consolas,monospace;padding:6px 10px;border:2px solid var(--ink);background:var(--paper);color:var(--ink)" value="${escXml(s.videoUrl||'')}">
      </div>`:'';
    const langBar=s.isTranslate?`
      <div class="lang-bar">
        <strong style="font-size:13px">Быстрый язык перевода:</strong>
        ${['Русский','English','日本語','Español','Deutsch','Français'].map(l=>`<button class="sm" data-tr-lang="${l}">${l}</button>`).join('')}
      </div>`:'';
    const curAr=SLIDE_AR[s.num]||s.defaultAspect||'auto';
    const curSz=SLIDE_SIZE[s.num]||s.defaultSize||'2K';
    const formatBar=s.hasFormatBar?`
      <div class="lang-bar">
        <strong style="font-size:12.5px">Пропорции:</strong>
        ${[['auto','Auto (по фото)'],['1:1','1:1'],['3:2','3:2'],['4:3','4:3'],['16:9','16:9'],['9:16','9:16']].map(([val,lbl])=>`<button class="sm ${curAr===val?'btn-red':''}" data-ar-val="${val}">${lbl}</button>`).join('')}
        <strong style="font-size:12.5px;margin-left:8px">Размер:</strong>
        ${['1K','2K','4K'].map(sz=>`<button class="sm ${curSz===sz?'btn-red':''}" data-sz-val="${sz}">${sz}</button>`).join('')}
      </div>`:'';
    const i2iPresetBar=(s.i2iPresets&&s.i2iPresets.length)?`
      <div class="lang-bar">
        <strong style="font-size:12.5px">Быстрый сценарий:</strong>
        ${s.i2iPresets.map((p,idx)=>`<button class="sm" data-i2i-pre="${idx}">${escXml(p.label)}</button>`).join('')}
      </div>`:'';
    const upBar=s.isUpscale?`
      <div class="lang-bar">
        <strong style="font-size:13px">Целевое разрешение (task="upscale"):</strong>
        <button class="sm ${UPSCALE_SIZE==='2K'?'btn-red':''}" data-up-sz="2K">2K</button>
        <button class="sm ${UPSCALE_SIZE==='4K'?'btn-red':''}" data-up-sz="4K">4K</button>
        <span style="font-size:12px;color:var(--sub);margin-left:auto">8K поддерживается API только для входов >= 2K</span>
      </div>`:'';
    const runPlaceholder=s.isUpscale?'Опционально: для task="upscale" поле можно оставить пустым':'Впиши или отредактируй промпт для генерации...';
    const runUI=isCase?(canGen?(s.isUpscale?`
      <div style="display:flex;flex-direction:column;gap:8px;border-top:2px solid var(--ink);padding-top:12px">
        ${upBar}
        <div style="display:flex;gap:8px;flex-wrap:wrap;align-items:center">
          <button id="runGenBtn" class="btn-red" ${isPend?'disabled':''}>${isPend?'Генерируется в фоне...':'Апскейлить фото'}</button>
          <button id="openCodeBtn" class="${rOpen?'on':''}">${t.openCode}</button>
        </div>
      </div>`:`
      <div style="display:flex;flex-direction:column;gap:8px;border-top:2px solid var(--ink);padding-top:12px">
        ${vidBar}${i2iPresetBar}${formatBar}${langBar}${upBar}
        <div style="display:flex;gap:8px;flex-wrap:wrap;align-items:center">
          <input id="runPrompt" type="text" placeholder="${escXml(runPlaceholder)}" style="flex:1;min-width:220px;font:15px var(--font);padding:9px 12px;border:2px solid var(--ink);background:var(--paper);color:var(--ink)" value="${promptVal}">
          <button id="runGenBtn" class="btn-red" ${isPend?'disabled':''}>${isPend?'Генерируется в фоне...':t.genBtn}</button>
          <button id="cpPromptBtn" class="sm">Скопировать промпт</button>
          <button id="openCodeBtn" class="${rOpen?'on':''}">${t.openCode}</button>
        </div>
      </div>`):`
      <div style="display:flex;flex-direction:column;gap:8px;border-top:2px solid var(--ink);padding-top:12px">
        ${activePrompt&&!s.isFocusStack?`<div class="prompt-card" id="copyPromptBox">${promptVal}</div>`:''}
        <div style="display:flex;gap:8px;flex-wrap:wrap;align-items:center">
          ${activePrompt&&!s.isFocusStack?`<button id="cpPromptBtn" class="btn-red">Скопировать промпт</button>`:''}
          <button id="openCodeBtn" class="${rOpen?'on':''}">${t.openCode}</button>
        </div>
      </div>`):`
      <div style="display:flex;flex-wrap:wrap;gap:8px;align-items:center">
        <button id="openCodeBtn" class="sm ${rOpen?'on':''}">${t.openCode}</button>
      </div>`;
    const hasCustomIn=Boolean(UPLOADED_IMG[s.num]||(MULTI_REFS[s.num]&&MULTI_REFS[s.num].length));
    const resetInCtrl=hasCustomIn?`<button id="resetInBtn" class="sm" style="padding:3px 8px;font-size:12px">&#8634; Исходник</button>`:'';
    const uploadCtrl=s.allowUpload?`${resetInCtrl}<label class="sm" style="border:1.5px solid var(--ink);padding:3px 7px;cursor:pointer;font-size:12px;font-weight:700;background:var(--paper)">&#11014; ${s.isMultiRef?'Загрузить 1–6 фото':'Загрузить фото'}<input id="uploadIn" type="file" accept="image/*" ${s.isMultiRef?'multiple':''} style="display:none"></label>`:resetInCtrl;
    const hasGenOut=Boolean(!s.isSvgEffectsLab&&genRes&&(genRes.image_b64||genRes.error));
    const resetCtrl=hasGenOut?`<button id="resetGenBtn" class="sm" style="padding:3px 8px;font-size:12px">&#8634; Демо</button>`:'';
    const dlCtrl=((!isPend&&((genRes&&genRes.image_b64)||(activeImgB&&!s.hideDownload&&!s.isQueue&&!s.isTextMode&&!s.isWorkflowCard&&!s.isSvgLayers&&!s.isFocusStack&&!s.isSpriteAnim))))?`${resetCtrl}<button id="dlOutBtn" class="sm" style="padding:3px 8px;font-size:12px">&#11015; Скачать</button>`:resetCtrl;
    extra=`<div class="slots">
      <div class="slot"><div class="slot-head"><span>${escXml(headA)}</span><span style="display:flex;gap:6px;align-items:center">${uploadCtrl}<span class="slot-tag">A</span></span></div><div class="slot-body" id="liveIn">${bodyA}</div><div class="slot-foot" id="liveInFoot">${escXml(upObj?'Загружено твоё фото: '+upObj.name:footA)}</div></div>
      <div class="slot"><div class="slot-head"><span>${escXml(headB)}</span><span style="display:flex;gap:6px;align-items:center">${dlCtrl}<span class="slot-tag">B</span></span></div><div class="slot-body" id="liveOut">${bodyB}</div><div class="slot-foot" id="liveStatus">${escXml(footB)}</div></div>
    </div>${acetateUI}${svgUI}${svgFxUI}${svgLiveToolsUI}${focusUI}${typeof focusPromptsUI!=='undefined'?focusPromptsUI:''}${spriteUI}${blenderUI}${audioUI}${runUI}${svgLabCardUI}<ul class="facts">${lis}</ul>`;
  }

  const slideDirtyBtn=isSlideDirty(s.num)?`<button id="resetSlideBtn" class="sm" style="padding:3px 8px;font-size:12px">&#8634; Сбросить слайд</button>`:'';
  $('slideCard').innerHTML=`
    <canvas class="bgd" id="d3"></canvas>
    <div class="slide-bar"><span class="slide-cat">${escXml(s.cat[LG])}</span><span style="display:flex;align-items:center;gap:8px">${slideDirtyBtn}<span>${s.num} / ${SLIDES.length}</span></span></div>
    <div class="slide-main">
      <div><h1 class="slide-title">${escXml(s.title[LG])}</h1><p class="slide-lead" style="margin-top:10px">${escXml(s.lead[LG])}</p></div>
      ${extra}
    </div>`;
  renderIndex();
  if($('resetSlideBtn'))$('resetSlideBtn').onclick=()=>resetSlideState(s.num);
  if($('resetInBtn'))$('resetInBtn').onclick=()=>{
    delete UPLOADED_IMG[s.num];delete MULTI_REFS[s.num];delete MASK_STROKES[s.num];delete MASK_DATA_B64[s.num];
    renderSlide();showToast('Возвращён исходный учебный кадр');
  };
  if($('runPrompt'))$('runPrompt').oninput=e=>{CUSTOM_PROMPTS[s.num]=e.target.value};
  document.querySelectorAll('[data-svg16-mode]').forEach(b=>b.onclick=()=>{
    SVG16_MODE=+b.dataset.svg16Mode;
    CUSTOM_PROMPTS[s.num]=SVG16_MODES[SVG16_MODE].prompt;
    renderSlide();showToast('Режим SVG: '+SVG16_MODES[SVG16_MODE].label);
  });
  if($('cardConnect'))$('cardConnect').onclick=()=>{
    USER_KEY=$('cardKey').value.trim();$('apiKey').value=USER_KEY;
    LIVE_MODE=Boolean(USER_KEY);renderSlide();showToast(LIVE_MODE?TX[LG].keyLive:TX[LG].keyDemo);
  };
  if($('cardDemo'))$('cardDemo').onclick=()=>{LIVE_MODE=false;renderSlide();showToast(TX[LG].keyDemo)};
  if($('useVertexBtn'))$('useVertexBtn').onclick=()=>{
    LIVE_MODE=!LIVE_MODE;renderSlide();showToast(LIVE_MODE?'Живой Vertex AI включён':TX[LG].keyDemo);
  };
  if($('openCodeBtn'))$('openCodeBtn').onclick=()=>{tgl('pM','pS')};
  if($('cpPromptBtn'))$('cpPromptBtn').onclick=()=>{
    const pr=$('runPrompt')?$('runPrompt').value.trim():($('copyPromptBox')?$('copyPromptBox').textContent.trim():(s.prompt||''));
    copyText(pr,'Промпт скопирован в буфер!');
  };
  document.querySelectorAll('[data-cp-txt]').forEach(b=>b.onclick=()=>copyText(b.dataset.cpTxt,'Промпт скопирован в буфер!'));
  document.querySelectorAll('[data-tr-lang]').forEach(b=>b.onclick=()=>{
    const l=b.dataset.trLang;
    const pr=`Translate ALL visible text in this uploaded image into ${l}, keeping the exact object, scene, fonts, metal reflections, lighting, and perspective identical.`;
    if($('runPrompt'))$('runPrompt').value=pr;
    showToast('Язык перевода выбран: '+l);
  });
  document.querySelectorAll('[data-ar-val]').forEach(b=>b.onclick=()=>{
    SLIDE_AR[s.num]=b.dataset.arVal;
    document.querySelectorAll('[data-ar-val]').forEach(x=>x.classList.toggle('btn-red',x.dataset.arVal===SLIDE_AR[s.num]));
    showToast('Пропорции: '+(SLIDE_AR[s.num]==='auto'?'Auto (по фото)':SLIDE_AR[s.num]));
  });
  document.querySelectorAll('[data-sz-val]').forEach(b=>b.onclick=()=>{
    SLIDE_SIZE[s.num]=b.dataset.szVal;
    document.querySelectorAll('[data-sz-val]').forEach(x=>x.classList.toggle('btn-red',x.dataset.szVal===SLIDE_SIZE[s.num]));
    showToast('Нативный размер: '+SLIDE_SIZE[s.num]);
  });
  document.querySelectorAll('[data-i2i-pre]').forEach(b=>b.onclick=()=>{
    const pre=s.i2iPresets&&s.i2iPresets[+b.dataset.i2iPre];
    if(!pre)return;
    SLIDE_AR[s.num]=pre.aspect;SLIDE_SIZE[s.num]=pre.size;CUSTOM_PROMPTS[s.num]=pre.prompt;
    renderSlide();showToast('Сценарий: '+pre.label);
  });
  document.querySelectorAll('[data-up-sz]').forEach(b=>b.onclick=()=>{
    UPSCALE_SIZE=b.dataset.upSz;
    document.querySelectorAll('[data-up-sz]').forEach(x=>x.classList.toggle('btn-red',x.dataset.upSz===UPSCALE_SIZE));
    showToast('Целевой размер апскейла: '+UPSCALE_SIZE);
  });
  document.querySelectorAll('[data-svg-preset]').forEach(b=>b.onclick=()=>{
    SVG_PRESET=+b.dataset.svgPreset;
    const pre=s.svgPresets&&s.svgPresets[SVG_PRESET];
    if(pre&&$('runPrompt'))$('runPrompt').value=pre.prompt;
    document.querySelectorAll('[data-svg-preset]').forEach(x=>x.classList.toggle('btn-red',+x.dataset.svgPreset===SVG_PRESET));
    showToast('Пресет подставлен: '+(pre?pre.label:'SVG'));
  });
  if($('clearRefsBtn'))$('clearRefsBtn').onclick=()=>{MULTI_REFS[s.num]=[];renderSlide();showToast('Набор референсов очищен')};
  if($('uploadIn'))$('uploadIn').onchange=async e=>{
    const files=Array.from(e.target.files||[]);if(!files.length)return;
    const readF=f=>new Promise(res=>{
      const rd=new FileReader();
      rd.onload=()=>{
        const dataUrl=String(rd.result||'');
        const m=dataUrl.match(/^data:([^;]+);base64,(.+)$/);
        if(!m){res(null);return;}
        getImgDims(dataUrl).then(dm=>res({name:f.name,mime:m[1],b64:m[2],dataUrl,w:dm?dm.w:0,h:dm?dm.h:0,ratio:dm?dm.ratio:''}));
      };
      rd.readAsDataURL(f);
    });
    if(s.isMultiRef){
      const loaded=(await Promise.all(files.slice(0,6).map(readF))).filter(Boolean);
      const cur=MULTI_REFS[s.num]||[];
      MULTI_REFS[s.num]=cur.concat(loaded).slice(0,6);
      renderSlide();showToast(`Загружено референсов: ${MULTI_REFS[s.num].length}`);
    }else{
      const item=await readF(files[0]);
      if(item){
        UPLOADED_IMG[s.num]=item;
        delete MASK_STROKES[s.num];delete MASK_DATA_B64[s.num];
        renderSlide();showToast('Фото загружено: '+files[0].name+(item.ratio?` (${item.w}×${item.h} → Auto ${item.ratio})`:''));
      }
    }
  };
  if(s.isMaskPaint&&$('maskCanvas')&&$('maskBaseImg')){
    const imgEl=$('maskBaseImg'),mc=$('maskCanvas'),wrap=$('maskWrap');
    let drawing=false,lx=0,ly=0;
    const initMaskCanvas=()=>{
      if(!imgEl.naturalWidth||!$('maskCanvas'))return;
      if(mc.width!==imgEl.naturalWidth||mc.height!==imgEl.naturalHeight){
        mc.width=imgEl.naturalWidth;mc.height=imgEl.naturalHeight;
        if(MASK_DATA_B64[s.num]){
          const prev=new Image();
          prev.onload=()=>{mc.getContext('2d').drawImage(prev,0,0,mc.width,mc.height)};
          prev.src=MASK_DATA_B64[s.num];
        }
      }
      const ir=imgEl.getBoundingClientRect(),wr=wrap.getBoundingClientRect();
      if(ir.width>0&&wr.width>0){
        const scale=Math.min(ir.width/imgEl.naturalWidth,ir.height/imgEl.naturalHeight);
        const rw=imgEl.naturalWidth*scale,rh=imgEl.naturalHeight*scale;
        const left=(ir.left-wr.left)+(ir.width-rw)/2,top=(ir.top-wr.top)+(ir.height-rh)/2;
        mc.style.left=left+'px';mc.style.top=top+'px';mc.style.width=rw+'px';mc.style.height=rh+'px';
      }
    };
    const pt=ev=>{
      const r=mc.getBoundingClientRect();
      return{x:(ev.clientX-r.left)*(mc.width/Math.max(1,r.width)),y:(ev.clientY-r.top)*(mc.height/Math.max(1,r.height))};
    };
    const paint=(x0,y0,x1,y1)=>{
      const g=mc.getContext('2d');
      const sc=mc.width/Math.max(1,mc.getBoundingClientRect().width);
      const rBrush=Math.max(2,(MASK_BRUSH*sc)/2);
      const rFeath=MASK_FEATHER*sc;
      if(MASK_FEATHER<=0){
        g.strokeStyle='rgba(240,64,42,0.82)';g.fillStyle='rgba(240,64,42,0.82)';
        g.lineCap='round';g.lineJoin='round';g.lineWidth=rBrush*2;
        g.beginPath();g.moveTo(x0,y0);g.lineTo(x1,y1);g.stroke();
      }else{
        const dist=Math.hypot(x1-x0,y1-y0),step=Math.max(2,rBrush*0.35),steps=Math.max(1,Math.ceil(dist/step));
        const rOut=rBrush+rFeath,rIn=Math.max(0.5,rBrush*0.45);
        for(let i=0;i<=steps;i++){
          const cx=x0+(x1-x0)*(i/steps),cy=y0+(y1-y0)*(i/steps);
          const gr=g.createRadialGradient(cx,cy,rIn,cx,cy,rOut);
          gr.addColorStop(0,'rgba(240,64,42,0.52)');
          gr.addColorStop(0.55,'rgba(240,64,42,0.22)');
          gr.addColorStop(1,'rgba(240,64,42,0)');
          g.fillStyle=gr;g.beginPath();g.arc(cx,cy,rOut,0,7);g.fill();
        }
      }
      MASK_STROKES[s.num]=true;
      if($('maskInfoLbl'))$('maskInfoLbl').textContent='Маска готова';
    };
    mc.onpointerdown=ev=>{ev.preventDefault();mc.setPointerCapture(ev.pointerId);drawing=true;const p=pt(ev);lx=p.x;ly=p.y;paint(lx,ly,lx+0.1,ly+0.1)};
    mc.onpointermove=ev=>{if(!drawing)return;const p=pt(ev);paint(lx,ly,p.x,p.y);lx=p.x;ly=p.y};
    const endPaint=()=>{if(drawing){drawing=false;try{MASK_DATA_B64[s.num]=mc.toDataURL('image/png')}catch(_){}}};
    mc.onpointerup=endPaint;mc.onpointercancel=endPaint;
    imgEl.onload=initMaskCanvas;if(imgEl.complete)setTimeout(initMaskCanvas,40);
    if($('maskBrushIn'))$('maskBrushIn').oninput=e=>{MASK_BRUSH=+e.target.value;if($('maskBrushLbl'))$('maskBrushLbl').textContent=MASK_BRUSH+'px'};
    if($('maskFeatherIn'))$('maskFeatherIn').oninput=e=>{MASK_FEATHER=+e.target.value;if($('maskFeatherLbl'))$('maskFeatherLbl').textContent=MASK_FEATHER+'px'};
    if($('maskDlBtn'))$('maskDlBtn').onclick=()=>{
      if(!MASK_STROKES[s.num]){showToast('Сначала нарисуй маску на фото слева');return}
      const w=imgEl.naturalWidth||mc.width,h=imgEl.naturalHeight||mc.height;
      const url=buildMaskPngDataUrl(mc,w,h);
      const a=document.createElement('a');a.href=url;a.download=`unseen_banana_s${s.num}_mask.png`;
      document.body.appendChild(a);a.click();document.body.removeChild(a);
      showToast(`Скачана маска unseen_banana_s${s.num}_mask.png`);
    };
    if($('maskClearBtn'))$('maskClearBtn').onclick=()=>{
      mc.getContext('2d').clearRect(0,0,mc.width,mc.height);
      delete MASK_STROKES[s.num];delete MASK_DATA_B64[s.num];
      if($('maskInfoLbl'))$('maskInfoLbl').textContent='Закрась область на фото';
      showToast('Маска очищена');
    };
  }
  const mountInteractiveSvg=(hostEl,toolsEl,xml,num,allowRevert5)=>{
    if(!xml||!hostEl)return;
    const parser=new DOMParser();
    const doc=parser.parseFromString(xml,'image/svg+xml');
    const svgEl=doc.documentElement;
    if(!svgEl||svgEl.nodeName.toLowerCase()!=='svg'){hostEl.textContent='SVG parse error';return}
    svgEl.removeAttribute('width');svgEl.removeAttribute('height');
    svgEl.style.width='100%';svgEl.style.height='auto';svgEl.style.display='block';
    // Ensure inverted outside masks have a white backdrop so shifting silhouette doesn't clip edge text
    svgEl.querySelectorAll('defs mask').forEach(m=>{
      const id=(m.id||'').toLowerCase();
      if(id.includes('outside')&&!m.querySelector('rect[fill="#ffffff"],rect[fill="#fff"],rect[fill="white"]')){
        const r=doc.createElementNS('http://www.w3.org/2000/svg','rect');
        r.setAttribute('x','-400');r.setAttribute('y','-400');r.setAttribute('width','2400');r.setAttribute('height','2000');r.setAttribute('fill','#ffffff');
        m.insertBefore(r,m.firstChild);
      }
    });
    hostEl.innerHTML='';hostEl.appendChild(document.importNode(svgEl,true));
    const mounted=hostEl.querySelector('svg');
    if(!toolsEl||!mounted)return;
    // Record original x/y of mask <image> & filter <feImage> so optical refraction glides WITH foreground crystal!
    const fxNodes=Array.from(mounted.querySelectorAll('defs mask image, defs filter feImage')).map(el=>({
      el,
      ox:parseFloat(el.getAttribute('x')||'0')||0,
      oy:parseFloat(el.getAttribute('y')||'0')||0
    }));
    const texts=Array.from(mounted.querySelectorAll('text')).slice(0,8);
    const defsEl=mounted.querySelector('defs');
    const defsGroups=defsEl?Array.from(defsEl.querySelectorAll('g[id]')):[];
    const topGroups=Array.from(mounted.children).filter(el=>el.tagName.toLowerCase()==='g'&&el.id&&!el.id.toLowerCase().includes('background'));
    const groups=(defsGroups.length?defsGroups:topGroups).slice(0,8);
    const isTextGroup=g=>Boolean(g.querySelector('text'))||/(title|text|head|caption|word)/i.test(g.id||'');
    const gState=groups.map(()=>({dx:0,dy:0,vis:true}));
    toolsEl.innerHTML=`
      <div class="svg-dom-tools" style="flex-direction:column;align-items:stretch;gap:8px;margin-top:8px">
        <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:6px">
          <strong style="font-size:14px">Редактор живого SVG (&lt;text&gt; и группы &lt;defs&gt; &gt; &lt;g&gt;):</strong>
          ${allowRevert5?`<button id="revert5LayersBtn" class="sm">&#8634; Вернуться к 5 слоям</button>`:''}
          ${!s.isSvgEffectsLab?`<div style="display:flex;gap:6px"><button id="apiSvgDlStd" class="sm btn-red">&#11015; Скачать .svg</button><button id="apiSvgDlAi" class="sm">&#11015; Для Illustrator v25</button></div>`:''}
        </div>
        ${texts.length?`<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:6px">${texts.map((tn,idx)=>`<label style="display:flex;flex-direction:column;gap:3px;font-size:12px"><span>&lt;text&gt; #${idx+1}:</span><input type="text" data-svg-edit-t="${idx}" value="${escXml(tn.textContent||'')}" style="font:13px var(--font);padding:5px 8px;border:1.5px solid var(--ink);background:var(--paper);color:var(--ink)"></label>`).join('')}</div>`:'<span class="sub" style="font-size:12.5px">В этом SVG тегов &lt;text&gt; нет — двигай слои &lt;g&gt; ниже.</span>'}
        ${groups.length?`<div style="display:flex;flex-direction:column;gap:6px;border-top:1px solid var(--ring);padding-top:6px"><strong style="font-size:12.5px">Слои &lt;g&gt; (преломление и маска двигаются синхронно с объектом):</strong>${groups.map((g,idx)=>`<div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap"><button class="sm on" data-api-g-vis="${idx}">${escXml(g.id)}</button><span style="font-size:11.5px">X:</span><input type="range" min="-240" max="240" value="0" data-api-g-x="${idx}" style="width:110px;accent-color:var(--accent)"><span style="font-size:11.5px">Y:</span><input type="range" min="-160" max="160" value="0" data-api-g-y="${idx}" style="width:90px;accent-color:var(--accent)"><span style="font-size:11.5px;color:var(--mute);min-width:74px" data-api-g-lbl="${idx}">0, 0</span></div>`).join('')}</div>`:''}
      </div>`;
    const applyGroupShift=idx=>{
      const g=groups[idx],stG=gState[idx];if(!g)return;
      g.setAttribute('transform',`translate(${stG.dx}, ${stG.dy})`);
      if(!isTextGroup(g)){
        fxNodes.forEach(n=>{
          n.el.setAttribute('x',String(n.ox+stG.dx));
          n.el.setAttribute('y',String(n.oy+stG.dy));
        });
      }
      const lb=toolsEl.querySelector(`[data-api-g-lbl="${idx}"]`);if(lb)lb.textContent=`${stG.dx}, ${stG.dy}`;
    };
    toolsEl.querySelectorAll('[data-svg-edit-t]').forEach(inp=>{
      inp.oninput=()=>{const tn=texts[+inp.dataset.svgEditT];if(tn)tn.textContent=inp.value};
    });
    toolsEl.querySelectorAll('[data-api-g-vis]').forEach(btn=>{
      btn.onclick=()=>{
        const g=groups[+btn.dataset.apiGVis];if(!g)return;
        const hide=g.style.display!=='none';
        g.style.display=hide?'none':'';btn.classList.toggle('on',!hide);
      };
    });
    toolsEl.querySelectorAll('[data-api-g-x]').forEach(sl=>{
      sl.oninput=()=>{const idx=+sl.dataset.apiGX;gState[idx].dx=+sl.value;applyGroupShift(idx)};
    });
    toolsEl.querySelectorAll('[data-api-g-y]').forEach(sl=>{
      sl.oninput=()=>{const idx=+sl.dataset.apiGY;gState[idx].dy=+sl.value;applyGroupShift(idx)};
    });
    // Direct drag on mounted SVG moves active layer (default: first non-text foreground layer or layer 0)
    if(groups.length){
      let activeDragIdx=Math.max(0,groups.findIndex(g=>!isTextGroup(g)));
      let dragStart=null,startDx=0,startDy=0;
      mounted.style.cursor='grab';
      mounted.onpointerdown=ev=>{
        if(ev.button!==0)return;
        ev.preventDefault();mounted.setPointerCapture(ev.pointerId);
        mounted.style.cursor='grabbing';
        dragStart={x:ev.clientX,y:ev.clientY};
        startDx=gState[activeDragIdx].dx;startDy=gState[activeDragIdx].dy;
      };
      mounted.onpointermove=ev=>{
        if(!dragStart)return;
        const r=mounted.getBoundingClientRect();
        const vb=(mounted.getAttribute('viewBox')||'0 0 1200 900').trim().split(/[\s,]+/);
        const sx=(+vb[2]||1200)/Math.max(1,r.width),sy=(+vb[3]||900)/Math.max(1,r.height);
        const ndx=Math.max(-240,Math.min(240,Math.round(startDx+(ev.clientX-dragStart.x)*sx)));
        const ndy=Math.max(-160,Math.min(160,Math.round(startDy+(ev.clientY-dragStart.y)*sy)));
        gState[activeDragIdx].dx=ndx;gState[activeDragIdx].dy=ndy;
        const slx=toolsEl.querySelector(`[data-api-g-x="${activeDragIdx}"]`),sly=toolsEl.querySelector(`[data-api-g-y="${activeDragIdx}"]`);
        if(slx)slx.value=String(ndx);if(sly)sly.value=String(ndy);
        applyGroupShift(activeDragIdx);
      };
      const endDrag=()=>{dragStart=null;mounted.style.cursor='grab'};
      mounted.onpointerup=endDrag;mounted.onpointercancel=endDrag;
      toolsEl.querySelectorAll('[data-api-g-vis]').forEach(btn=>{
        btn.addEventListener('pointerdown',()=>{activeDragIdx=+btn.dataset.apiGVis});
      });
    }
    if($('revert5LayersBtn'))$('revert5LayersBtn').onclick=()=>{delete LIVE_SVG_XML[num];renderSlide();showToast('Возвращены 5 слоёв автомобиля')};
    if($('apiSvgDlStd'))$('apiSvgDlStd').onclick=async()=>{
      const out=await svgPrepareExport(mounted,false);
      triggerDownloadText(`unseen_banana_s${num}_live.svg`,out,'image/svg+xml;charset=utf-8');
      showToast('Скачан живой .svg!');
    };
    if($('apiSvgDlAi'))$('apiSvgDlAi').onclick=async()=>{
      const out=await svgPrepareExport(mounted,true);
      triggerDownloadText(`unseen_banana_s${num}_illustrator_v25.svg`,out,'image/svg+xml;charset=utf-8');
      showToast('Скачан .svg (xlink:href) для Adobe Illustrator v25!');
    };
    if($('labDlStd'))$('labDlStd').onclick=async()=>{
      const out=await svgPrepareExport(mounted,false);
      triggerDownloadText(`unseen_banana_s${num}_live.svg`,out,'image/svg+xml;charset=utf-8');
      showToast('Скачан живой .svg!');
    };
    if($('labDlAi'))$('labDlAi').onclick=async()=>{
      const out=await svgPrepareExport(mounted,true);
      triggerDownloadText(`unseen_banana_s${num}_illustrator_v25.svg`,out,'image/svg+xml;charset=utf-8');
      showToast('Скачан .svg (xlink:href) для Adobe Illustrator v25!');
    };
  };
  if(s.isSvgEffectsLab){
    if(GEN_PENDING[s.num]){
      if($('svgLabHost'))$('svgLabHost').innerHTML=`<div style="color:#F4F4F2;padding:28px 16px;text-align:center;font-weight:800">Генерация нового SVG идёт в фоне…<div style="font-size:13px;font-weight:500;color:#ccc;margin-top:6px">Можешь листать другие разделы — готовый SVG появится здесь</div></div>`;
      if($('svgLabToolsHost'))$('svgLabToolsHost').innerHTML='';
    }else{
      ensureLabSvg(s.num).then(xml=>{
        if(SLIDES[CUR].num!==s.num||GEN_PENDING[s.num])return;
        if(xml&&$('svgLabHost'))mountInteractiveSvg($('svgLabHost'),$('svgLabToolsHost'),xml,s.num,false);
      });
    }
    if($('labResetBtn'))$('labResetBtn').onclick=async()=>{
      delete LIVE_SVG_XML[s.num];delete GEN_PENDING[s.num];delete GEN_RESULT[s.num];
      const xml=await ensureLabSvg(s.num);
      if(xml&&$('svgLabHost'))mountInteractiveSvg($('svgLabHost'),$('svgLabToolsHost'),xml,s.num,false);
      showToast('Загружен готовый авторский SVG PRISM');
    };
  }else if(LIVE_SVG_XML[s.num]&&!isPend&&$('apiSvgHost')){
    mountInteractiveSvg($('apiSvgHost'),$('svgLiveToolsHost'),LIVE_SVG_XML[s.num],s.num,Boolean(s.isSvgLayers));
  }
  if($('resetGenBtn'))$('resetGenBtn').onclick=()=>{delete GEN_RESULT[s.num];renderSlide();showToast('Показан исходный демо-пример')};
  if($('dlOutBtn'))$('dlOutBtn').onclick=()=>{
    const img=$('liveOut')&&$('liveOut').querySelector('img');
    if(!img||!img.src){showToast('Нет изображения для скачивания');return}
    const a=document.createElement('a');
    a.href=img.src;
    const ext=img.src.includes('image/png')||img.src.toLowerCase().endsWith('.png')?'png':'jpg';
    a.download=`unseen_banana_s${s.num}.${ext}`;
    document.body.appendChild(a);a.click();document.body.removeChild(a);
    showToast(`Скачивается unseen_banana_s${s.num}.${ext}`);
  };
  if(SPRITE_RAF){cancelAnimationFrame(SPRITE_RAF);SPRITE_RAF=0}
  if(s.isQueue){
    document.querySelectorAll('[data-q-step]').forEach(b=>b.onclick=()=>{
      const j=Q_JOBS[+b.dataset.qStep];
      j.pct=Math.min(100,j.pct+32);j.st=j.pct>=100?'Готово':'В работе...';
      renderSlide();showToast(`Статус ${j.id}: ${j.pct}%`);
    });
    document.querySelectorAll('[data-q-del]').forEach(b=>b.onclick=()=>{
      const j=Q_JOBS[+b.dataset.qDel];
      j.pct=0;j.st='Отменено (cancel)';renderSlide();showToast(`Задача ${j.id} отменена`);
    });
    if($('qStoreBtn'))$('qStoreBtn').onclick=()=>{
      Q_STORE=!Q_STORE;renderSlide();showToast(Q_STORE?'store=True (сессия сохраняется)':'store=False (приватный режим)');
    };
  }
  if(s.isFocusStack && $('focusCanvas')){
    const cv=$('focusCanvas'),box=$('focusBox'),sl=$('focusSlider'),lbl=$('focusLabel');
    const srcs=(s.focusFrames&&s.focusFrames.length===3)?s.focusFrames:[s.imgA,s.imgA,s.imgA];
    const imgs=srcs.map(src=>{const im=new Image();im.src=src;return im});
    const drawImgCover=(g,im,w,h)=>{
      const sc=Math.max(w/im.naturalWidth,h/im.naturalHeight);
      const dw=im.naturalWidth*sc,dh=im.naturalHeight*sc,dx=(w-dw)*0.5,dy=(h-dh)*0.5;
      g.drawImage(im,dx,dy,dw,dh);
    };
    const drawFocus=()=>{
      if(!$('focusCanvas'))return;
      if(!imgs.every(im=>im.complete&&im.naturalWidth))return;
      const d=devicePixelRatio||1,w=box.clientWidth||360,h=box.clientHeight||240;
      if(cv.width!==Math.round(w*d)||cv.height!==Math.round(h*d)){cv.width=Math.round(w*d);cv.height=Math.round(h*d)}
      const g=cv.getContext('2d');g.setTransform(d,0,0,d,0,0);
      const t=Math.max(0,Math.min(1,FOCUS_VAL/100));
      g.clearRect(0,0,w,h);
      if(t<=0.5){
        const k=t*2;
        g.globalAlpha=1;drawImgCover(g,imgs[0],w,h);
        g.globalAlpha=k;drawImgCover(g,imgs[1],w,h);
      }else{
        const k=(t-0.5)*2;
        g.globalAlpha=1;drawImgCover(g,imgs[1],w,h);
        g.globalAlpha=k;drawImgCover(g,imgs[2],w,h);
      }
      g.globalAlpha=1;
      g.fillStyle='rgba(20,20,20,0.72)';g.fillRect(8,h-26,228,20);
      g.fillStyle='#F4F4F2';g.font='700 11px Consolas,monospace';
      const planeName=t<0.33?'F1: FOREGROUND SLATE':(t<0.67?'F2: CENTER EMERALD':'F3: BACKGROUND');
      g.fillText(`FOCUS STACK · ${planeName}`,14,h-12);
      if(lbl)lbl.textContent=t<0.33?'Передний план (сланец)':(t<0.67?'Изумруд (центр)':'Задний план (фон)');
      document.querySelectorAll('[data-foc-step]').forEach(btn=>{
        const v=+btn.dataset.focStep;
        const active=(v===0&&t<0.33)||(v===50&&t>=0.33&&t<0.67)||(v===100&&t>=0.67);
        btn.classList.toggle('btn-red',active);
      });
    };
    imgs.forEach(im=>{im.onload=drawFocus});
    if(imgs.every(im=>im.complete))drawFocus();
    if(sl)sl.oninput=e=>{FOCUS_VAL=+e.target.value;drawFocus()};
    document.querySelectorAll('[data-foc-step]').forEach(btn=>btn.onclick=()=>{
      FOCUS_VAL=+btn.dataset.focStep;if(sl)sl.value=String(FOCUS_VAL);drawFocus();
    });
  }
  if(s.isSpriteAnim && $('spriteCanvas')){
    const cv=$('spriteCanvas'),box=$('spriteBox'),lbl=$('sprFrameLbl');
    const FRAMES=[[22,188,128,223],[168,188,128,223],[313,188,128,223],[458,188,128,223],[603,188,128,223],[749,188,128,223]];
    const im=new Image();im.src=s.imgA;
    let lastT=0;
    const drawFrame=()=>{
      if(!$('spriteCanvas')||!im.complete||!im.naturalWidth)return;
      const d=devicePixelRatio||1,w=box.clientWidth||360,h=box.clientHeight||240;
      if(cv.width!==Math.round(w*d)||cv.height!==Math.round(h*d)){cv.width=Math.round(w*d);cv.height=Math.round(h*d)}
      const g=cv.getContext('2d');g.setTransform(d,0,0,d,0,0);
      g.clearRect(0,0,w,h);
      const [sx,sy,sw,sh]=FRAMES[SPRITE_IDX%FRAMES.length];
      const sc=Math.min((w*0.72)/sw,(h*0.84)/sh);
      const dw=sw*sc,dh=sh*sc,dx=(w-dw)*0.5,dy=(h-dh)*0.5;
      g.drawImage(im,sx,sy,sw,sh,dx,dy,dw,dh);
      g.fillStyle='#141414';g.font='700 12px Consolas,monospace';
      g.fillText(`FRAME 0${(SPRITE_IDX%6)+1}/06  ·  ${SPRITE_FPS} FPS  ·  ${sw}x${sh}px`,10,h-10);
      if(lbl)lbl.textContent=`Кадр ${(SPRITE_IDX%6)+1} / 6`;
    };
    const tick=(now)=>{
      if(!$('spriteCanvas'))return;
      if(SPRITE_PLAY && now-lastT >= 1000/SPRITE_FPS){
        SPRITE_IDX=(SPRITE_IDX+1)%FRAMES.length;lastT=now;drawFrame();
      }
      SPRITE_RAF=requestAnimationFrame(tick);
    };
    im.onload=drawFrame;if(im.complete)drawFrame();
    SPRITE_RAF=requestAnimationFrame(tick);
    if($('sprPlayBtn'))$('sprPlayBtn').onclick=()=>{SPRITE_PLAY=!SPRITE_PLAY;$('sprPlayBtn').innerHTML=SPRITE_PLAY?'&#10074;&#10074; Пауза':'&#9654; Play'};
    document.querySelectorAll('[data-spr-fps]').forEach(b=>b.onclick=()=>{
      SPRITE_FPS=+b.dataset.sprFps;
      document.querySelectorAll('[data-spr-fps]').forEach(x=>x.classList.toggle('on',+x.dataset.sprFps===SPRITE_FPS));
    });
  }
  if(s.isTextMode){
    document.querySelectorAll('[data-tm]').forEach(b=>b.onclick=()=>{
      TEXT_MODE=+b.dataset.tm;renderSlide();showToast('Режим response_modalities обновлён');
    });
  }
  if(s.isSvgLayers){
    const applySvgExp=()=>{
      const k=SVG_EXP/100;
      document.querySelectorAll('#svgStage img[data-lidx]').forEach(im=>{
        const idx=+im.dataset.lidx;
        const dx=(idx-2)*k*14,dy=(2-idx)*k*9;
        im.style.transform=k>0?`translate(${dx}px, ${dy}px) scale(${1-k*0.08})`:'none';
      });
    };
    applySvgExp();
    if($('svgExpSlider'))$('svgExpSlider').oninput=e=>{SVG_EXP=+e.target.value;applySvgExp()};
    document.querySelectorAll('[data-svg-tgl]').forEach(btn=>{
      btn.onclick=()=>{
        const id=btn.dataset.svgTgl;
        SVG_VIS[id]=(SVG_VIS[id]===false);
        btn.classList.toggle('on',SVG_VIS[id]);
        const im=document.querySelector(`#svgStage img[data-lid="${id}"]`);
        if(im)im.classList.toggle('off',!SVG_VIS[id]);
      };
    });
    if($('svgAllBtn'))$('svgAllBtn').onclick=()=>{
      Object.keys(SVG_VIS).forEach(k=>SVG_VIS[k]=true);SVG_EXP=0;
      renderSlide();showToast('Все 5 слоёв SVG включены');
    };
  }
  if(s.isAudio){
    const getCtx=()=>{if(!AUDIO_CTX)AUDIO_CTX=new(window.AudioContext||window.webkitAudioContext)();if(AUDIO_CTX.state==='suspended')AUDIO_CTX.resume();return AUDIO_CTX};
    const trackNode=o=>{
      AUDIO_NODES.push(o);
      o.onended=()=>{AUDIO_NODES=AUDIO_NODES.filter(x=>x!==o);if(!AUDIO_NODES.length&&$('stopAudio'))$('stopAudio').classList.remove('on')};
      if($('stopAudio'))$('stopAudio').classList.add('on');
    };
    const playSeg=(seg,t0)=>{
      const c=getCtx(),now=t0??c.currentTime;
      if(seg===1){
        [2480,4180,5820].forEach((freq,i)=>{
          const o=c.createOscillator(),g=c.createGain();
          o.type='sine';o.frequency.setValueAtTime(freq,now);
          g.gain.setValueAtTime(0.001,now);
          g.gain.exponentialRampToValueAtTime(i===0?0.18:0.06,now+0.015);
          g.gain.exponentialRampToValueAtTime(0.0008,now+1.75);
          o.connect(g);g.connect(c.destination);trackNode(o);o.start(now);o.stop(now+1.8);
        });
      }else if(seg===2){
        [0,0.58,1.16].forEach(dt=>{
          const o=c.createOscillator(),g=c.createGain();
          o.type='triangle';o.frequency.setValueAtTime(2950,now+dt);
          o.frequency.exponentialRampToValueAtTime(2600,now+dt+0.32);
          g.gain.setValueAtTime(0.001,now+dt);
          g.gain.exponentialRampToValueAtTime(0.18,now+dt+0.02);
          g.gain.exponentialRampToValueAtTime(0.0008,now+dt+0.36);
          o.connect(g);g.connect(c.destination);trackNode(o);o.start(now+dt);o.stop(now+dt+0.38);
        });
      }else if(seg===3){
        const o=c.createOscillator(),g=c.createGain();
        o.type='sawtooth';
        const f=c.createBiquadFilter();f.type='lowpass';f.frequency.setValueAtTime(4200,now);
        o.frequency.setValueAtTime(220,now);
        o.frequency.exponentialRampToValueAtTime(5200,now+1.85);
        g.gain.setValueAtTime(0.001,now);
        g.gain.linearRampToValueAtTime(0.12,now+0.15);
        g.gain.exponentialRampToValueAtTime(0.0008,now+1.9);
        o.connect(f);f.connect(g);g.connect(c.destination);trackNode(o);o.start(now);o.stop(now+1.95);
      }
    };
    if($('play1'))$('play1').onclick=()=>{stopAllAudio();playSeg(1);showToast('▶ Сегмент 1: Bell Chime (2.5–5.8 kHz)')};
    if($('play2'))$('play2').onclick=()=>{stopAllAudio();playSeg(2);showToast('▶ Сегмент 2: Sonar Pulse (3× blips)')};
    if($('play3'))$('play3').onclick=()=>{stopAllAudio();playSeg(3);showToast('▶ Сегмент 3: Analog Synth Sweep (0.2–5.2 kHz)')};
    if($('playAll'))$('playAll').onclick=()=>{stopAllAudio();const c=getCtx(),t=c.currentTime;playSeg(1,t);playSeg(2,t+2.0);playSeg(3,t+3.9);showToast('▶ Воспроизведение всей спектрограммы (6 сек)')};
    if($('stopAudio'))$('stopAudio').onclick=()=>{stopAllAudio();showToast('⏹ Звук остановлен')};
  }
  if($('runGenBtn'))$('runGenBtn').onclick=async()=>{
    const targetNum=s.num,targetIsSvgLab=Boolean(s.isSvgEffectsLab),targetIsSvgLayers=Boolean(s.isSvgLayers),targetApiTask=s.apiTask,targetIsUpscale=Boolean(s.isUpscale),targetUpSize=UPSCALE_SIZE;
    const out=targetIsSvgLab?$('svgLabHost'):$('liveOut'),st=$('liveStatus'),pr=targetIsUpscale?'':($('runPrompt')?$('runPrompt').value.trim():'');
    const vidUrl=(s.hasVideoUrl&&$('videoUrlIn'))?$('videoUrlIn').value.trim():'';
    if(GEN_PENDING[targetNum]){showToast('Генерация в этом разделе уже идёт в фоне');return}
    if(!LIVE_MODE||!canLive()){
      if(targetIsSvgLab){showToast('Для генерации нового SVG подключи Vertex AI или API-ключ!');return}
      out.innerHTML=`<div style="padding:28px 12px;text-align:center;font-weight:800;color:var(--accent)">Демо-генерация Nano Banana 3...</div>`;
      st.textContent='Симуляция рендера в Демо-режиме...';
      setTimeout(()=>{
        if(s.isTextMode){
          TEXT_MODE=(TEXT_MODE+1)%3;
          renderSlide();showToast(`Переключён режим response_modalities (${TEXT_MODE+1}/3)`);return;
        }
        if(s.isQueue){
          Q_JOBS.forEach(j=>{j.pct=j.pct>=100?20:Math.min(100,j.pct+35);j.st=j.pct>=100?'Готово':'В работе...'});
          renderSlide();showToast('Очередь фоновых задач обновлена!');return;
        }
        if(targetIsSvgLayers){
          const presets=[
            {v:{bg:true,int:true,cat:true,woman:true,car:true},msg:'Все 5 слоёв SVG вместе'},
            {v:{bg:true,int:false,cat:false,woman:false,car:false},msg:'Только дорисованная пустая улица за машиной!'},
            {v:{bg:false,int:false,cat:true,woman:true,car:false},msg:'Только персонажи (Кот + Девушка) без фона и машины'}
          ];
          SVG_PRESET=(SVG_PRESET+1)%presets.length;
          SVG_VIS={...presets[SVG_PRESET].v};
          renderSlide();
          showToast(presets[SVG_PRESET].msg);
          return;
        }
        if(s.demoVariants&&s.demoVariants.length>1){
          DEMO_VAR[targetNum]=((DEMO_VAR[targetNum]||0)+1)%s.demoVariants.length;
          renderSlide();
          showToast(`Демо-пример ${DEMO_VAR[targetNum]+1} из ${s.demoVariants.length}`);
        }else{
          renderSlide();
          showToast('В Демо-режиме показан готовый пример (подключи API для живого запуска)');
        }
      },420);
      return;
    }
    if(s.isMaskPaint&&!MASK_STROKES[targetNum]){
      showToast('Сначала закрась кистью область маски поверх картинки слева!');
      return;
    }
    try{
      const imgsPayload=[];
      if(s.isMaskPaint&&$('maskCanvas')&&$('maskBaseImg')){
        const baseImg=$('maskBaseImg'),mc=$('maskCanvas');
        const w=baseImg.naturalWidth||mc.width,h=baseImg.naturalHeight||mc.height;
        const bc=document.createElement('canvas');bc.width=w;bc.height=h;
        const bg=bc.getContext('2d');bg.fillStyle='#FFFFFF';bg.fillRect(0,0,w,h);bg.drawImage(baseImg,0,0,w,h);
        const baseB64=bc.toDataURL('image/jpeg',0.92).split(',')[1];
        const maskB64=buildMaskPngDataUrl(mc,w,h).split(',')[1];
        imgsPayload.push({data:baseB64,mime_type:'image/jpeg',reference_type:'base_image'});
        imgsPayload.push({data:maskB64,mime_type:'image/png',reference_type:'mask'});
      }else if(targetIsSvgLayers&&SVG16_MODES[SVG16_MODE]&&!SVG16_MODES[SVG16_MODE].useImage){
        // Mode 1: Text -> SVG from scratch (no source image sent!)
      }else if(s.isMultiRef&&(MULTI_REFS[targetNum]||[]).length>0){
        MULTI_REFS[targetNum].forEach(it=>imgsPayload.push({data:it.b64,mime_type:it.mime}));
      }else if(UPLOADED_IMG[targetNum]&&UPLOADED_IMG[targetNum].b64){
        imgsPayload.push({data:UPLOADED_IMG[targetNum].b64,mime_type:UPLOADED_IMG[targetNum].mime});
      }else if(s.sendDefaultImg&&activeImgA){
        const enc=await imgSrcToB64(activeImgA);
        if(enc)imgsPayload.push({data:enc.b64,mime_type:enc.mime});
      }

      GEN_PENDING[targetNum]=true;
      delete GEN_RESULT[targetNum];
      renderSlide();

      const wantAr=SLIDE_AR[targetNum]||s.defaultAspect||(targetApiTask==='svg_layering'?'4:3':((s.allowUpload||s.isMultiRef)?'auto':'3:2'));
      let resolvedAr=wantAr;
      if(wantAr==='auto'){
        const mArr=MULTI_REFS[targetNum]||[];
        const refSrc=(UPLOADED_IMG[targetNum]&&UPLOADED_IMG[targetNum].dataUrl)||(mArr.length?mArr[mArr.length-1].dataUrl:'')||activeImgA||'';
        resolvedAr=refSrc?(await detectBestAspectRatio(refSrc)):'3:2';
      }
      const targetSz=targetIsUpscale?targetUpSize:(SLIDE_SIZE[targetNum]||s.defaultSize||'1K');

      if(LOCAL_VERTEX&&!USER_KEY){
        const body={
          prompt:pr,
          aspect_ratio:resolvedAr,
          image_size:targetSz,
          thinking_level:'high'
        };
        if(targetApiTask)body.task=targetApiTask;
        if(vidUrl)body.video_url=vidUrl;
        if(imgsPayload.length)body.images=imgsPayload;
        const r=await fetch(PROXY_BASE+'/api/generate',{
          method:'POST',headers:{'Content-Type':'application/json'},
          body:JSON.stringify(body)
        });
        const j=await r.json();
        delete GEN_PENDING[targetNum];
        if(j.ok&&j.svg_text){
          LIVE_SVG_XML[targetNum]=sanitizeSvgXml(j.svg_text);
          GEN_RESULT[targetNum]={thoughts:j.thoughts||[],status:`Новый живой SVG (task="svg_layering" · ${resolvedAr} · ${targetSz}) готов!`};
          if(SLIDES[CUR].num===targetNum)renderSlide(); else renderIndex();
          showToast(`Готово! Живой SVG сохранён в Разделе ${targetNum}`);
          return;
        }
        if(j.ok&&j.image_b64){
          if(!targetIsSvgLab)delete LIVE_SVG_XML[targetNum];
          GEN_RESULT[targetNum]={
            mime:j.mime||'image/png',
            image_b64:j.image_b64,
            thoughts:j.thoughts||[],
            status:`Готово! Vertex AI (gemini-nano-banana-3 · ${resolvedAr} · ${targetSz})`
          };
          if(SLIDES[CUR].num===targetNum)renderSlide(); else renderIndex();
          showToast(`Готово! Результат сохранён в Разделе ${targetNum}`);
        }else{
          const errTxt=j.error||'нет изображения в ответе';
          GEN_RESULT[targetNum]={error:'Ошибка Vertex AI: '+errTxt,status:'Ошибка Vertex AI: '+errTxt};
          if(SLIDES[CUR].num===targetNum)renderSlide(); else renderIndex();
          showToast(`Ошибка в Разделе ${targetNum}`);
        }
        return;
      }
      const reqParts=[];
      imgsPayload.forEach(it=>reqParts.push({inlineData:{mimeType:it.mime_type,data:it.data}}));
      if(pr)reqParts.push({text:pr});
      const r=await fetch('https://generativelanguage.googleapis.com/v1beta/models/gemini-nano-banana-3:generateContent',{
        method:'POST',headers:{'Content-Type':'application/json','x-goog-api-key':USER_KEY},
        body:JSON.stringify({contents:[{parts:reqParts}],generationConfig:{responseModalities:['IMAGE','TEXT'],imageConfig:{aspectRatio:resolvedAr,imageSize:targetSz}}})
      });
      const j=await r.json();
      delete GEN_PENDING[targetNum];
      const parts=(j.candidates&&j.candidates[0]&&j.candidates[0].content&&j.candidates[0].content.parts)||[];
      const imgP=parts.find(p=>p.inlineData&&p.inlineData.data);
      if(imgP){
        GEN_RESULT[targetNum]={
          mime:imgP.inlineData.mimeType||'image/png',
          image_b64:imgP.inlineData.data,
          status:`Готово! Google AI Studio API (${resolvedAr} · ${targetSz})`
        };
        if(SLIDES[CUR].num===targetNum)renderSlide(); else renderIndex();
        showToast(`Готово! Результат сохранён в Разделе ${targetNum}`);
      }else{
        const errTxt=j.error?j.error.message:'нет изображения в ответе';
        GEN_RESULT[targetNum]={error:'Ответ API: '+errTxt,status:'Ответ API: '+errTxt};
        if(SLIDES[CUR].num===targetNum)renderSlide(); else renderIndex();
        showToast(`Ошибка в Разделе ${targetNum}`);
      }
    }catch(err){
      delete GEN_PENDING[targetNum];
      GEN_RESULT[targetNum]={error:'Ошибка запроса: '+err.message,status:'Ошибка запроса: '+err.message};
      if(SLIDES[CUR].num===targetNum)renderSlide(); else renderIndex();
      showToast(`Ошибка запроса в Разделе ${targetNum}`);
    }
  };
  if(PAL.ink&&$('d3'))dots($('d3'),CUR+11);
}
function goSlide(i){stopAllAudio();CUR=(i+SLIDES.length)%SLIDES.length;if($('stageScroll'))$('stageScroll').scrollTop=0;renderSlide()}
$('prevBtn').onclick=()=>goSlide(CUR-1);
$('nextBtn').onclick=()=>goSlide(CUR+1);
$('go').onclick=()=>goSlide(CUR+1);
$('cpCode').onclick=()=>{copyText(SLIDES[CUR].code,TX[LG].copiedCode)};
$('cpAgent').onclick=()=>{
  const s=SLIDES[CUR];
  const txt=`UNSEEN BANANA (${s.num} — ${s.title[LG]}):\n${s.agent}\n\nAPI:\n${s.code}`;
  copyText(txt,TX[LG].copiedAgent);
};
$('saveKey').onclick=()=>{USER_KEY=$('apiKey').value.trim();FORCE_SHOW_KEY_BOX=false;LIVE_MODE=Boolean(USER_KEY||LOCAL_VERTEX);renderSlide();showToast(USER_KEY?TX[LG].keyLive:TX[LG].keyDemo)};
if($('sideToggleDemo'))$('sideToggleDemo').onclick=()=>{FORCE_SHOW_KEY_BOX=false;LIVE_MODE=false;renderSlide();showToast(TX[LG].keyDemo)};
if($('sideChangeKey'))$('sideChangeKey').onclick=()=>{FORCE_SHOW_KEY_BOX=true;syncKeyPanel();if($('apiKey'))$('apiKey').focus()};
$('modeBtn').onclick=()=>{
  if(!LIVE_MODE){
    if(!canLive()){goSlide(2);showToast(TX[LG].needKey);return}
    LIVE_MODE=true;
  }else{
    LIVE_MODE=false;
  }
  renderSlide();showToast(LIVE_MODE?(LOCAL_VERTEX&&!USER_KEY?'Живой Vertex AI включён':TX[LG].keyLive):TX[LG].keyDemo);
};

function tr(){
  document.querySelectorAll('[data-i]').forEach(e=>e.textContent=TX[LG][e.dataset.i]);
  $('lg').textContent={en:'EN',ru:'RU',uk:'UA'}[LG];
  document.documentElement.lang=LG;
  renderSlide();resize();drawAll();
}
$('lg').onclick=()=>{LG={en:'ru',ru:'uk',uk:'en'}[LG];tr()};
function drawAll(){if(!PAL.ink)return;if(!hid('pS'))dots($('d1'),3);if(!hid('pM'))dots($('d2'),8);if($('d3'))dots($('d3'),CUR+11)}
function resize(){document.documentElement.style.setProperty('--hh',$('hd').offsetHeight+'px')}
addEventListener('keydown',e=>{
  if(/^(INPUT|SELECT|TEXTAREA|BUTTON|A)$/.test(e.target.tagName||''))return;
  if(e.key==='ArrowRight'){e.preventDefault();goSlide(CUR+1)}
  else if(e.key==='ArrowLeft'){e.preventDefault();goSlide(CUR-1)}
  else if(e.key==='Escape'){$('hl').classList.add('h');$('bH').classList.remove('on')}
});
addEventListener('resize',()=>{sync();resize();drawAll()});
const calm=matchMedia('(prefers-reduced-motion: reduce)').matches;
if(!wide()){$('pS').classList.add('h');$('pM').classList.add('h')}
readPal();resize();tr();sync();probeLocalVertex();
</script>
</body>
</html>
'''.replace("__LOGO_B64__", logo_b64)

HTML_WEB = HTML
HTML_STANDALONE = HTML
for k, fname in ASSET_FILES.items():
    HTML_WEB = HTML_WEB.replace(f"__{k.upper()}__", f"assets_demo/{fname}")
    HTML_STANDALONE = HTML_STANDALONE.replace(f"__{k.upper()}__", b64_asset(fname))

open(OUT_WEB, "w", encoding="utf-8").write(HTML_WEB)
open(OUT_STANDALONE, "w", encoding="utf-8").write(HTML_STANDALONE)
print("BUILT UNSEEN BANANA v1.13 (WEB):", OUT_WEB, f"({len(HTML_WEB)//1024} KB)")
print("BUILT UNSEEN BANANA v1.13 (PREVIEW):", OUT_STANDALONE, f"({len(HTML_STANDALONE)//1024} KB)")
