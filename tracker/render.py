"""Builds the standings page as one self-contained HTML file (data embedded)."""
import html
import json

from . import config as C

TEMPLATE = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>SHU College Hoops Pool</title>
<meta name="description" content="__OG_DESC__">
<meta property="og:type" content="website">
<meta property="og:site_name" content="SHU College Hoops Pool">
<meta property="og:title" content="SHU College Hoops Pool">
<meta property="og:description" content="__OG_DESC__">
<meta property="og:url" content="https://kbaquero.github.io/SHU-college-hoops/">
<meta property="og:image" content="https://kbaquero.github.io/SHU-college-hoops/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Basketball icon with the title SHU College Hoops Pool">
<meta name="twitter:card" content="summary_large_image">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" type="image/svg+xml" href="icons/icon.svg">
<link rel="apple-touch-icon" href="icons/icon-180.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="SHU Hoops">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="theme-color" content="#f6f5f1" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#121316" media="(prefers-color-scheme: dark)">
<style>
:root{--bg:#f6f5f1;--card:#fff;--head:#f4f2ec;--head2:#e7e4dc;--ink:#1b1d21;--mute:#6a6f78;--line:#e3e1da;--accent:#c2410c;--good:#15803d;--bad:#b91c1c;--chip:#f0eee8;--me:#2563eb;--metint:#e8effd;--live:#dc2626;--gold:#d48806;--g1b:#e6f4ea;--g1t:#1e7a3e;--g2b:#c3e8cf;--g2t:#14632f;--g3b:#9ddcb0;--g3t:#0f4a22;--g4b:#5cc27f;--g4t:#062a12;--g5b:#1f9d4f;--g5t:#fff}
@media (prefers-color-scheme:dark){:root{--bg:#121316;--card:#1b1d22;--head:#23262c;--head2:#30333b;--ink:#ecebe7;--mute:#9a9fa8;--line:#2c2f36;--accent:#fb923c;--good:#4ade80;--bad:#f87171;--chip:#252830;--me:#60a5fa;--metint:#1c2a45;--live:#e5484d;--gold:#f5b83d;--g1b:#17291e;--g1t:#7ad99a;--g2b:#1d4a2c;--g2t:#a7f0bf;--g3b:#22603a;--g3t:#dcfce7;--g4b:#2e8a4f;--g4t:#f0fdf4;--g5b:#3cc06b;--g5t:#06170c}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.45 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif}
main{max-width:720px;margin:0 auto;padding:calc(24px + env(safe-area-inset-top)) max(16px,env(safe-area-inset-right)) calc(64px + env(safe-area-inset-bottom)) max(16px,env(safe-area-inset-left))}
h1{font-size:26px;margin:0 0 2px;letter-spacing:-.01em;display:flex;align-items:center;gap:10px}
h1 img{width:34px;height:34px;border-radius:8px}
h2{font-size:15px;text-transform:uppercase;letter-spacing:.06em;color:var(--mute);margin:32px 0 10px}
.sub{color:var(--mute);font-size:13px}
.card{background:var(--card);border:1px solid var(--line);border-radius:10px;overflow:hidden}
table{width:100%;border-collapse:collapse}
th,td{padding:9px 12px;text-align:left;border-bottom:1px solid var(--line);white-space:nowrap}
th{font-size:12px;color:var(--mute);font-weight:600;text-transform:uppercase;letter-spacing:.04em}
/* header rows get a light tint so they read apart from data rows; nested tables sit on a tinted row, so a step deeper */
thead th{background:var(--head)}
.detail thead th{background:var(--head2)}
tr:last-child td{border-bottom:0}
td.n,th.n{text-align:right;font-variant-numeric:tabular-nums}
#teams th button{all:unset;cursor:pointer;white-space:nowrap}
#teams th button:hover,#teams th[aria-sort=ascending] button,#teams th[aria-sort=descending] button{color:var(--ink)}
#teams th button:focus-visible{outline:2px solid var(--accent);outline-offset:2px;border-radius:3px}
.arr{font-size:10px}
/* tabs: bottom bar on phones, sticky segmented bar on wide screens */
#tabs{position:fixed;left:0;right:0;bottom:0;z-index:20;display:grid;grid-template-columns:repeat(4,1fr);gap:2px;padding:6px 8px calc(4px + env(safe-area-inset-bottom));
  background:color-mix(in srgb,var(--card) 90%,transparent);-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px);border-top:1px solid var(--line)}
#tabs button{all:unset;flex:1;display:flex;flex-direction:column;align-items:center;gap:4px;padding:8px 0 6px;font-size:11px;font-weight:600;
  color:var(--mute);cursor:pointer;border-radius:10px;-webkit-tap-highlight-color:transparent}
#tabs svg{width:23px;height:23px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
#tabs button[aria-selected=true]{color:var(--accent)}
/* league name under the buttons: lifts them clear of the iPhone home-indicator swipe zone */
.tabfoot{grid-column:1/-1;text-align:center;font-size:10.5px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:var(--mute);opacity:.7;padding:6px 0 2px;pointer-events:none;user-select:none;-webkit-user-select:none}
#tabs button:focus-visible{outline:2px solid var(--accent);outline-offset:-2px}
main{padding-bottom:calc(118px + env(safe-area-inset-bottom))}
.panel>h2:first-child,.panel>#mycard+h2,.panel>#mycard[hidden]+h2{margin-top:22px}
@media (min-width:760px){
  .tabfoot{display:none}
  #tabs{position:sticky;top:0;bottom:auto;margin:18px 0 0;padding:4px;border:1px solid var(--line);border-radius:12px;background:color-mix(in srgb,var(--card) 92%,transparent)}
  #tabs button{flex-direction:row;justify-content:center;gap:8px;font-size:14px;padding:9px 0}
  #tabs svg{width:18px;height:18px}
  #tabs button[aria-selected=true]{background:var(--chip);color:var(--ink)}
  main{padding-bottom:64px}
}
/* summary card for the picked entry */
.mycard{margin:18px 0 4px;background:var(--card);border:1px solid var(--line);border-radius:12px;overflow:hidden;box-shadow:inset 4px 0 0 var(--me)}
.mc-empty{display:block;padding:14px 16px 14px 18px;border:1.5px dashed var(--line);box-shadow:none;background:transparent;cursor:pointer;-webkit-tap-highlight-color:transparent}
.mc-empty span{display:block}.mc-e1{font-weight:700;font-size:16px}.mc-e2{font-size:13px;color:var(--mute);margin-top:3px;line-height:1.4}
.gotd{margin:14px 0 4px;background:var(--card);border:1px solid var(--line);border-radius:12px;overflow:hidden}
.gd-top{display:flex;justify-content:space-between;align-items:center;gap:10px;padding:8px 14px;background:var(--head);font-size:11px;font-weight:650;text-transform:uppercase;letter-spacing:.06em;color:var(--mute)}
.gd-top b{color:var(--ink);font-weight:750;white-space:nowrap}.gd-top b em{font-style:normal;color:var(--gold);margin-right:5px}
.gd-top .st{text-transform:none;letter-spacing:0;font-weight:500;font-size:12px;text-align:right;display:flex;align-items:center;gap:6px;justify-content:flex-end;flex-wrap:wrap}
.gd-top .st .livepill{margin:0}.gd-part{display:inline-flex;gap:6px;white-space:nowrap}
.gd-m{display:grid;grid-template-columns:max-content minmax(0,1fr) auto;gap:6px 12px;padding:10px 14px 11px;align-items:baseline}
.gd-t{font-size:15px;font-weight:700;white-space:nowrap}.gd-t i{font-style:normal;font-weight:400;font-size:12px;color:var(--mute);margin-left:5px}
.gd-t.lose{color:var(--mute);font-weight:600}
.gd-own{font-size:13px;line-height:1.35;color:var(--accent);font-weight:500;align-self:baseline}   /* long owner lists wrap to more lines, never cut off */.gd-own .sep{color:var(--mute)}
.gd-sc{font-size:15px;font-weight:700;font-variant-numeric:tabular-nums;text-align:right}.gd-sc.lose{color:var(--mute);font-weight:600}.gd-m.fin{grid-template-columns:max-content minmax(0,1fr) auto auto}.gd-pt{justify-self:stretch;text-align:center;margin-left:-4px}
@media (max-width:380px){.gd-m{grid-template-columns:minmax(0,1fr) auto;grid-auto-flow:row dense;gap:2px 10px}.gd-m.fin{grid-template-columns:minmax(0,1fr) auto auto}.gd-own{grid-column:1/-1;margin-bottom:6px}}   /* small phones: owners drop under the team, score stays beside it */
.mc-top{display:flex;align-items:baseline;justify-content:space-between;gap:10px;padding:12px 14px 11px 14px;margin-left:4px;background:var(--head)}  /* tinted like table headers; the 4px margin keeps the blue edge visible */
.mc-name{font-weight:700;color:var(--ink);font-size:17px}
.mc-rank{font-size:15px;font-weight:700;white-space:nowrap}.mc-rank .mv{margin-left:4px}
.mc-stats{display:flex;gap:16px;padding:0 14px 12px 18px;font-size:13px;color:var(--mute)}
.mc-stats b{color:var(--ink);font-size:15px;font-variant-numeric:tabular-nums;margin-right:3px}
.mc-sec{border-top:1px solid var(--line);padding:10px 14px 10px 18px}
.mc-g .t.wide{grid-column:2/5}.mc-g .t.wide i{display:inline!important;margin-left:4px!important}
.mc-y{display:flex;justify-content:space-between;align-items:center;font-size:11px;font-weight:650;text-transform:uppercase;letter-spacing:.06em;color:var(--mute)}
.mc-y .ysum.none{color:var(--mute);font-weight:400}
.mc-y .ysum{display:flex;align-items:center;gap:8px;font-size:14px;font-weight:600;text-transform:none;letter-spacing:0;color:var(--ink);font-variant-numeric:tabular-nums}
.mc-g.both .t i{margin:0 4px}
.mc-none{font-size:14px;color:var(--mute)}
.mc-h{display:flex;justify-content:space-between;font-size:11px;font-weight:650;text-transform:uppercase;letter-spacing:.06em;color:var(--mute);margin-bottom:6px}
.mc-h span:last-child{text-transform:none;letter-spacing:0;font-weight:400}
.mc-h .mc-asof{text-transform:none;letter-spacing:0;font-weight:400}.mc-h .ysum{display:flex;align-items:center;gap:8px;font-size:14px;font-weight:600;color:var(--ink);font-variant-numeric:tabular-nums}
.ysum .rec{font-weight:750}.mc-h:has(.ysum){align-items:center}
.mc-g{position:relative;display:grid;grid-template-columns:2.1em minmax(0,1fr) 5.2em 2.3em 4.6em;gap:8px;align-items:baseline;font-size:14px;padding:3px 0}
.mc-g .t{font-weight:600;white-space:nowrap;display:flex;align-items:baseline;min-width:0}
.mc-g .t .tn{font-weight:600;flex:none}.mc-g.both .t .tn.o{flex:0 1 auto;overflow:hidden;text-overflow:ellipsis}
.mc-g .t i{flex:0 1 auto;min-width:0;overflow:hidden;text-overflow:ellipsis}
/* games worth more than a non-conference game say so; the opponent's name gives way first */
.mc-g .gkc{justify-self:center;align-self:center}
.mc-g .gk,.gotd .gk{flex:none;font-size:9.5px;font-weight:700;letter-spacing:.05em;text-transform:uppercase;padding:2px 5px;border-radius:4px;color:var(--tagc);background:color-mix(in srgb,var(--tagc) 15%,transparent);white-space:nowrap}
.mc-g .t i{font-style:normal;font-weight:400;color:var(--mute);font-size:12px;margin-left:4px}
.mc-g .s{font-variant-numeric:tabular-nums;text-align:right;white-space:nowrap}.mc-g .t[data-full]{cursor:pointer}
.mtip{position:absolute;left:2.6em;top:calc(100% - 2px);z-index:3;max-width:calc(100% - 2.6em);background:var(--card);border:1px solid var(--line);border-radius:8px;box-shadow:0 2px 10px rgba(0,0,0,.18);padding:5px 9px;font-size:13px;font-weight:600;white-space:normal}
.mc-g .s{font-weight:400}.mc-g .s b{font-weight:650}.mc-g .s.trail{color:var(--mute)}
.mc-g .ptsb{justify-self:center;min-width:0}
.mc-g .st{font-size:12px;color:var(--mute);text-align:right;white-space:nowrap;justify-self:end;width:max-content}   /* a long live clock grows leftward, so every status ends on the same right edge */.mc-g .st.live{color:var(--ink);font-weight:600}.mc-g .st.live::before{content:"";display:inline-block;width:6px;height:6px;border-radius:50%;background:var(--live);margin-right:5px;vertical-align:1px;animation:livepulse 1.6s ease-in-out infinite}
@media (max-width:360px){.mc-g{grid-template-columns:2.1em minmax(0,1fr) 5.6em 2.2em 4.2em;gap:6px;font-size:13px}
  .mc-g .t{white-space:normal;flex-wrap:wrap}.mc-g .t i{flex:1 0 100%;order:2;margin-left:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.mc-g .t.wide i{margin-left:0!important}}

.viewas{display:flex;align-items:center;gap:8px;margin-top:10px;font-size:13px;color:var(--mute)}
.viewas select{font:inherit;font-size:14px;color:var(--ink);background:var(--card);border:1px solid var(--line);border-radius:8px;padding:5px 28px 5px 10px;
  appearance:none;-webkit-appearance:none;background-image:linear-gradient(45deg,transparent 50%,var(--mute) 50%),linear-gradient(135deg,var(--mute) 50%,transparent 50%);
  background-position:calc(100% - 15px) 52%,calc(100% - 10px) 52%;background-size:5px 5px;background-repeat:no-repeat;max-width:62vw}
.has-me .viewas select{border-color:var(--me);color:var(--me);font-weight:600}
#standings tr.entry-row.me>td{background:var(--metint)}
#standings tr.entry-row.me>td:first-child{box-shadow:inset 3px 0 0 var(--me)}
#standings tr.entry-row.me b{color:var(--me)}
.game.mine{--ow:2px;--oc:color-mix(in srgb,var(--me) 55%,transparent);box-shadow:inset var(--ow) 0 0 var(--oc),inset calc(-1*var(--ow)) 0 0 var(--oc)}
.game.mine.myfirst{box-shadow:inset var(--ow) 0 0 var(--oc),inset calc(-1*var(--ow)) 0 0 var(--oc),inset 0 var(--ow) 0 var(--oc)}
.game.mine.mylast{box-shadow:inset var(--ow) 0 0 var(--oc),inset calc(-1*var(--ow)) 0 0 var(--oc),inset 0 calc(-1*var(--ow)) 0 var(--oc)}
.game.mine.myfirst.mylast{box-shadow:inset 0 0 0 var(--ow) var(--oc)}
.card>.game.mine.myfirst:first-child{border-top-left-radius:10px;border-top-right-radius:10px}
.card>.game.mine.mylast:last-child{border-bottom-left-radius:10px;border-bottom-right-radius:10px}
.o.me{color:var(--me);background:var(--metint);border-radius:4px;padding:0 4px;margin:0 -1px;font-weight:650}
#teams tr.entry-row.mine>td{background:var(--metint)}
#teams tr.entry-row.mine>td:first-child{box-shadow:inset 3px 0 0 var(--me)}
h2.withnote{margin-bottom:2px}
.tnote{margin:8px 2px 0}
.h2note{font-size:13px;color:var(--mute);margin:0 0 10px}
#standings .detail th:not(:first-child),#standings .detail td:not(:first-child){text-align:center}
@media (max-width:350px){#standings>tbody>tr.entry-row>td{font-size:13px}#standings .tot{font-size:14px}#standings .mvc{width:2.1em;padding-left:4px}}
.notes{font-size:13px;color:var(--mute);margin-top:10px;line-height:1.5}
.notes p{margin:0 0 8px}
.notes .nh{margin:12px 0 4px;font-size:11px;font-weight:650;text-transform:uppercase;letter-spacing:.06em;color:var(--mute)}
.notes dl{display:grid;grid-template-columns:max-content 1fr;gap:3px 12px;margin:0 0 4px}
.notes dt{font-weight:600;color:var(--ink);font-variant-numeric:tabular-nums}
.notes dd{margin:0}
.notes .src{margin-top:12px}
#ptr{position:fixed;left:0;right:0;top:0;z-index:10;display:flex;justify-content:center;align-items:center;height:48px;padding-top:env(safe-area-inset-top);transform:translateY(-100%);opacity:0;pointer-events:none}
#ptr .pill{display:flex;align-items:center;gap:8px;background:var(--card);border:1px solid var(--line);border-radius:999px;padding:7px 14px;font-size:13px;font-weight:500;color:var(--ink);box-shadow:0 4px 14px rgba(0,0,0,.12)}
#ptr-icon{display:inline-block;transition:transform .15s}
#ptr.ready #ptr-icon{transform:rotate(180deg)}
#ptr.busy #ptr-icon{animation:spin .8s linear infinite}
@keyframes spin{to{transform:rotate(360deg)}}
#standings>thead th:nth-child(n+3),#standings>tbody>tr.entry-row>td:nth-child(n+3){text-align:center}
.mv{font-size:11px;font-weight:600;font-variant-numeric:tabular-nums;vertical-align:1px}
.rk{display:inline-block;width:24px;text-align:center}
.mvc{display:inline-block;width:2.2em;padding-left:5px;white-space:nowrap}
.h2sub{text-transform:none;letter-spacing:0;font-weight:400;margin-left:6px}
.game{display:grid;grid-template-columns:84px 1fr;gap:4px 12px;padding:10px 14px;border-bottom:1px solid var(--line);align-items:start}
/* Game of the Day, marked where it sits: a gold ring drawn just inside the row (so it nests inside the blue "your games" outline) */
.game.is-gotd{position:relative}
.game.is-gotd::after{content:"";position:absolute;inset:4px;border:2px solid var(--gold);border-radius:9px;pointer-events:none}
.tag.gotd-tag{color:var(--gold);background:color-mix(in srgb,var(--gold) 14%,transparent)}
.gtype{display:flex;flex-wrap:wrap;gap:6px}
.game:last-child{border-bottom:0}
.narrow .game{grid-template-columns:3.2em 1fr}
.narrow.ot .game{grid-template-columns:4.6em 1fr}
.gtime{font-variant-numeric:tabular-nums;font-weight:600;padding-top:1px;white-space:nowrap}
.gsite,.gevent{font-size:11px;color:var(--mute);line-height:1.3;margin-top:4px;overflow-wrap:break-word;hyphens:auto}
.gevent{color:var(--ink);font-weight:500}
.gsite+.gevent{margin-top:1px}
.gline{font-size:12px;font-weight:600;font-variant-numeric:tabular-nums;margin-top:6px}
.gtv{color:var(--mute);font-size:12px;margin-top:2px}
.gline,.gtv{overflow-wrap:anywhere}
.gtype{margin:7px 0 0 24px;line-height:1}
.lvclock{display:block;color:var(--ink);font-size:13px;font-weight:600;white-space:normal}
/* live = sports-app convention: red LIVE pill with a pulsing dot; the accent color stays for selection and taps */
.livedot{display:inline-block;width:6px;height:6px;border-radius:50%;background:var(--live);margin-right:5px;vertical-align:2px;animation:livepulse 1.6s ease-in-out infinite}
.livepill{display:inline-flex;align-items:center;gap:4px;font-size:10px;font-weight:750;letter-spacing:.07em;line-height:1;color:#fff;background:var(--live);padding:3px 6px 3px 5px;border-radius:4px;margin-bottom:4px}
.livepill::before{content:"";width:5px;height:5px;border-radius:50%;background:#fff;animation:livepulse 1.6s ease-in-out infinite}
@keyframes livepulse{50%{opacity:.3}}
@media (prefers-reduced-motion:reduce){.livedot,.livepill::before,.mc-g .st.live::before{animation:none}}
.sc.lv{color:var(--mute)}
.sc.lv.lead{color:var(--ink);font-weight:600}
.tag{display:inline-block;font-size:10px;font-weight:650;text-transform:uppercase;letter-spacing:.06em;padding:4px 7px;border-radius:4px;
  color:var(--tagc,var(--mute));background:color-mix(in srgb,var(--tagc,var(--mute)) 13%,transparent)}
.k-nonconf{--tagc:var(--mute)}
.k-conf{--tagc:#2563eb}
.k-conf_tourney{--tagc:#7c3aed}
.seed.ap{min-width:1.6em;margin-right:3px}
/* every game reserves the rank slot beside at/vs, so names line up down the whole list */
.gtype{margin-left:38px!important}.game{column-gap:6px}
.side .at{display:flex;justify-content:space-between;gap:3px}.side .apn{margin-left:auto;font-size:11px;font-weight:650;color:var(--mute);font-variant-numeric:tabular-nums}   /* the same width on both lines, so the two names line up */
.seed{display:inline-block;min-width:1.5em;margin-right:4px;font-size:11px;font-weight:650;color:var(--mute);font-variant-numeric:tabular-nums}
.k-ncaa{--tagc:#a16207}
.k-other_post{--tagc:var(--mute)}
@media (prefers-color-scheme:dark){.k-conf{--tagc:#60a5fa}.k-conf_tourney{--tagc:#a78bfa}.k-ncaa{--tagc:#facc15}}
.game>div{min-width:0}
.trec{font-size:11px;font-weight:400;color:var(--mute);margin-left:5px;font-variant-numeric:tabular-nums;white-space:nowrap}
.side{display:grid;grid-template-columns:32px minmax(0,1fr);column-gap:6px;align-items:baseline}
.side.fin{grid-template-columns:32px minmax(0,1fr) auto 2.3em}
.side+.side{margin-top:4px}
.side .own{grid-column:2 / -1;margin-top:1px}
.side .sc{text-align:right;min-width:1.8em}
.side .ptsb{justify-self:center}
.game.pp2 .side.fin{grid-template-columns:32px minmax(0,1fr) auto 4.6em}.side .pp{justify-self:center;display:flex;gap:3px}
.side .nm{font-weight:400;color:var(--mute)}
.side.pool .nm{font-weight:650;color:var(--ink)}
.own{font-size:12px;color:var(--accent);font-weight:500}
.own .sep{color:var(--mute);font-weight:400}
.at{font-size:12px;color:var(--mute);margin-right:2px}
.empty{padding:12px 14px;color:var(--mute)}
.pickedby{padding:8px 12px 4px;font-size:12px;color:var(--mute);white-space:normal}
#teams .detail .pickedby,#teams .detail .scroll{position:sticky;left:0;max-width:min(926px,calc(100vw - 34px - env(safe-area-inset-left) - env(safe-area-inset-right)))}.pickedby .own{font-size:13px}
.sc{font-variant-numeric:tabular-nums;color:var(--mute);min-width:1.6em}
.sc.win{color:var(--ink);font-weight:700}
.side.lost .nm{opacity:.75}
.ptsb{font-size:12px;font-weight:600;padding:0 6px;border-radius:4px;background:var(--chip);color:var(--mute);font-variant-numeric:tabular-nums}
.ptsb.pos{color:var(--good)}
/* points earned: one green, deeper for bigger hauls (+1 through +5 and up) */
.ptsb.g1{background:var(--g1b);color:var(--g1t)}.ptsb.g2{background:var(--g2b);color:var(--g2t)}
.ptsb.g3{background:var(--g3b);color:var(--g3t)}.ptsb.g4{background:var(--g4b);color:var(--g4t)}.ptsb.g5{background:var(--g5b);color:var(--g5t)}
td .ptsb{font-size:14px;padding:1px 7px}
.gtime.dim{color:var(--mute);font-weight:400}
.sm{display:none}.xs{display:none}
@media (max-width:360px){.xw{display:none}.xs{display:inline}#standings>thead th:nth-child(3),#standings>thead th:nth-child(5){width:auto}}
@media (max-width:520px){.lg{display:none}.sm{display:inline}#standings th,#standings>thead th,#standings>tbody>tr.entry-row>td{padding:9px 6px}#standings>thead th:first-child,#standings>tbody>tr.entry-row>td:first-child{padding-left:10px}#standings .rank{width:auto;padding-right:0!important;white-space:nowrap}#standings>tbody>tr.entry-row>td:nth-child(2),#standings>thead th:nth-child(2){padding-left:6px;padding-right:2px}#standings>thead th:nth-child(3){width:48px}#standings>thead th:nth-child(4){width:44px}#standings td .ptsb{font-size:13px;padding:1px 5px}#standings>thead th:nth-child(5){width:50px}#standings>tbody>tr.entry-row>td:nth-child(2){white-space:normal}.game{grid-template-columns:5.6em 1fr}}
/* phones: short headers and tight number columns, so the entry column gets the room and most names fit on one line */
@media (max-width:520px){.xw{display:none}.xs{display:inline}
#standings .rank,#standings>thead th:nth-child(n+3){width:1%!important;white-space:nowrap}
#standings>thead th{letter-spacing:.04em}
#standings>tbody>tr.entry-row>td:nth-child(n+3){padding-left:4px;padding-right:4px}
#standings .mvc{width:auto}#standings .mvc:empty::before{content:'▲1';visibility:hidden}}   /* the rank column always keeps room for a one-digit arrow */
.rank{width:44px;color:var(--mute);font-variant-numeric:tabular-nums}
.tot{font-weight:700;font-size:16px}
.up{color:var(--good)}.down{color:var(--bad)}
.entry-row{cursor:pointer}
.entry-row:hover td{background:var(--chip)}
.entry-row.open>td{background:var(--chip)}
.detail tr.rollup .gp{font-weight:500;color:var(--mute);white-space:nowrap}
.detail tr.rollup td{background:var(--head2);border-top:1px solid var(--line);border-bottom:0;font-weight:650;color:var(--ink)}  /* same tint as the header above: bookends the team list */
/* expand hint: a small muted chevron riding after the entry name; turns down when the row is open */
.chev{display:inline-block;width:9px;height:9px;margin-left:6px;vertical-align:1px;color:var(--mute);opacity:.7;transition:transform .15s}
.chev svg{display:block;width:100%;height:100%;fill:none;stroke:currentColor;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round}
.nw{white-space:nowrap}
.entry-row.open .chev{transform:rotate(90deg);opacity:1}
@media (prefers-reduced-motion:reduce){.chev{transition:none}}
.detail td{background:var(--chip);padding:0}
#standings .detail .scroll{max-width:min(686px,calc(100vw - 34px - env(safe-area-inset-left) - env(safe-area-inset-right)))}
.detail table th,.detail table td{padding:6px 12px;font-size:13px}
.scroll{overflow-x:auto}
.chip{display:inline-block;background:var(--chip);border-radius:4px;padding:0 6px;font-size:12px;color:var(--mute)}
.warn{background:color-mix(in srgb,var(--accent) 10%,var(--card));border:1px solid color-mix(in srgb,var(--accent) 35%,var(--line));border-radius:10px;padding:10px 14px;font-size:13px;margin-top:16px}
.warn ul{margin:4px 0 0;padding-left:18px}
.detail .games td{font-size:12px;padding:4px 12px}
.detail .games th{font-size:10px;padding:6px 12px 3px}
@media (max-width:520px){.detail .games th,.detail .games td{padding-left:5px;padding-right:5px}.detail .games th:first-child,.detail .games td:first-child{padding-left:12px}.detail .games th:last-child,.detail .games td:last-child{padding-right:12px}.detail .games td:nth-child(2){white-space:normal;min-width:6em}}
svg text{fill:var(--mute);font-size:11px}
#chart{padding-top:4px}
#chart svg{display:block}
#chart,#behind{position:relative}
#chart svg,#behind svg{touch-action:pan-y;cursor:crosshair}   /* slide sideways to scrub; vertical swipes still scroll */
.ctip{position:absolute;top:6px;pointer-events:none;background:var(--card);border:1px solid var(--line);border-radius:8px;box-shadow:0 2px 8px rgba(0,0,0,.12);padding:5px 8px;font-size:12px;line-height:1.35;white-space:nowrap;z-index:2}
.ctip .d{color:var(--mute);font-size:11px;font-weight:600}
.ctip i{display:inline-block;width:8px;height:8px;border-radius:50%;margin-right:5px;vertical-align:0}
.ctip b{font-variant-numeric:tabular-nums}
#value svg{display:block;touch-action:manipulation}
#value text{font-size:11px;fill:var(--mute)}
#value text.vq{font-size:10.5px;font-weight:650;letter-spacing:.06em;text-transform:uppercase;opacity:.75}
#value text.vlab{font-size:12px;font-weight:650;fill:var(--me);paint-order:stroke;stroke:var(--card);stroke-width:3px;stroke-linejoin:round}
.vkey{display:flex;flex-wrap:wrap;gap:4px 14px;font-size:12px;color:var(--mute);padding:0 12px 4px}
.vkey i{display:inline-block;width:9px;height:9px;border-radius:50%;margin-right:5px;vertical-align:-1px}
.vkey i.dash{width:16px;height:0;border-radius:0;border-top:2px dashed var(--mute);vertical-align:3px}
.vinfo .vgrid{display:grid;grid-template-columns:1fr 1fr;gap:6px 12px}
.vinfo .vgrid>div{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.vinfo .vq2{display:block;font-size:10.5px;font-weight:650;letter-spacing:.06em;text-transform:uppercase;color:var(--mute)}
.vinfo .none{color:var(--mute)}
.vinfo .vby{margin-top:3px}
.vinfo .vtap{color:var(--mute);font-size:12px;margin-top:8px}
.hh-pick{display:flex;align-items:center;gap:8px;padding:12px 12px 4px;font-size:13px;color:var(--mute)}
.hh-pick select{font:inherit;font-size:14px;font-weight:600;color:var(--ink);background:var(--card);border:1px solid var(--line);border-radius:8px;padding:4px 8px;min-width:0;flex:1}
.hh-pick select#hh-a{color:var(--me);border-color:var(--me)}
#hh-chart{position:relative}#hh-chart svg{display:block;font-size:11px;fill:var(--mute)}
#hh-chart .ctip{position:absolute;top:6px;pointer-events:none}
#hh-info{border-top:1px solid var(--line);padding:10px 12px 12px;font-size:13px}
.hh-cols{display:grid;grid-template-columns:1fr 1fr;gap:4px 18px}
.hh-cols h4{margin:0 0 2px;font-size:12px;text-transform:uppercase;letter-spacing:.05em;color:var(--mute);display:flex;justify-content:space-between}
.hh-cols h4.a{color:var(--me)}
.hh-row{display:flex;justify-content:space-between;gap:6px;white-space:nowrap}.hh-row span:first-child{overflow:hidden;text-overflow:ellipsis}
.hh-row b{font-variant-numeric:tabular-nums}.hh-row.sh{color:var(--accent)}
.hh-sub{color:var(--mute);margin-top:8px}.hh-sub b{color:var(--ink)}
.vinfo{border-top:1px solid var(--line);padding:9px 12px 11px;font-size:13px;color:var(--mute);min-height:20px}
.vinfo b{color:var(--ink)}

.h2row{display:flex;align-items:center;justify-content:space-between;gap:10px;margin:22px 0 10px}.h2row h2{margin:0}.h2row-note{margin-top:32px;margin-bottom:2px}.h2row-hh{margin-top:32px}
.rng{display:inline-flex;flex-shrink:0;white-space:nowrap;background:var(--card);border:1px solid var(--line);border-radius:8px;padding:2px;font-size:12px}
.rng button{all:unset;cursor:pointer;padding:4px 10px;border-radius:6px;color:var(--mute);font-weight:600}
.rng button.on{background:var(--line);color:var(--ink)}
.legend{display:flex;flex-wrap:wrap;gap:4px 6px;font-size:12px;padding:2px 10px 12px}
.legend button{all:unset;cursor:pointer;color:var(--ink);padding:3px 7px;border-radius:5px;border:1px solid transparent;white-space:nowrap}
.legend button:hover{background:var(--chip)}
.legend button:focus-visible{outline:2px solid var(--accent)}
.legend button.on{border-color:var(--line);background:var(--chip);font-weight:600}
.legend button.off{color:var(--mute);opacity:.6}
.legend button.clear{color:var(--accent);font-weight:600}
.legend i{display:inline-block;width:12px;height:3px;border-radius:2px;margin-right:6px;vertical-align:middle}
/* desktop: the 11-column Teams table spills past the 720px column, up to 960px */
[data-panel=teams] .card.scroll{margin-inline:calc(50% - min(480px,50vw - 16px))}
</style>
</head>
<body>
<div id="ptr" aria-hidden="true"><div class="pill"><span id="ptr-icon">↓</span><span id="ptr-text">Pull to refresh</span></div></div>
<main>
<h1><img src="icons/icon-180.png" alt="">SHU College Hoops Pool</h1>
<div class="sub" id="updated"></div>
<div class="viewas"><label for="me">Viewing as</label><select id="me"><option value="">Pick your entry…</option></select></div>
<div id="warnings"></div>

<nav id="tabs" aria-label="Sections" role="tablist"><button type="button" data-tab="standings" role="tab"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 20V10M12 20V4M18 20v-7" /></svg><span>Standings</span></button><button type="button" data-tab="games" role="tab"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17M12 3.5v17M6.3 5.8c2.6 3.2 2.6 9.2 0 12.4M17.7 5.8c-2.6 3.2-2.6 9.2 0 12.4"/></svg><span>Games</span></button><button type="button" data-tab="teams" role="tab"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8.5 3H6c0 3.2-.8 5.2-2 6.3V21h16V9.3c-1.2-1.1-2-3.1-2-6.3h-2.5c0 2-1.6 3.6-3.5 3.6S8.5 5 8.5 3z"/></svg><span>Teams</span></button><button type="button" data-tab="trends" role="tab"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 17l5-6 4 3 7-8"/><path d="M15 6h5v5"/></svg><span>Trends</span></button><div class="tabfoot" aria-hidden="true">SHU College Hoops Pool · 2026–27</div></nav>

<section class="panel" data-panel="standings">
<div id="mycard" hidden></div>
<div id="gotd" hidden></div>
<h2>Standings <span class="h2sub" id="standings-when"></span></h2>
<div class="card scroll"><table id="standings"><thead><tr>
<th class="rank"><span class="rk">#</span></th><th>Entry</th><th class="n"><span class="xw">Points</span><span class="xs">Pts</span></th><th class="n" id="daycol">Today</th><th class="n" id="lastcol">Back</th>
</tr></thead><tbody></tbody></table></div>
<p class="sub tnote" id="standings-label"></p>

</section>

<section class="panel" data-panel="games">
<h2><span id="today-h">Today</span> <span class="h2sub" id="today-label"></span></h2>
<div class="card" id="today"></div>
<p class="sub">Scores refresh every 10 minutes while games are live, and finals count toward the standings right away. Times are in your time zone. Spreads are the last pregame line from ESPN and are missing for games without one.</p>

<h2><span id="yesterday-h">Yesterday</span> <span class="h2sub" id="yesterday-label"></span></h2>
<div class="card" id="yesterday"></div>
<p class="sub">Final scores with the pool points each picked team earned.</p>

</section>

<section class="panel" data-panel="teams">
<h2>Teams</h2>
<div class="card scroll"><table id="teams"><thead><tr>
</tr></thead><tbody></tbody></table></div>
<div class="notes">
  <p>Tap a column header to sort, and tap it again to reverse. Tap a team to see its game log.</p>
  <p class="nh">Points</p>
  <dl>
    <dt>Reg</dt><dd>Non-conference wins ×1, conference wins ×2</dd>
    <dt>Conf T</dt><dd>Conference tournament wins ×2, +5 for the title</dd>
    <dt>NCAA</dt><dd>Seed points + tournament wins:<br>
      Seed: 1 → 8 · 2–4 → 6 · 5–8 → 4 · 9–16 → 2<br>
      Wins: Play-in or R64 → 2 · R32 → 4 · S16 → 6 · E8 → 8 · F4 → 10 · Title → 12</dd>
  </dl>
  <p class="nh">Game types in the log</p>
  <dl>
    <dt>vs / at / N</dt><dd>Home / away / neutral site (opponent column)</dd>
    <dt>NC</dt><dd>Non-conference</dd>
    <dt>C</dt><dd>Conference</dd>
    <dt>CT</dt><dd>Conference tournament</dd>
    <dt>R64…</dt><dd>NCAA tournament, shown by round: Play-in, R64, R32, S16, E8, F4, Title</dd>
    <dt>PS</dt><dd>Other postseason (NIT and similar), no points</dd>
  </dl>
  <p class="src">Results from ESPN. Disputes go by ncaa.com.</p>
</div>
</section>

<section class="panel" data-panel="trends">
<div class="h2row"><h2>Points over time</h2><div class="rng" role="group" aria-label="Date range" hidden><button type="button" data-r="season">Season</button><button type="button" data-r="14">2 wks</button></div></div>
<div class="card"><div id="chart"></div></div>
<p class="sub">Tap names to highlight their lines, and tap again to clear.</p>
<div class="h2row h2row-note"><h2 class="withnote"><span class="xw">Points behind</span><span class="xs">Behind</span> the leader</h2><div class="rng" role="group" aria-label="Date range" hidden><button type="button" data-r="season">Season</button><button type="button" data-r="14">2 wks</button></div></div>
<div class="h2note">The leader sits on the top line at 0</div>
<div class="card"><div id="behind"></div></div>
<div class="h2row h2row-hh"><h2>Head to head</h2><div class="rng" role="group" aria-label="Date range" hidden><button type="button" data-r="season">Season</button><button type="button" data-r="14">2 wks</button></div></div>
<div class="card h2h"><div class="hh-pick"><select id="hh-a" aria-label="First entry"></select><span>vs</span><select id="hh-b" aria-label="Second entry"></select></div><div id="hh-chart"></div><div id="hh-info"></div></div>
<h2>Value</h2>
<div class="card"><div id="value"></div><div id="value-info" class="vinfo">Tap a dot to see the team.</div></div>
<p class="sub">Every picked team: salary vs. points so far, split at the $10 average pick and the average picked team's points. Early in the season most teams sit on top of each other, and they spread out as games pile up.</p>

</section>
</main>
<script id="data" type="application/json">__DATA__</script>
<script>
if ('serviceWorker' in navigator) navigator.serviceWorker.register('sw.js').catch(() => {});

// Fresh standings without force-closing the app:
// 1) whenever the app comes back on screen, check for a newer update and reload if there is one
// 2) pull down from the top of the page to reload on demand
(function freshness() {
  let lastCheck = Date.now();
  async function checkForUpdate() {
    try {
      const r = await fetch('data.json?t=' + Date.now(), {cache: 'no-store'});
      if (!r.ok) return;
      const fresh = await r.json();
      if (fresh.updated !== D.updated || fresh.scores_updated !== D.scores_updated) location.reload();
    } catch (e) { /* offline: keep showing what we have */ }
  }
  document.addEventListener('visibilitychange', () => {
    if (document.visibilityState === 'visible' && Date.now() - lastCheck > 30000) { lastCheck = Date.now(); checkForUpdate(); }
  });
  window.addEventListener('pageshow', e => { if (e.persisted) checkForUpdate(); });

  const ptr = document.getElementById('ptr'), txt = document.getElementById('ptr-text');
  const TRIGGER = 70;
  let startY = null, dist = 0, busy = false;
  const show = d => {
    const p = Math.min(d, 110);
    ptr.style.transform = `translateY(${p - 48}px)`;
    ptr.style.opacity = Math.min(1, p / TRIGGER);
    ptr.classList.toggle('ready', d >= TRIGGER);
    txt.textContent = d >= TRIGGER ? 'Release to refresh' : 'Pull to refresh';
  };
  const reset = () => { ptr.style.transition = 'transform .2s, opacity .2s'; ptr.style.transform = ''; ptr.style.opacity = ''; ptr.classList.remove('ready');
                        setTimeout(() => ptr.style.transition = '', 220); };
  window.addEventListener('touchstart', e => {
    if (busy || window.scrollY > 0 || e.touches.length !== 1) { startY = null; return; }
    startY = e.touches[0].clientY; dist = 0;
  }, {passive: true});
  window.addEventListener('touchmove', e => {
    if (startY == null) return;
    const dy = e.touches[0].clientY - startY;
    if (dy <= 0 || window.scrollY > 0) { dist = 0; show(0); return; }
    dist = dy * 0.5;   // resistance, like native pull-to-refresh
    show(dist);
  }, {passive: true});
  window.addEventListener('touchend', () => {
    if (startY == null) return;
    startY = null;
    if (dist >= TRIGGER) {
      busy = true; ptr.classList.remove('ready'); ptr.classList.add('busy'); txt.textContent = 'Refreshing…'; show(TRIGGER);
      ptr.classList.remove('ready');
      setTimeout(() => location.reload(), 250);
    } else reset();
    dist = 0;
  });
})();
const D = JSON.parse(document.getElementById('data').textContent);
const $ = s => document.querySelector(s);
const esc = s => String(s).replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));

// Times show in the viewer's own time zone; the zone is named once per place (header, section labels), not per game.
// The pool's day itself (5 AM rollover, Today/Yesterday) stays on Eastern.
// AP Top 25 rank: from the game itself when ESPN sends it, else the team's latest poll spot
const apRank = sd => sd.rank || D.team_info?.[sd.team]?.ap || null;
const ETZ = 'America/New_York';
// tap a matchup in the Daily Summary to see both teams in full; tap anywhere else to close
document.addEventListener('click', e => {
  const t = e.target.closest('#mycard .mc-g .t[data-full]'), open = document.querySelector('.mtip');
  const same = open && t && open.parentNode === t.parentNode;
  open?.remove();
  if (!t || same) return;
  const tip = document.createElement('div'); tip.className = 'mtip'; tip.textContent = t.dataset.full;
  t.parentNode.appendChild(tip);
});
const hm = (d, tz) => new Intl.DateTimeFormat('en-US', {timeZone: tz, hour: 'numeric', minute: '2-digit'}).format(d);
const zoneAbbr = d => {
  const n = new Intl.DateTimeFormat('en-US', {timeZoneName: 'short'}).formatToParts(d).find(p => p.type === 'timeZoneName')?.value || '';
  return {EST:'ET', EDT:'ET', CST:'CT', CDT:'CT', MST:'MT', MDT:'MT', PST:'PT', PDT:'PT', AKST:'AKT', AKDT:'AKT', HST:'HT'}[n] || n;
};
const clock = d => hm(d, undefined);
const ZONE = zoneAbbr(new Date());   // 'ET', 'MT'...
// an Eastern wall-clock time (date + hour:minute) as an instant
const etInstant = (ymd, h, mi) => {
  for (const off of ['-05:00', '-04:00']) {
    const d = new Date(`${ymd}T${String(h).padStart(2, '0')}:${String(mi).padStart(2, '0')}:00${off}`);
    if (hm(d, ETZ) === `${h % 12 || 12}:${String(mi).padStart(2, '0')} ${h < 12 ? 'AM' : 'PM'}`) return d;
  }
  return new Date(`${ymd}T${String(h).padStart(2, '0')}:${String(mi).padStart(2, '0')}:00-05:00`);
};
const tipTime = g => g.start && !g.tbd ? clock(new Date(g.start)) : (g.time || '');
// scores_updated is an Eastern '11:00 PM' on the pool day (after midnight belongs to the night before)
const asOf = () => {
  const m = /^(\d+):(\d\d) (AM|PM)$/.exec(D.scores_updated || ''); if (!m || !D.today?.date) return D.scores_updated;
  let h = +m[1] % 12 + (m[3] === 'PM' ? 12 : 0), ymd = D.today.date;
  if (h < 5) ymd = new Date(Date.parse(ymd + 'T12:00:00Z') + 864e5).toISOString().slice(0, 10);
  return clock(etInstant(ymd, h, +m[2]));
};
// "Updated 10:34 PM" today, "Updated yesterday, 5:52 AM", otherwise "Updated Nov 3, 5:52 AM" (the viewer's time zone)
$('#updated').textContent = 'Updated ' + (() => {
  const m = /^(\d{4})-(\d\d)-(\d\d) (\d\d):(\d\d)/.exec(D.updated || ''); if (!m) return D.updated;
  const at = etInstant(`${m[1]}-${m[2]}-${m[3]}`, +m[4], +m[5]), time = clock(at);
  const loc = d => new Intl.DateTimeFormat('en-CA').format(d), now = new Date();
  if (loc(at) === loc(now)) return `${time} ${ZONE}`;
  if (loc(at) === loc(new Date(now - 864e5))) return `yesterday, ${time} ${ZONE}`;
  return at.toLocaleDateString('en-US', {month: 'short', day: 'numeric'}) + `, ${time} ${ZONE}`;
})();

if (D.warnings.length) $('#warnings').innerHTML = '<div class="warn"><b>Needs attention</b><ul>' + D.warnings.map(w => '<li>' + esc(w) + '</li>').join('') + '</ul></div>';

const T = D.teams, I = D.team_info;
// fold today's finals into each team's numbers so every table and chart is live (finals only).
// The morning run re-scores from scratch, so this never double counts: standings only cover games before today.
(D.today?.games || []).filter(g => g.completed).forEach(g => [[g.away, g.home], [g.home, g.away]].forEach(([sd, o]) => {
  if (!sd.pool || !I[sd.team]) return;
  const b = T[sd.team] ||= {nonconf_w:0, nonconf_l:0, conf_w:0, conf_l:0, ct_w:0, ct_l:0, ct_champ:false, ncaa_w:[], w:0, l:0, pts_reg:0, pts_ct:0, pts_ncaa:0, total:0, games:[]};
  if (b.games.some(x => x.id === g.id)) return;
  const k = g.kind, won = !!sd.won, pts = sd.pts || 0;
  if (b.w != null) won ? b.w++ : b.l++;
  if (k === 'conf') won ? b.conf_w++ : b.conf_l++;
  else if (k === 'conf_tourney') won ? b.ct_w++ : b.ct_l++;
  else if (k === 'nonconf') won ? b.nonconf_w++ : b.nonconf_l++;
  if (k === 'ncaa' && won && g.round) b.ncaa_w.push(g.round);
  b[k === 'ncaa' ? 'pts_ncaa' : k === 'conf_tourney' ? 'pts_ct' : 'pts_reg'] += pts;
  b.total += pts;
  b.games.push({id: g.id, date: D.today.date, completed: true, won, home: g.neutral ? null : sd === g.home, neutral: g.neutral,
    opp_name: o.team, score: `${sd.final}-${o.final}`, status_detail: g.final_label || 'Final', kind: k, round: g.round, pts});
}));
const ownList = a => a.map(n => `<span class="o" data-o="${esc(n)}">${esc(n)}</span>`).join('<span class="sep">, </span>');   // names in accent, commas muted
const wl = b => b ? [b.w ?? (b.nonconf_w + b.conf_w + b.ct_w), b.l ?? (b.nonconf_l + b.conf_l + b.ct_l)] : [0, 0];
const rec = b => b ? wl(b).join('-') : '–';
const roundName = {playin:'Play-in', r64:'R64', r32:'R32', s16:'S16', e8:'E8', f4:'F4', final:'Title'};
const glvl = n => Math.min(n, 5);
const pb = n => `<span class="ptsb${n > 0 ? ' pos g' + glvl(n) : ''}">${n > 0 ? '+' + n : 0}</span>`;
const mv = m => !m ? '' : m > 0 ? `<span class="mv up" title="Up ${m} since this morning">▲${m}</span>` : `<span class="mv down" title="Down ${-m} since this morning">▼${-m}</span>`;
const chg = c => c == null ? '<span class="sub">–</span>' : c > 0 ? `<span class="up">+${c}</span>` : c < 0 ? `<span class="down">${c}</span>` : '<span class="sub">0</span>';

// live standings: this morning's official totals plus tonight's finals (in-progress games don't count).
// The morning run stays the source of truth and re-scores everything the next day.
const ST = D.standings.map(s => {
  let today = null, w = 0, l = 0;
  (D.today?.games || []).filter(g => g.completed).forEach(g => [g.away, g.home].forEach(sd => {
    if (sd.pool && (sd.owners || []).includes(s.entry)) { today = (today || 0) + (sd.pts || 0); sd.won ? w++ : l++; }
  }));
  const W = s.teams.reduce((a, t) => a + wl(T[t])[0], 0), L = s.teams.reduce((a, t) => a + wl(T[t])[1], 0);
  return {...s, morningRank: s.rank, today, live: s.total + (today || 0), W, L};
}).sort((a, b) => b.live - a.live || (a.full || a.entry).localeCompare(b.full || b.entry));
// 5 AM-noon ET the column looks back ("Yesterday", with yesterday's gains and rank moves). It turns into "Today" at noon,
// or earlier the moment one of today's games goes final, so new points always sit next to the column that explains them.
const finalsToday = (D.today?.games || []).some(g => g.completed);
// STALE: the pool's day (rolls over at 5 AM ET) has moved past the data's "today", i.e. the morning update is running late.
// Then "today's" games are really yesterday's, so every label shifts back a day until the update lands.
const poolDay = new Intl.DateTimeFormat('en-CA', {timeZone: 'America/New_York'}).format(new Date(Date.now() - 5 * 36e5));
const STALE = !!D.today?.date && D.today.date < poolDay;
const etHour = () => +new Intl.DateTimeFormat('en-US', {timeZone: 'America/New_York', hour: 'numeric', hourCycle: 'h23'}).format(new Date());
const isMorning = () => (h => h >= 5 && h < 12)(etHour()) && !finalsToday && !STALE;
const MORNING = isMorning();
ST.forEach((s, i) => { s.rank = i && s.live === ST[i - 1].live ? ST[i - 1].rank : i + 1; s.move = MORNING ? s.move : s.morningRank - s.rank; });
$('#daycol').innerHTML = MORNING || STALE ? '<span title="Points gained yesterday"><span class="lg">Yesterday</span><span class="sm">Yest.</span></span>' : '<span title="Points from games that have gone final today">Today</span>';
setInterval(() => { if (isMorning() !== MORNING) location.reload(); }, 60000);   // flip at noon without a manual refresh
// when the numbers are from goes in the header (like Today's games); what the arrows/column mean goes underneath
$('#standings-when').textContent = STALE ? `· Through ${D.today.label}` : !MORNING && finalsToday ? `· Live${D.scores_updated ? ' as of ' + asOf() + ' ' + ZONE : ''}` : D.through ? `· Through ${D.through}` : '';
$('#standings-label').textContent = STALE ? 'Morning update on its way · ▲▼ vs. the day before' : MORNING ? '▲▼ vs. the day before'
  : finalsToday ? 'Finals only · ▲▼ since this morning' : 'Today fills in as games go final';
const CHEV = '<span class="chev" aria-hidden="true"><svg viewBox="0 0 10 10"><path d="M3.5 1.5L7 5l-3.5 3.5"/></svg></span>';
const nameWithChev = n => { const i = n.lastIndexOf(' '); return esc(n.slice(0, i + 1)) + `<span class="nw">${esc(n.slice(i + 1))}${CHEV}</span>`; };
// last column: points behind the leader all season; once the NCAA field is set (seeds in), teams still alive in it
const ALIVE = Object.values(T).some(b => b && b.seed != null);
// "Playing": how many of the entry's teams still have a game today (not final yet); a red dot if one is live right now
ST.forEach(s => {
  s.alive = s.teams.filter(t => T[t]?.seed != null && !T[t].ncaa_out).length;
  s.left = 0; s.liveNow = false;
  if (!STALE) (D.today?.games || []).filter(g => !g.completed).forEach(g => [g.away, g.home].forEach(sd => {
    if (sd.pool && (sd.owners || []).includes(s.entry)) { s.left++; if (g.live) s.liveNow = true; }
  }));
});
const playCell = s => s.left ? `${s.liveNow ? '<i class="livedot" title="A game is live"></i>' : ''}${s.left}` : '<span class="sub">–</span>';
// before the switch (paired with "Yest.") it previews today; after it (paired with "Today") it's who's still playing
$('#lastcol').innerHTML = ALIVE ? '<span title="Teams still in the NCAA tournament">Alive</span>'
  : MORNING ? '<span title="Teams with a game today">Today</span>'
  : '<span title="Teams with a game still to finish today"><span class="xw">Playing</span><span class="xs">Play</span></span>';
const todayCell = s => MORNING ? (s.change == null ? '<span class="sub">–</span>' : pb(s.change)) : pb(s.today || 0);

const z = b => b || {nonconf_w:0, nonconf_l:0, conf_w:0, conf_l:0, ct_w:0, ct_l:0, pts_reg:0, pts_ct:0, pts_ncaa:0, total:0, ncaa_w:[], games:[]};
const teamNow = t => { const b = z(T[t]), [w, l] = wl(T[t]);
  return {rec: `${w}-${l}`, conf: `${b.conf_w}-${b.conf_l}`, reg: b.pts_reg, ct: b.pts_ct, ncaa: b.pts_ncaa, total: b.total}; };

// totals row under each entry's teams: overall record, conference record and points by type
const rollup = s => {
  const n = s.teams.map(teamNow), sum = k => n.reduce((a, x) => a + x[k], 0);
  const wlSum = k => n.reduce((a, x) => { const [w, l] = x[k].split('-').map(Number); return [a[0] + w, a[1] + l]; }, [0, 0]).join('-');
  const gp = n.reduce((a, x) => a + x.rec.split('-').reduce((p, q) => p + +q, 0), 0);
  return `<tfoot><tr class="rollup"><td>Total <span class="gp">(${gp} games)</span></td><td class="n">${s.teams.reduce((a, t) => a + I[t].salary, 0)}</td><td class="n">${wlSum('rec')}</td><td class="n">${wlSum('conf')}</td><td class="n">${sum('reg')}</td><td class="n">${sum('ct')}</td><td class="n">${sum('ncaa')}</td><td class="n"><b>${sum('total')}</b></td></tr></tfoot>`;
};

// standings
const sb = $('#standings tbody');
ST.forEach(s => {
  const W = s.W, L = s.L;
  const last = ALIVE ? `<span title="Teams still in the NCAA tournament">${s.alive}</span>` : playCell(s);
  const tr = document.createElement('tr'); tr.className = 'entry-row'; tr.dataset.entry = s.entry;
  tr.innerHTML = `<td class="rank"><span class="rk">${s.rank}</span><span class="mvc">${mv(s.move)}</span></td><td><b>${nameWithChev(s.full || s.entry)}</b></td><td class="n tot">${s.live}</td><td class="n">${todayCell(s)}</td><td class="n">${last}</td>`;
  const dr = document.createElement('tr'); dr.className = 'detail'; dr.hidden = true;
  dr.innerHTML = `<td colspan="5"><div class="scroll"><table><thead><tr><th>Team</th><th class="n">$</th><th class="n">Record</th><th class="n">Conf</th><th class="n">Reg</th><th class="n">Conf T</th><th class="n">NCAA</th><th class="n">Total</th></tr></thead><tbody>` +
    s.teams.map(t => { const n = teamNow(t); return `<tr><td>${esc(t)} <span class="chip">${I[t].conf}</span></td><td class="n">${I[t].salary}</td><td class="n">${n.rec}</td><td class="n">${n.conf}</td><td class="n">${n.reg}</td><td class="n">${n.ct}</td><td class="n">${n.ncaa}</td><td class="n"><b>${n.total}</b></td></tr>`; }).join('') +
    `</tbody>${rollup(s)}</table></div></td>`;
  tr.onclick = () => { dr.hidden = !dr.hidden; tr.classList.toggle('open'); };
  sb.append(tr, dr);
});

// game lists (today = upcoming from this morning, yesterday = finals)
const roundLong = {playin:'First Four', r64:'Round of 64', r32:'Round of 32', s16:'Sweet 16', e8:'Elite Eight', f4:'Final Four', final:'National Championship'};
// the Daily Summary's tag for a game worth more than a non-conference one
const roundShort = {playin:'F4', r64:'R64', r32:'R32', s16:'S16', e8:'E8', f4:'FF', final:'Title'};
const gkc = g => `<span class="gkc">${gk(g)}</span>`;   // the tag's own column at the far left, empty for non-conference games
const gk = g => {
  const ct = g.kind === 'conf_tourney' && ctInfo(g);
  const txt = g.kind === 'conf' ? 'C' : ct ? 'CT' : g.kind === 'ncaa' ? (roundShort[g.round] || 'NCAA') : g.kind === 'nonconf' ? 'NC' : '';
  return txt ? `<span class="gk k-${g.kind}">${txt}</span>` : '';
};
const kindName = {nonconf:'Non-conference', conf:'Conference', conf_tourney:'Conference tournament', ncaa:'NCAA tournament', other_post:'Postseason'};
const phase = g => g.completed ? 2 : g.live ? 0 : 1;
// conference tournaments: 'Big East Tournament · Semifinal' -> tag 'Big East Tournament', 'Semifinal' under the time;
// the title game is tagged 'Big East Final', and its winner's pills split into the win (+2) and the title (+5)
const CT_FINAL = /(?<!semi-?|quarter-?)final\b|championship/i;
const ctInfo = g => {
  const [head, ...rest] = (g.event || '').split(' · '), title = CT_FINAL.test(g.event || '');
  const conf = head.replace(/\s*tournament$/i, '');
  return {title, tag: !head ? 'Conference tournament' : title ? `${conf} Final` : head, under: title ? '' : rest.join(' · ')};
};   // stable sort keeps tip-time order within each group
function gameList(td, el, labelEl, emptyMsg, finals) {
  td = td || {games: []};
  labelEl.textContent = td.label ? '· ' + td.label : '';
  if (!td.games.length) { el.innerHTML = `<div class="empty">${emptyMsg}</div>`; return; }
  // finals-only lists stay narrow on days without event names; any named event widens the whole list
  el.classList.toggle('narrow', finals && !td.games.some(g => g.event));
  el.classList.toggle('ot', td.games.some(g => /OT/.test(g.final_label || '')));
  // one team: [at] name + record ........ score  pts   (entry names on the line below)
  const side = (s, prefix, g) => {
    // AP rank sits in the narrow column left of the name (beside "at"), so names line up with no gap under them
    const tseed = (g.kind === 'ncaa' || g.kind === 'conf_tourney') && s.seed;
    const rc = s.record ? `<span class="trec">${esc(s.record)}</span>` : '';
    // score + points cells only exist once a game is final, so upcoming games give names the full width
    const live = !g.completed && g.live;
    const other = s === g.away ? g.home : g.away;
    const sc = live ? `<span class="sc lv${s.live != null && other.live != null && s.live > other.live ? ' lead' : ''}">${s.live ?? ''}</span>`
             : !g.completed ? '' : s.final != null ? `<span class="sc${s.won ? ' win' : ''}">${s.final}</span>` : '<span class="sc"></span>';
    const champ = g.kind === 'conf_tourney' && s.won && s.pool && ctInfo(g).title;
    const pts = live ? '<span></span>' : !g.completed ? '' : champ ? `<span class="pp">${pb(PTS.ct)}${pb(PTS.ct_champ)}</span>` : s.pool ? pb(s.pts || 0) : '<span></span>';
    const own = s.pool && s.owners.length ? `<div class="own">${ownList(s.owners)}</div>` : '';
    return `<div class="side${s.pool ? ' pool' : ''}${g.completed && !s.won ? ' lost' : ''}${g.completed || live ? ' fin' : ''}">` +
      `<span class="at">${prefix}${!tseed && apRank(s) ? `<span class="apn">${apRank(s)}</span>` : ''}</span><span class="nm">${tseed ? `<span class="seed">${s.seed}</span>` : ''}${esc(s.team)}${rc}</span>${sc}${pts}${own}</div>`;
  };
  // today: live games first, then upcoming by tip, then finals (their points are already in the standings)
  const games = td === D.today && !STALE ? [...td.games].sort((a, b) => phase(a) - phase(b)) : td.games;
  el.innerHTML = games.map((g, idx) => {
    const when = g.completed ? esc(g.final_label || 'Final') : finals ? 'No result'
      : g.live ? `<span class="livepill">LIVE</span><span class="lvclock">${esc(g.live.detail)}</span>` : esc(tipTime(g));
    // a named event says enough on its own; "Neutral site" only labels unnamed neutral-site games
    const ct = g.kind === 'conf_tourney' ? ctInfo(g) : null, ev = ct ? ct.under : g.event;
    const where = ev ? `<div class="gevent">${esc(ev)}</div>` : g.neutral && !ct ? '<div class="gsite">Neutral site</div>' : '';
    const under = where + (g.line ? `<div class="gline">${esc(g.line)}</div>` : '') + (!finals && g.tv && !g.completed ? `<div class="gtv">${esc(g.tv)}</div>` : '');
    const label = g.kind === 'ncaa' && roundLong[g.round] ? roundLong[g.round] : ct ? ct.tag : kindName[g.kind];
    const two = ct && ct.title && g.completed && [g.away, g.home].some(x => x.won && x.pool);
    const gotd = td === D.today && window.GOTD && g.id === window.GOTD;
    const star = gotd ? '<span class="tag gotd-tag">★ Game of the Day</span>' : '';
    const type = label || star ? `<div class="gtype">${label ? `<span class="tag k-${g.kind}">${esc(label)}</span>` : ''}${star}</div>` : '';
    return `<div class="game${gotd ? ' is-gotd' : ''}${two ? ' pp2' : ''}${apRank(g.away) || apRank(g.home) ? ' ranked' : ''}" data-idx="${idx}"><div class="gleft"><div class="gtime${finals && !g.completed ? ' dim' : ''}">${when}</div>${under}</div><div class="sides">` +
      side(g.away, '', g) + side(g.home, g.neutral ? 'vs' : 'at', g) + type + `</div></div>`;
  }).join('');
}
if (STALE) { $('#today-h').textContent = 'Yesterday'; $('#yesterday-h').textContent = 'Earlier'; }
// Game of the Day: today's game with the most at stake for the pool.
// Stakes = (entries involved + 3 per head-to-head pair) x points the win is worth x closeness.
//   head-to-head pairs: the smaller side, after dropping anyone who owns both teams (they can't lose)
//   worth: non-conference 1, conference 2, conference tournament 2 (+5 in the final), NCAA by round (2 up to 12)
//   closeness: x1.5 at a pick'em sliding to x0.5 at a 20-point spread; no line: x1. The tracker picks and locks it at tip (gotd.py).
//   It multiplies, so a lopsided game can't win on head count alone, at any point in the season.
// Ties go to the closer spread, then the earlier tip.
const PTS = __PTS__;
(function gameOfTheDay() {
  const el = $('#gotd'), games = STALE ? [] : (D.today?.games || []);
  const own = sd => sd.pool ? (sd.owners || []) : [];
  const spread = g => { const m = /-(\d+(\.\d+)?)/.exec(g.line || ''); return m ? +m[1] : 99; };
  const close = sp => sp === 99 ? 1 : Math.max(0.5, 1.5 - sp / 20);   // same formula as tracker/gotd.py
  const scored = games.map(g => {
    const a = own(g.away), h = own(g.home), both = a.filter(e => h.includes(e));
    const n = new Set([...a, ...h]).size, h2h = Math.min(a.length - both.length, h.length - both.length);
    const worth = g.kind === 'conf' ? PTS.conf : g.kind === 'nonconf' ? PTS.nonconf
      : g.kind === 'conf_tourney' ? PTS.ct + (/(?<!semi|quarter|semi-|quarter-)final\b|championship/i.test(g.event || '') ? PTS.ct_champ : 0)
      : g.kind === 'ncaa' ? (PTS.ncaa[g.round] || 2) : 1;
    return {g, n, worth, sp: spread(g), stakes: (n + 3 * h2h) * worth * ([g.away, g.home].some(x => x.d1 === false) ? 0.5 : close(spread(g)))};
  }).filter(x => x.n >= 2)
    .sort((a, b) => b.stakes - a.stakes || a.sp - b.sp || (a.g.start || '').localeCompare(b.g.start || ''));
  // the stored pick wins (it's locked once it tips off); scoring here is only a fallback
  const stored = D.gotd && D.gotd.date === D.today?.date && scored.find(x => x.g.id === D.gotd.id);
  if (!scored.length) { el.hidden = true; return; }
  const {g, n} = stored || scored[0], live = !g.completed && g.live, fin = g.completed;
  window.GOTD = g.id;   // the Games tab marks this game in place
  const sc = sd => fin ? sd.final : live ? sd.live : null;
  const side = (sd, other) => {
    const v = sc(sd), lose = fin && !sd.won;
    // one line per team: name + record, its pool owners, score
    return `<span class="gd-t${lose ? ' lose' : ''}">${apRank(sd) ? `<span class="seed ap">${apRank(sd)}</span>` : apRank(other) ? '<span class="seed ap"></span>' : ''}${esc(sd.team)}${sd.record ? `<i>${esc(sd.record)}</i>` : ''}</span>` +
      `<span class="gd-own">${ownList(own(sd)) || '<span class="sep">–</span>'}</span><span class="gd-sc${lose ? ' lose' : ''}">${v ?? ''}</span>` +
      (fin ? `<span class="gd-pt">${sd.pool && own(sd).length ? pb(sd.pts || 0) : ''}</span>` : '');   // once final, what each owned side paid out
  };
  const status = fin ? esc(g.final_label || 'Final') : live ? `<span class="livepill">LIVE</span>${esc(g.live.detail)}` : esc(tipTime(g));
  const info = [status, !fin && !live && g.line && esc(g.line)].filter(Boolean)
    .map((x, i) => i ? `<span class="gd-part"><span class="sep">·</span>${x}</span>` : x).join('');   // the dot travels with its item when it wraps   // compact: status, plus the spread before tip
  el.innerHTML = `<div class="gotd"><div class="gd-top"><b><em>★</em>Game of the Day</b><span class="st">${gk(g)}${info}</span></div>` +
    `<div class="gd-m${fin ? ' fin' : ''}">${side(g.away, g.home)}${side(g.home, g.away)}</div></div>`;
  el.hidden = false;
})();
gameList(D.today, $('#today'), $('#today-label'), 'No picked teams play today.', false);
// one timestamp for the whole list, once any game has started
if (D.scores_updated && (D.today?.games || []).some(g => g.live || g.completed)) $('#today-label').textContent += ` · as of ${(asOf() + ' ' + ZONE).replace(/ /g, '\u00a0')}`;   // keep the time and zone together
else if ((D.today?.games || []).length) $('#today-label').textContent += ` · Times ${ZONE}`;
gameList(D.yesterday, $('#yesterday'), $('#yesterday-label'), 'No picked teams played yesterday.', true);

// teams: sortable table. Each column: label, sort value, cell html, numeric?, first-click direction
const recVal = (w, l) => w * 1000 - l;   // most wins first, fewer losses breaks ties
const COLS = [
  {label:'Team', num:false, dir:1, val:(t) => t.toLowerCase(),
   html:(t, b) => nameWithChev(t) + (b.ct_champ ? ' <span class="chip">Conf champ</span>' : '') + (b.ncaa_w.length ? ' <span class="chip">' + roundName[b.ncaa_w[b.ncaa_w.length - 1]] + '</span>' : '')},
  {label:'Conf', num:false, dir:1, val:(t, b, i) => i.conf, html:(t, b, i) => i.conf},
  {label:'AP', dir:1, val:(t, b, i) => i.ap || null, html:(t, b, i) => i.ap || '–'},
  {label:'$', dir:-1, val:(t, b, i) => i.salary, html:(t, b, i) => i.salary},
  {label:'Overall', dir:-1, val:(t, b) => recVal(...wl(b)), html:(t, b) => rec(b)},
  {label:'Conf', dir:-1, val:(t, b) => recVal(b.conf_w, b.conf_l), html:(t, b) => `${b.conf_w}-${b.conf_l}`},
  {label:'Conf T', dir:-1, val:(t, b) => recVal(b.ct_w, b.ct_l), html:(t, b) => `${b.ct_w}-${b.ct_l}`},
  {label:'Seed', dir:1, val:(t, b) => b.seed || null, html:(t, b) => b.seed || '–'},
  {label:'Reg pts', dir:-1, val:(t, b) => b.pts_reg, html:(t, b) => b.pts_reg},
  {label:'Conf T pts', dir:-1, val:(t, b) => b.pts_ct, html:(t, b) => b.pts_ct},
  {label:'NCAA pts', dir:-1, val:(t, b) => b.pts_ncaa, html:(t, b) => b.pts_ncaa},
  {label:'Total', dir:-1, val:(t, b) => b.total, html:(t, b) => `<b>${b.total}</b>`},
  {label:'Pts/$', dir:-1, val:(t, b, i) => b.total / i.salary, html:(t, b, i) => (b.total / i.salary).toFixed(1)},
  {label:'Picked', dir:-1, val:(t, b, i) => i.owners.length, html:(t, b, i) => `<span title="${esc(i.owners.join(', '))}">${i.owners.length}</span>`},
];
const kinds = {nonconf:'NC', conf:'C', conf_tourney:'CT', ncaa:'NCAA', other_post:'PS'};
const tb = $('#teams tbody'), headRow = $('#teams thead tr');
const rows = Object.keys(I).map(t => {
  const b = z(T[t]), i = I[t];
  const tr = document.createElement('tr'); tr.className = 'entry-row'; tr.dataset.owners = JSON.stringify(i.owners);
  tr.innerHTML = COLS.map(c => `<td${c.num === false ? '' : ' class="n"'}>${c.html(t, b, i)}</td>`).join('');
  const dr = document.createElement('tr'); dr.className = 'detail'; dr.hidden = true;
  const gs = b.games.filter(g => g.completed);
  dr.innerHTML = `<td colspan="${COLS.length}"><div class="pickedby">Picked by <span class="own">${i.owners.length ? ownList(i.owners) : '<span class="sep">nobody</span>'}</span></div><div class="scroll"><table class="games"><thead><tr><th>Date</th><th>Opponent</th><th>Result</th><th class="n">Pts</th><th>Type</th></tr></thead><tbody>` +
    (gs.length ? gs.slice().reverse().map(g => `<tr><td>${+g.date.slice(5, 7)}/${+g.date.slice(8, 10)}</td><td><span class="at"${g.neutral ? ' title="Neutral site"' : ''}>${g.neutral ? 'N' : g.home === false ? 'at' : 'vs'}</span> ${esc(g.opp_name)}</td><td>${g.won ? '<span class="up">W</span>' : '<span class="down">L</span>'} ${g.score}${/OT/i.test(g.status_detail || '') ? ` <span class="sub">${esc((g.status_detail.match(/\d*OT/i) || ['OT'])[0])}</span>` : ''}</td><td class="n">${g.pts ? '+' + g.pts : 0}</td><td>${g.kind === 'ncaa' && roundName[g.round] ? roundName[g.round] : kinds[g.kind]}</td></tr>`).join('') : '<tr><td colspan="5" style="white-space:normal">No completed games yet</td></tr>') +
    `</tbody></table></div></td>`;
  tr.onclick = () => { dr.hidden = !dr.hidden; tr.classList.toggle('open'); };
  return {t, b, i, tr, dr};
});
let sortCol = COLS.findIndex(c => c.label === 'Total'), sortDir = -1;
// the viewer's teams sit on top until they sort by a column themselves
let teamsMe = '', userSorted = false;
headRow.innerHTML = COLS.map((c, k) => `<th${c.num === false ? '' : ' class="n"'}><button type="button" data-k="${k}">${c.label}<span class="arr"></span></button></th>`).join('');
const pct = b => { const [w, l] = wl(b); return w + l ? w / (w + l) : -1; };   // hidden tiebreak: win %, then name
function sortTeams() {
  const c = COLS[sortCol], tot = COLS.find(x => x.label === 'Total');
  const mineFirst = (x, y) => userSorted || !teamsMe ? 0 : y.i.owners.includes(teamsMe) - x.i.owners.includes(teamsMe);
  rows.sort((x, y) => {
    const m = mineFirst(x, y); if (m) return m;
    const a = c.val(x.t, x.b, x.i), b = c.val(y.t, y.b, y.i);
    if ((a == null) !== (b == null)) return a == null ? 1 : -1;   // blanks (e.g. no seed yet) always last
    const d = a == null ? 0 : typeof a === 'string' ? a.localeCompare(b) : a - b;
    return d * sortDir || (tot.val(y.t, y.b, y.i) - tot.val(x.t, x.b, x.i)) || pct(y.b) - pct(x.b) || x.t.localeCompare(y.t);
  });
  rows.forEach(r => tb.append(r.tr, r.dr));   // moving nodes keeps any expanded rows open
  headRow.querySelectorAll('th').forEach((th, k) => {
    th.setAttribute('aria-sort', k === sortCol ? (sortDir === 1 ? 'ascending' : 'descending') : 'none');
    th.querySelector('.arr').textContent = k === sortCol ? (sortDir === 1 ? ' ▲' : ' ▼') : '';
  });
}
headRow.addEventListener('click', e => {
  const btn = e.target.closest('button'); if (!btn) return;
  const k = +btn.dataset.k;
  if (k === sortCol && userSorted) sortDir = -sortDir; else if (k !== sortCol) { sortCol = k; sortDir = COLS[k].dir; }
  userSorted = true;
  sortTeams();
});
sortTeams();
window.teamsFollowMe = m => { teamsMe = m || ''; sortTeams(); };

// chart: every entry over time. Tap names in the legend to highlight them.
// line charts over the daily history: one line per entry, alphabetical legend, tap names to highlight
function lineChart({el, series, value, invert, ylab, aria, empty, tipText}) {
  let H = series;
  if (H.length < 2) { el.innerHTML = `<p class="sub" style="padding:12px">${empty}</p>`; return {follow() {}, redraw() {}}; }
  // alphabetical, so the legend is easy to scan and each entry keeps the same color as the standings change
  const ents = D.standings.map(s => s.entry).sort((a, b) => a.localeCompare(b));
  const colors = ['#e8590c', '#1c7ed6', '#2f9e44', '#ae3ec9', '#f08c00', '#0c8599', '#e64980',
                  '#4263eb', '#66a80f', '#c92a2a', '#868e96', '#7950f2', '#a87b4f', '#15aabf'];
  const col = j => colors[j % colors.length];
  const sel = new Set();
  const fmt = d => new Date(d + 'T12:00:00').toLocaleDateString('en-US', {month: 'short', day: 'numeric'});
  let G = null;   // the last draw's geometry, for the hover/scrub readout
  function draw() {
    const W = Math.max(280, el.clientWidth), Ht = W < 520 ? 220 : 280, P = {l: 48, r: 14, t: 14, b: 26};
    // a short window zooms the points axis to the window's own range (behind-the-leader keeps 0 at the top)
    const vals = H.flatMap(h => ents.map(e => value(h, e)));
    const raw = Math.max(1, ...vals), low = H === series || invert ? 0 : Math.min(...vals);
    const span = Math.max(1, raw - low);
    const mag = 10 ** Math.floor(Math.log10(span / 5)), step = [1, 2, 5, 10].map(m => m * mag).find(v => v >= span / 5) || 1;
    const stepI = Math.max(1, Math.round(step)), max = Math.ceil(raw / stepI) * stepI, min = Math.floor(low / stepI) * stepI;
    const x = i => P.l + (W - P.l - P.r) * i / (H.length - 1);
    const y = v => invert ? P.t + (Ht - P.t - P.b) * (v - min) / (max - min) : Ht - P.b - (Ht - P.t - P.b) * (v - min) / (max - min);
    let s = `<svg width="${W}" height="${Ht}" viewBox="0 0 ${W} ${Ht}" role="img" aria-label="${aria}">`;
    for (let v = min; v <= max; v += stepI) { s += `<line x1="${P.l}" x2="${W - P.r}" y1="${y(v)}" y2="${y(v)}" stroke="currentColor" opacity=".08"/><text x="${P.l - 6}" y="${y(v) + 4}" text-anchor="end">${v}</text>`; }
    s += `<text transform="translate(13 ${(P.t + Ht - P.b) / 2}) rotate(-90)" text-anchor="middle">${ylab}</text>`;
    s += `<text x="${P.l}" y="${Ht - 6}">${fmt(H[0].date)}</text><text x="${W - P.r}" y="${Ht - 6}" text-anchor="end">${fmt(H[H.length - 1].date)}</text>`;
    // dates in between, every k days (1, 2, 3, a week, two...) so labels sit about 80px apart; none crowd the ends
    const room = (W - P.l - P.r) / 80, k = [1, 2, 3, 7, 14, 28, 56].find(v => (H.length - 1) / v <= room) || 56;
    for (let i = k; i < H.length - 1; i += k) {
      if (x(i) - P.l < 56 || W - P.r - x(i) < 56) continue;
      s += `<line x1="${x(i)}" x2="${x(i)}" y1="${P.t}" y2="${Ht - P.b}" stroke="currentColor" opacity=".06"/><text x="${x(i)}" y="${Ht - 6}" text-anchor="middle">${fmt(H[i].date)}</text>`;
    }
    const order = ents.map((e, j) => j).sort((a, b) => sel.has(ents[a]) - sel.has(ents[b]));   // highlighted lines on top
    order.forEach(j => {
      const e = ents[j], on = sel.has(e), dim = sel.size && !on;
      s += `<polyline fill="none" stroke="${col(j)}" stroke-width="${on ? 3.5 : 2}" stroke-linejoin="round" opacity="${dim ? .12 : .9}" points="${H.map((h, i) => x(i) + ',' + y(value(h, e))).join(' ')}"><title>${esc(e)}</title></polyline>`;
      if (on) s += `<circle cx="${x(H.length - 1)}" cy="${y(value(H[H.length - 1], e))}" r="4" fill="${col(j)}"/>`;
    });
    G = {x, y, W, P, Ht};
    s += '<g class="xh"></g>';
    el.innerHTML = s + '</svg><div class="ctip" hidden></div><div class="legend">' + ents.map((e, j) =>
      `<button type="button" class="${sel.has(e) ? 'on' : sel.size ? 'off' : ''}" data-e="${esc(e)}" aria-pressed="${sel.has(e)}"><i style="background:${col(j)}"></i>${esc(e)}</button>`).join('') +
      (sel.size ? '<button type="button" class="clear" data-clear="1">Show all</button>' : '') + '</div>';
  }
  // hover (desktop) or slide (phone): the day under the pointer, and the nearest line's total that day;
  // with entries highlighted, all of their totals
  const hide = () => { const g = el.querySelector('.xh'), t = el.querySelector('.ctip'); if (g) g.innerHTML = ''; if (t) t.hidden = true; };
  const scrub = ev => {
    const svg = el.querySelector('svg'); if (!svg || !G || ev.target.closest('.legend')) return;
    const r = svg.getBoundingClientRect(), px = ev.clientX - r.left, py = ev.clientY - r.top;
    const i = Math.round((px - G.P.l) / (G.W - G.P.l - G.P.r) * (H.length - 1));
    if (i < 0 || i >= H.length || py < 0 || py > G.Ht) return hide();
    const h = H[i], pool = sel.size ? ents.filter(e => sel.has(e)) : ents;
    const near = pool.reduce((a, e) => { const d = Math.abs(G.y(value(h, e)) - py); return !a || d < a.d ? {e, d} : a; }, null);
    const shown = (sel.size ? pool : [near.e]).sort((a, b) => value(h, b) * (invert ? -1 : 1) - value(h, a) * (invert ? -1 : 1));
    const cx = G.x(i);
    el.querySelector('.xh').innerHTML = `<line x1="${cx}" x2="${cx}" y1="${G.P.t}" y2="${G.Ht - G.P.b}" stroke="currentColor" opacity=".35"/>` +
      shown.map(e => `<circle cx="${cx}" cy="${G.y(value(h, e))}" r="4.5" fill="${col(ents.indexOf(e))}" stroke="var(--card)" stroke-width="2"/>`).join('');
    const rank = e => 1 + ents.filter(o => (h.totals[o] || 0) > (h.totals[e] || 0)).length;
    const t = el.querySelector('.ctip');
    t.innerHTML = `<div class="d">${fmt(h.date)}</div>` + shown.map(e =>
      `<div><i style="background:${col(ents.indexOf(e))}"></i>${esc(e)} <span class="d">${ord(rank(e))} ·</span> <b>${tipText(h, e)}</b></div>`).join('');
    t.hidden = false;
    const tw = t.offsetWidth, left = cx + 12 + tw > G.W ? cx - 12 - tw : cx + 12;
    t.style.left = Math.max(0, left) + 'px';
  };
  el.addEventListener('pointermove', scrub);
  el.addEventListener('pointerdown', scrub);
  el.addEventListener('pointerleave', hide);
  el.addEventListener('pointercancel', hide);
  let touched = false;
  el.addEventListener('click', e => {
    const b = e.target.closest('.legend button'); if (!b) return;
    touched = true;
    if (b.dataset.clear) sel.clear(); else { const n = b.dataset.e; sel.has(n) ? sel.delete(n) : sel.add(n); }
    draw();
  });
  let rt; window.addEventListener('resize', () => { clearTimeout(rt); rt = setTimeout(draw, 120); });
  draw();
  return {follow(me) { if (touched) return; sel.clear(); if (me && ents.includes(me)) sel.add(me); draw(); }, redraw: draw,
          range(n) { H = n && series.length > n + 1 ? series.slice(-(n + 1)) : series; hide(); draw(); }};
}

// Points behind the leader: day by day, like the chart above, so both tell the same story
const charts = [
  lineChart({el: $('#chart'), series: D.history || [], value: (h, e) => h.totals[e] || 0, ylab: 'Points',
    tipText: (h, e) => `${h.totals[e] || 0} pts`,
    aria: 'Points over time for every entry', empty: 'The chart fills in after a couple of daily updates.'}),
  lineChart({el: $('#behind'), series: D.history || [], invert: true, ylab: 'Points behind',
    tipText: (h, e) => { const b = Math.max(...Object.values(h.totals)) - (h.totals[e] || 0); return b ? `${b} behind` : 'Leader'; },
    value: (h, e) => Math.max(...Object.values(h.totals)) - (h.totals[e] || 0),
    aria: 'Points behind the leader over time for every entry', empty: 'The chart fills in after a couple of daily updates.'}),
];
// Head to head: one entry minus another, day by day (above 0 = the first one leads), then the teams that make the difference
const h2h = (() => {
  const H0 = D.history || [], A = $('#hh-a'), B = $('#hh-b'), el = $('#hh-chart'), info = $('#hh-info');
  const byRank = ST.map(s => s.entry), alpha = [...byRank].sort((a, b) => a.localeCompare(b));
  const teamsOf = e => (D.standings.find(s => s.entry === e) || {}).teams || [];
  const opts = alpha.map(e => `<option value="${esc(e)}">${esc(e)}</option>`).join('');
  A.innerHTML = opts; B.innerHTML = opts;
  const fmt = d => new Date(d + 'T12:00:00').toLocaleDateString('en-US', {month: 'short', day: 'numeric'});
  let H = H0, G = null;
  // the opponent defaults to whoever sits right above (the leader gets the runner-up)
  const nextTo = e => { const i = byRank.indexOf(e); return byRank[i > 0 ? i - 1 : 1]; };
  A.value = byRank[0]; B.value = nextTo(A.value);
  function draw() {
    const a = A.value, b = B.value;
    if (H.length < 2) { el.innerHTML = ''; return; }
    const gap = H.map(h => (h.totals[a] || 0) - (h.totals[b] || 0));
    const W = Math.max(280, el.clientWidth), Ht = W < 520 ? 230 : 250, P = {l: 50, r: 14, t: 12, b: 26};
    // even above and below 0, so each side's half (and its name on the axis) is the same size
    const m = Math.max(1, ...gap.map(Math.abs)), hi = m, lo = -m, span = hi - lo;
    const step = [1, 2, 5, 10, 20].find(v => span / v <= 5) || 20;
    const max = Math.ceil(hi / step) * step, min = Math.floor(lo / step) * step;
    const x = i => P.l + (W - P.l - P.r) * i / (H.length - 1), y = v => P.t + (Ht - P.t - P.b) * (max - v) / (max - min);
    const pts = gap.map((v, i) => `${x(i)},${y(v)}`).join(' '), z = y(0);
    const area = `${x(0)},${z} ${pts} ${x(H.length - 1)},${z}`;
    let s = `<svg width="${W}" height="${Ht}" viewBox="0 0 ${W} ${Ht}" role="img" aria-label="${esc(a)} minus ${esc(b)} over time">
      <defs><clipPath id="hh-up"><rect x="0" y="0" width="${W}" height="${z}"/></clipPath><clipPath id="hh-dn"><rect x="0" y="${z}" width="${W}" height="${Ht}"/></clipPath></defs>`;
    for (let v = min; v <= max; v += step) s += `<line x1="${P.l}" x2="${W - P.r}" y1="${y(v)}" y2="${y(v)}" stroke="currentColor" opacity="${v ? .08 : .35}"/><text x="${P.l - 6}" y="${y(v) + 4}" text-anchor="end">${v > 0 ? '+' + v : v < 0 ? '−' + -v : 0}</text>`;
    s += `<text x="${P.l}" y="${Ht - 6}">${fmt(H[0].date)}</text><text x="${W - P.r}" y="${Ht - 6}" text-anchor="end">${fmt(H[H.length - 1].date)}</text>`;
    // the axis says whose side is whose: the first entry ahead going up, the second going down
    const mid = (u, v) => (u + v) / 2;
    s += `<text transform="translate(16 ${mid(y(max) + 12, z)}) rotate(-90)" text-anchor="middle" style="fill:var(--me);font-weight:600">${esc(a)}</text>`;
    s += `<text transform="translate(16 ${mid(z, y(min) - 12)}) rotate(-90)" text-anchor="middle" style="font-weight:600">${esc(b)}</text>`;
    s += `<text x="12" y="${y(max) + 4}" text-anchor="middle" style="fill:var(--me)">▲</text><text x="12" y="${y(min) + 4}" text-anchor="middle">▼</text>`;
    const room = (W - P.l - P.r) / 80, k = [1, 2, 3, 7, 14, 28, 56].find(v => (H.length - 1) / v <= room) || 56;
    for (let i = k; i < H.length - 1; i += k) if (x(i) - P.l >= 56 && W - P.r - x(i) >= 56) s += `<line x1="${x(i)}" x2="${x(i)}" y1="${P.t}" y2="${Ht - P.b}" stroke="currentColor" opacity=".06"/><text x="${x(i)}" y="${Ht - 6}" text-anchor="middle">${fmt(H[i].date)}</text>`;
    s += `<polygon points="${area}" fill="var(--me)" opacity=".22" clip-path="url(#hh-up)"/><polygon points="${area}" fill="var(--mute)" opacity=".22" clip-path="url(#hh-dn)"/>`;
    s += `<polyline points="${pts}" fill="none" stroke="var(--me)" stroke-width="2.5" stroke-linejoin="round" clip-path="url(#hh-up)"/><polyline points="${pts}" fill="none" stroke="var(--mute)" stroke-width="2.5" stroke-linejoin="round" clip-path="url(#hh-dn)"/>`;
    const last = gap[gap.length - 1];
    s += `<circle cx="${x(H.length - 1)}" cy="${y(last)}" r="4" fill="${last >= 0 ? 'var(--me)' : 'var(--mute)'}"/><g class="xh"></g></svg><div class="ctip" hidden></div>`;
    el.innerHTML = s; G = {x, y, W, P, Ht, gap};
    // where the gap comes from: shared teams cancel out; the rest, side by side
    const ta = teamsOf(a), tb = teamsOf(b), shared = ta.filter(t => tb.includes(t));
    const only = (ts, o) => ts.filter(t => !o.includes(t)).map(t => [t, T[t]?.total || 0]).sort((p, q) => q[1] - p[1] || p[0].localeCompare(q[0]));
    const oa = only(ta, tb), ob = only(tb, ta), sum = l => l.reduce((n, [, v]) => n + v, 0);
    // each entry's whole list by points; the teams they both own (which cancel out) in orange
    const all = ts => ts.map(t => [t, T[t]?.total || 0]).sort((p, q) => q[1] - p[1] || p[0].localeCompare(q[0]));
    const col = (e, ts, cls) => { const l = all(ts); return `<div><h4 class="${cls}"><span>${esc(e)}</span><span>${sum(l)}</span></h4>${l.map(([t, v]) =>
      `<div class="hh-row${shared.includes(t) ? ' sh' : ''}"><span>${esc(t)}</span><b>${v}</b></div>`).join('')}</div>`; };
    // games their teams have played against each other (shared teams left out: those count for both)
    let w = 0, l = 0;
    oa.forEach(([t]) => (T[t]?.games || []).forEach(g => { if (g.completed && ob.some(([u]) => u === g.opp_name)) g.won ? w++ : l++; }));
    info.innerHTML = `<div class="hh-cols">${col(a, ta, 'a')}${col(b, tb, '')}</div>` +
      (w + l ? `<div class="hh-sub">${esc(a)}'s teams vs ${esc(b)}'s: <b>${w}-${l}</b></div>` : '');
  }
  const hide = () => { const g = el.querySelector('.xh'), t = el.querySelector('.ctip'); if (g) g.innerHTML = ''; if (t) t.hidden = true; };
  const scrub = ev => {
    const svg = el.querySelector('svg'); if (!svg || !G) return;
    const r = svg.getBoundingClientRect(), i = Math.round((ev.clientX - r.left - G.P.l) / (G.W - G.P.l - G.P.r) * (H.length - 1));
    if (i < 0 || i >= H.length) return hide();
    const v = G.gap[i], cx = G.x(i);
    el.querySelector('.xh').innerHTML = `<line x1="${cx}" x2="${cx}" y1="${G.P.t}" y2="${G.Ht - G.P.b}" stroke="currentColor" opacity=".35"/><circle cx="${cx}" cy="${G.y(v)}" r="4.5" fill="${v >= 0 ? 'var(--me)' : 'var(--mute)'}" stroke="var(--card)" stroke-width="2"/>`;
    const t = el.querySelector('.ctip');
    t.innerHTML = `<div class="d">${fmt(H[i].date)}</div><b>${v ? esc(v > 0 ? A.value : B.value) + ' up ' + Math.abs(v) : 'Tied'}</b>`;
    t.hidden = false; const tw = t.offsetWidth; t.style.left = Math.max(0, cx + 12 + tw > G.W ? cx - 12 - tw : cx + 12) + 'px';
  };
  ['pointermove', 'pointerdown'].forEach(n => el.addEventListener(n, scrub));
  el.addEventListener('pointerleave', hide);
  A.onchange = () => { if (B.value === A.value) B.value = nextTo(A.value); draw(); };
  B.onchange = () => { if (B.value === A.value) A.value = nextTo(B.value); draw(); };
  return {follow(me) { if (me && byRank.includes(me)) { A.value = me; B.value = nextTo(me); } draw(); }, redraw: draw,
          range(n) { H = n && H0.length > n + 1 ? H0.slice(-(n + 1)) : H0; hide(); draw(); }};
})();
charts.push(h2h);
window.chartFollowMe = me => charts.forEach(c => c.follow(me));
window.chartRedraw = () => charts.forEach(c => c.redraw());
// Season | 2 wks: one switch for both line charts, remembered on this device; shown once the season is longer than the window
(() => {
  const RK = 'shu-range', sw = [...document.querySelectorAll('.rng')], N = 14;
  if ((D.history || []).length <= N + 7) return;
  let r = 'season'; try { r = localStorage.getItem(RK) || 'season'; } catch (e) {}
  const set = v => { r = v; document.querySelectorAll('.rng button').forEach(b => b.classList.toggle('on', b.dataset.r === v));
    charts.forEach(c => c.range(v === 'season' ? 0 : N)); try { localStorage.setItem(RK, v); } catch (e) {} };
  // a switch on each chart's heading; they stay in step, since both charts show the same window
  sw.forEach(x => { x.hidden = false; x.onclick = e => { const b = e.target.closest('button'); if (b) set(b.dataset.r); }; });
  set(r);
})();   // the Trends tab redraws on show (a hidden panel has no width)

// summary card for the picked entry, at the top of the Standings tab
const ord = n => n + (n % 100 >= 11 && n % 100 <= 13 ? 'th' : ['th', 'st', 'nd', 'rd'][n % 10] || 'th');
function renderMyCard(me) {
  const el = $('#mycard'), s = ST.find(x => x.entry === me);
  if (!s) {   // nobody picked yet: point them at the picker instead of hiding the card
    el.innerHTML = `<div class="mycard mc-empty" role="button" tabindex="0"><span class="mc-e1">Your Daily Summary</span><span class="mc-e2">Pick your entry above to see tonight's scores and yesterday's results for just your teams.</span></div>`;
    const open = () => { const p = $('#me'); p.focus(); try { p.showPicker(); } catch (e) {} };
    el.firstChild.onclick = open; el.firstChild.onkeydown = e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); open(); } };
    el.hidden = false; return;
  }
  const tied = ST.filter(x => x.rank === s.rank).length > 1;
  // one row per side the entry owns: team · vs/at opponent · score · pts · status
  const mineSide = sd => sd.pool && (sd.owners || []).includes(me);
  // both teams are the entry's: one row, since the result is settled for them (one win, one loss, +1 either way)
  const bothRow = (g, finals) => {
    const a = g.away, h = g.home, live = !g.completed && g.live, fin = g.completed && a.final != null;
    const w = fin ? (a.won ? a : h) : null, l = fin ? (a.won ? h : a) : null;
    const team = (fin ? `<b class="tn">${esc(w.team)}</b><i>${g.neutral ? 'vs' : w === h ? 'vs' : 'at'}</i><b class="tn o">${esc(l.team)}</b>`   // both teams are theirs: both bold
      : `<b class="tn">${esc(a.team)}</b><i>${g.neutral ? 'vs' : 'at'}</i><b class="tn o">${esc(h.team)}</b>`);
    const full = fin ? `${w.team} ${g.neutral ? 'vs' : w === h ? 'vs' : 'at'} ${l.team}` : `${a.team} ${g.neutral ? 'vs' : 'at'} ${h.team}`;
    const sc = fin ? `<b>${w.final}</b>-<b>${l.final}</b>` : live && a.live != null ? `<b>${a.live}</b>-<b>${h.live ?? 0}</b>` : '';   // both numbers are theirs
    const st = g.completed ? esc(g.final_label || 'Final') : live ? esc(g.live.detail) : finals ? 'No result' : esc(tipTime(g));
    const pts = g.completed ? pb((a.pts || 0) + (h.pts || 0)) : '<span></span>';
    return {pts: g.completed ? (a.pts || 0) + (h.pts || 0) : 0, done: g.completed, won: true, both: true,
      html: (sc || g.completed
        ? `<div class="mc-g both">${gkc(g)}<span class="t" data-full="${esc(full)}" title="${esc(full)}">${team}</span><span class="s">${sc}</span>${pts}<span class="st${live ? ' live' : ''}">${st}</span></div>`
        : `<div class="mc-g both">${gkc(g)}<span class="t wide" data-full="${esc(full)}" title="${esc(full)}">${team}</span><span class="st">${st}</span></div>`)};
  };
  const rows = (td, finals) => (td?.games || []).flatMap(g => mineSide(g.away) && mineSide(g.home) ? [bothRow(g, finals)] : [[g.away, g.home, false], [g.home, g.away, true]]
    .filter(([m]) => mineSide(m)).map(([m, o, isHome]) => {
      const live = !g.completed && g.live;
      const vs = g.neutral ? 'vs' : isHome ? 'vs' : 'at';
      let sc = '', cls = '';
      // the entry's own number is bold, win or lose, so it's clear which side is theirs
      if (g.completed && m.final != null) { sc = `<b>${m.won ? 'W' : 'L'} ${m.final}</b>-${o.final}`; cls = m.won ? '' : 'trail'; }
      else if (live && m.live != null) { sc = `<b>${m.live}</b>-${o.live ?? 0}`; }
      const pts = g.completed ? pb(m.pts || 0) : '<span></span>';
      const st = g.completed ? esc(g.final_label || 'Final') : live ? esc(g.live.detail) : finals ? 'No result' : esc(tipTime(g));
      const team = `<b class="tn">${esc(m.team)}</b><i>${vs} ${esc(o.team)}</i>`;
      return {pts: g.completed ? (m.pts || 0) : 0, done: g.completed, won: !!m.won,
        // before tip there's no score or points yet, so the matchup gets that space instead of being cut off
        html: sc || g.completed
          ? `<div class="mc-g">${gkc(g)}<span class="t" data-full="${esc(`${m.team} ${vs} ${o.team}`)}" title="${esc(`${m.team} ${vs} ${o.team}`)}">${team}</span><span class="s ${cls}">${sc}</span>${pts}<span class="st${live ? ' live' : ''}">${st}</span></div>`
          : `<div class="mc-g">${gkc(g)}<span class="t wide" data-full="${esc(`${m.team} ${vs} ${o.team}`)}" title="${esc(`${m.team} ${vs} ${o.team}`)}">${team}</span><span class="st">${st}</span></div>`};
    }));
  const today = rows(STALE ? D.today : {games: [...(D.today?.games || [])].sort((a, b) => phase(a) - phase(b))}, false), yest = rows(D.yesterday, true);
  const started = (D.today?.games || []).some(g => g.live || g.completed);
  // a day with none of the entry's games keeps its section as one line, so it's clear rather than missing
  const sec = (title, right, list) => list.length ? `<div class="mc-sec"><div class="mc-h"><span>${title}</span><span>${right}</span></div>${list.map(r => r.html).join('')}</div>`
    : `<div class="mc-sec mc-y"><span>${title}</span><span class="ysum none">No games</span></div>`;
  // Time decides what's worth the space: mornings lead with last night's results (and preview today);
  // from noon, or the first final, it's just today. Yesterday stays in the Games tab.
  // today's finals so far: record and points, like the Yesterday line
  const tdone = today.filter(r => r.done), tpts = tdone.reduce((a, r) => a + r.pts, 0);
  const tw = tdone.filter(r => r.won).length, tl = tdone.filter(r => !r.won || r.both).length;
  const tsum = tdone.length ? `<span class="ysum"><b class="rec">${tw}-${tl}</b>${pb(tpts)}</span>` : '';
  const asof = started && D.scores_updated ? `as of ${esc(asOf())} ${ZONE}` : `Times ${ZONE}`;
  const todaySec = () => tsum ? sec(`Today <span class="mc-asof">· ${asof}</span>`, tsum, today) : sec('Today', asof, today);
  // after the switch, yesterday shrinks to one line: the day's record and points
  const ydone = yest.filter(r => r.done), ypts = ydone.reduce((a, r) => a + r.pts, 0);
  const yw = ydone.filter(r => r.won).length, yl = ydone.filter(r => !r.won || r.both).length;   // a both-yours game is a win and a loss
  const yline = ydone.length ? `<div class="mc-sec mc-y"><span>Yesterday</span><span class="ysum"><b class="rec">${yw}-${yl}</b>${pb(ypts)}</span></div>` : sec('Yesterday', '', []);
  const body = STALE ? sec('Yesterday', '', today) + sec(D.yesterday?.label || 'Earlier', '', yest)
    : MORNING ? sec('Yesterday', '', yest) + todaySec()
    : todaySec() + yline;
  el.innerHTML = `<div class="mycard"><div class="mc-top"><span class="mc-name">Daily Summary</span><span class="mc-rank">${tied ? 'T-' : ''}${ord(s.rank)}${mv(s.move)}</span></div>` +
    body + '</div>';
  el.hidden = false;
}

// value: salary vs points for every picked team, against the pool's average points per dollar
(function valueChart() {
  const el = $('#value'), info = $('#value-info');
  const pts = Object.keys(I).filter(t => I[t].owners.length).map(t => ({t, sal: I[t].salary, pts: z(T[t]).total, own: I[t].owners}));
  if (!pts.length) { el.innerHTML = ''; info.hidden = true; return; }
  const avg = pts.reduce((a, d) => a + d.pts, 0) / pts.length, mid = 10;   // the average picked team; $100 cap / 10 teams
  const quad = d => d.sal < mid ? (d.pts >= avg ? 'Steal' : 'Dud') : d.sal > mid ? (d.pts >= avg ? 'Worth it' : 'Bust') : (d.pts >= avg ? 'Above average' : 'Below average');
  let me = '', active = null, placed = [], labeled = [];
  function draw() {
    const W = Math.max(280, el.clientWidth), s0 = Math.min(...pts.map(d => d.sal)) - 1, s1 = Math.max(...pts.map(d => d.sal)) + 1;
    // teams on the same salary and points share a spot: pack them in a small grid around it, the viewer's on top
    const groups = {};
    pts.forEach(d => (groups[d.sal + ':' + d.pts] ||= []).push(d));
    const R = W < 360 ? 3.2 : W < 520 ? 3.6 : 4.2, gap = R * 2 + 1.6;
    const perRow = Math.max(2, Math.floor((W - 48) / (s1 - s0) / gap));
    const half = Math.max(0, ...Object.values(groups).map(l => (Math.ceil(l.length / Math.min(l.length, perRow)) - 1) / 2 * gap)) + R;
    const band = 20;   // a strip above and below the dots for the quadrant names
    const Ht = (W < 520 ? 230 : 280) + half * 2 + band * 2, P = {l: 48, r: 14, t: 8 + half + band, b: 36 + half + band};
    const raw = Math.max(2, ...pts.map(d => d.pts));
    const step = raw <= 5 ? 1 : raw <= 12 ? 2 : raw <= 30 ? 5 : 10, max = Math.ceil(raw / step) * step;
    const x = v => P.l + (W - P.l - P.r) * (v - s0) / (s1 - s0), y = v => Ht - P.b - (Ht - P.t - P.b) * v / max;
    let g = `<svg width="${W}" height="${Ht}" viewBox="0 0 ${W} ${Ht}" role="img" aria-label="Salary versus points for every picked team">`;
    for (let v = 0; v <= max; v += step) g += `<line x1="${P.l}" x2="${W - P.r}" y1="${y(v)}" y2="${y(v)}" stroke="currentColor" opacity=".08"/><text x="${P.l - 6}" y="${y(v) + 4}" text-anchor="end">${v}</text>`;
    const top = P.t - half - band, bot = Ht - P.b + half + band;
    const q = (tx, ty, a, txt) => `<text class="vq" x="${tx}" y="${ty}" text-anchor="${a}">${txt}</text>`;
    g += q(P.l + 4, top + 13, 'start', 'Steals') + q(W - P.r - 4, top + 13, 'end', 'Worth it') +   // names in the plot's outer corners
         q(P.l + 4, bot - 6, 'start', 'Duds') + q(W - P.r - 4, bot - 6, 'end', 'Busts');
    const xs = (s1 - s0) > 12 ? 2 : 1;
    for (let v = Math.ceil(s0 / xs) * xs; v <= s1; v += xs) g += `<text x="${x(v)}" y="${Ht - 26}" text-anchor="middle">$${v}</text>`;
    g += `<text x="${(P.l + W - P.r) / 2}" y="${Ht - 6}" text-anchor="middle">Salary</text>`;
    g += `<text transform="translate(13 ${(P.t + Ht - P.b) / 2}) rotate(-90)" text-anchor="middle">Points</text>`;
    g += `<line x1="${P.l}" y1="${y(avg)}" x2="${W - P.r}" y2="${y(avg)}" stroke="currentColor" opacity=".45" stroke-width="1.5" stroke-dasharray="5 4"/>`;
    g += `<line x1="${x(mid)}" y1="${top}" x2="${x(mid)}" y2="${bot}" stroke="currentColor" opacity=".45" stroke-width="1.5" stroke-dasharray="5 4"/>`;
    placed = [];
    Object.values(groups).forEach(list => {
      list.sort((a, b) => a.t.localeCompare(b.t));
      const n = list.length, cols = Math.min(n, perRow), rowsN = Math.ceil(n / cols);
      list.forEach((d, k) => {
        const c = k % cols, r = Math.floor(k / cols), inRow = Math.min(cols, n - r * cols);
        placed.push({d, cx: x(d.sal) + (c - (inRow - 1) / 2) * gap, cy: y(d.pts) - (r - (rowsN - 1) / 2) * gap});
      });
    });
    const mine = p => me && p.d.own.includes(me);
    placed.sort((a, b) => mine(a) - mine(b) || (active === b.d) - (active === a.d));
    placed.forEach(p => {
      const on = mine(p), sel = active === p.d;
      g += `<circle cx="${p.cx.toFixed(1)}" cy="${p.cy.toFixed(1)}" r="${sel ? R + 2 : R}" style="fill:${on ? 'var(--me)' : 'var(--mute)'}" opacity="${on || sel ? 1 : me ? .35 : .6}"${sel ? ' stroke="var(--ink)" stroke-width="1.5"' : ''}/>`;
    });
    // name one of the picked entry's teams per quadrant: the most points up top, the fewest down below
    labeled = [];
    if (me) {
      // each label grows away from the $10 line so it stays in its own quadrant; a label that would still
      // collide with one already placed (or a corner name) moves to the other side of its dot
      const mineP = placed.filter(mine), boxes = [], cw = 7;   // ~px per character at 12px bold
      const box = (p, up) => {
        // centered over (or under) the dot, slid sideways as needed to stay inside its own quadrant
        const len = p.d.t.length * cw;
        const lo = p.d.sal < mid ? P.l + 2 : x(mid) + 4, hi = p.d.sal < mid ? x(mid) - 4 : W - P.r;
        const x0 = Math.max(lo, Math.min(p.cx - len / 2, hi - len)), ty = up ? p.cy - R - 7 : p.cy + R + 15;
        return {x0, x1: x0 + len, y0: ty - 12, y1: ty + 3, ty, tx: x0, a: 'start'};
      };
      const hits = b => b.y0 < top + 18 || b.y1 > bot - 16 || boxes.some(o => b.x0 < o.x1 && o.x0 < b.x1 && b.y0 < o.y1 && o.y0 < b.y1);
      const lab = (p, up) => {
        let b = box(p, up);
        if (hits(b)) { const o = box(p, !up); if (!hits(o)) b = o; }
        boxes.push(b);
        return `<text class="vlab" x="${b.tx}" y="${b.ty}" text-anchor="${b.a}">${esc(p.d.t)}</text>`;
      };
      const pick = (keep, better) => { const l = mineP.filter(p => keep(p.d)); return l.length ? l.reduce((a, b) => better(b.d, a.d) ? b : a) : null; };
      const most = (b, a) => b.pts > a.pts || (b.pts === a.pts && b.sal < a.sal), low = (b, a) => b.pts < a.pts || (b.pts === a.pts && b.sal > a.sal);
      [[d => d.sal < mid && d.pts >= avg, most, true, 'Steal'], [d => d.sal > mid && d.pts >= avg, most, true, 'Worth it'],
       [d => d.sal < mid && d.pts < avg, low, false, 'Dud'], [d => d.sal > mid && d.pts < avg, low, false, 'Bust']]
        .forEach(([keep, better, up, q]) => { const p = pick(keep, better); if (p) { g += lab(p, up); labeled.push({d: p.d, q}); } });
    }
    el.innerHTML = g + '</svg><div class="vkey">' + (me ? '<span><i style="background:var(--me)"></i>Your teams</span><span><i style="background:var(--mute);opacity:.5"></i>Other picked teams</span>' : '<span><i style="background:var(--mute)"></i>Picked teams</span>') +
      `<span><i class="dash"></i>Average picked team (${avg.toFixed(1)} pts, $10)</span></div>`;
  }
  // with nothing tapped, the caption lists the labeled teams with their records
  const rec = d => wl(T[d.t]).join('-');
  function describe(d) {
    if (!d) {
      // laid out like the quadrants: Steal | Worth it over Dud | Bust
      const cell = q => { const x = labeled.find(l => l.q === q); return `<div><span class="vq2">${q}</span>${x ? `<b>${esc(x.d.t)}</b> ${rec(x.d)}` : '<span class="none">None</span>'}</div>`; };
      info.innerHTML = labeled.length ? `<div class="vgrid">${['Steal', 'Worth it', 'Dud', 'Bust'].map(cell).join('')}</div><div class="vtap">Tap a dot to see any team.</div>` : 'Tap a dot to see the team.';
      return;
    }
    info.innerHTML = `<div><b>${esc(d.t)}</b> ${rec(d)} · $${d.sal} · <b>${d.pts}</b> pt${d.pts === 1 ? '' : 's'} · ${quad(d)}</div><div class="vby">Picked by ${ownList(d.own)}</div>`;
    info.querySelectorAll('.o').forEach(n => n.classList.toggle('me', n.dataset.o === me));
  }
  el.addEventListener('click', e => {
    const svg = el.querySelector('svg'); if (!svg) return;
    const b = svg.getBoundingClientRect(), px = e.clientX - b.left, py = e.clientY - b.top;
    let best = null, bd = 18 * 18;   // forgiving hit area: nearest dot within 18px
    placed.forEach(p => { const dd = (p.cx - px) ** 2 + (p.cy - py) ** 2; if (dd < bd) { bd = dd; best = p.d; } });
    active = best === active ? null : best; describe(active); draw();
  });
  window.valueFollowMe = m => { me = m || ''; draw(); describe(active); };
  describe(null);
  window.valueRedraw = draw;
  let rt; window.addEventListener('resize', () => { clearTimeout(rt); rt = setTimeout(draw, 120); });
  draw();
})();

// "Viewing as": each visitor picks their entry once; it's remembered on this device only (no accounts)
(function viewingAs() {
  const KEY = 'shu-hoops-me', pick = $('#me');
  const store = {get: () => { try { return localStorage.getItem(KEY) || ''; } catch (e) { return ''; } },
                 set: v => { try { v ? localStorage.setItem(KEY, v) : localStorage.removeItem(KEY); } catch (e) {} }};
  const byName = [...D.standings].sort((a, b) => (a.full || a.entry).localeCompare(b.full || b.entry));
  pick.insertAdjacentHTML('beforeend', byName.map(s => `<option value="${esc(s.entry)}">${esc(s.full || s.entry)}</option>`).join(''));
  function apply(me) {
    document.body.classList.toggle('has-me', !!me);
    document.querySelectorAll('#standings tr.entry-row').forEach(tr => {
      const on = tr.dataset.entry === me;
      tr.classList.toggle('me', on);
      tr.nextElementSibling?.classList.toggle('me', on);
    });
    document.querySelectorAll('.o[data-o]').forEach(n => n.classList.toggle('me', n.dataset.o === me));
    // the viewer's games float to the top of Today's and Yesterday's lists (otherwise original order)
    ['#today', '#yesterday'].forEach(id => {
      const list = $(id), games = [...list.querySelectorAll(':scope > .game')];
      games.sort((x, y) => (!!y.querySelector('.o.me') - !!x.querySelector('.o.me')) || (x.dataset.idx - y.dataset.idx))
           .forEach(g => list.append(g));
      // a heavier divider under the viewer's last game, only when other games follow
      // outline the viewer's block of games: sides on each, top on the first, bottom on the last
      const mine = games.filter(g => g.querySelector('.o.me'));
      games.forEach(g => g.classList.remove('mine', 'myfirst', 'mylast'));
      mine.forEach(g => g.classList.add('mine'));
      if (mine.length) { mine[0].classList.add('myfirst'); mine[mine.length - 1].classList.add('mylast'); }
    });
    document.querySelectorAll('#teams tr.entry-row[data-owners]').forEach(tr => {
      const on = !!me && JSON.parse(tr.dataset.owners).includes(me);
      tr.classList.toggle('mine', on);
      tr.nextElementSibling?.classList.toggle('mine', on);
    });
    window.teamsFollowMe?.(me);
    window.chartFollowMe?.(me);
    window.valueFollowMe?.(me);
    renderMyCard(me);
  }
  let me = store.get();
  if (me && !D.standings.some(s => s.entry === me)) me = '';   // entry renamed or removed
  pick.value = me;
  apply(me);
  pick.addEventListener('change', () => { me = pick.value; store.set(me); apply(me); });
})();
// tabs: chosen by the link (#games etc.), else the last one used on this device, else Standings
(function tabs() {
  const KEY = 'shu-hoops-tab', names = ['standings', 'games', 'teams', 'trends'];
  const btns = [...document.querySelectorAll('#tabs button')], panels = [...document.querySelectorAll('.panel')];
  let cur = null;
  function show(name, scroll) {
    if (!names.includes(name)) name = 'standings';
    const changed = name !== cur; cur = name;
    btns.forEach(b => b.setAttribute('aria-selected', b.dataset.tab === name));
    panels.forEach(p => p.hidden = p.dataset.panel !== name);
    try { localStorage.setItem(KEY, name); } catch (e) {}
    // links like …/#games open that tab; the hash is then cleared so the browser never jumps to a same-named element
    if (location.hash) history.replaceState(null, '', location.pathname + location.search);
    if (name === 'trends') { window.chartRedraw?.(); window.valueRedraw?.(); }
    if (changed && scroll) window.scrollTo(0, 0);
  }
  let saved = ''; try { saved = localStorage.getItem(KEY) || ''; } catch (e) {}
  show(location.hash.slice(1) || saved, false);
  if (scrollY) scrollTo(0, 0);   // a #standings/#teams link would otherwise land on the same-named table
  btns.forEach(b => b.addEventListener('click', () => show(b.dataset.tab, true)));
  window.addEventListener('hashchange', () => { if (location.hash) show(location.hash.slice(1), true); });
})();
</script>
</body>
</html>
"""


def share_description(data):
    """One line for link previews, e.g. 'Leader: Mike LoMauro (10 pts) · Standings through Wed, Nov 4'."""
    st = data.get("standings") or []
    if not st:
        return "Season-long standings for the SHU College Hoops Pool"
    top = [s for s in st if s["rank"] == 1]
    names = " & ".join(s.get("full") or s["entry"] for s in top[:2]) + (f" +{len(top) - 2}" if len(top) > 2 else "")
    lead = f'{"Leaders" if len(top) > 1 else "Leader"}: {names} ({top[0]["total"]} pts)'
    return lead + (f' · Standings through {data["through"]}' if data.get("through") else "")


def render_html(data):
    blob = json.dumps(data).replace("</", "<\\/")
    # the pool's point values, so the page can weigh what a game is worth (Game of the Day)
    pts = json.dumps({"nonconf": C.PTS_NONCONF_WIN, "conf": C.PTS_CONF_WIN, "ct": C.PTS_CONF_TOURNEY_WIN,
                      "ct_champ": C.PTS_CONF_TOURNEY_CHAMP, "ncaa": C.PTS_NCAA_ROUND})
    return (TEMPLATE.replace("__OG_DESC__", html.escape(share_description(data), quote=True))
            .replace("__PTS__", pts).replace("__DATA__", blob))
