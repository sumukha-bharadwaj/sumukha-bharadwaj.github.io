#!/usr/bin/env python3
"""Writes index.html from the content below. Run: python3 build.py"""
import html, json, pathlib
from struct import unpack
ROOT = pathlib.Path(__file__).parent
e = html.escape
LI = "https://www.linkedin.com/in/sumukha-bharadwaj-g-0a1515249/"
IG = "https://www.instagram.com/summi_bharadwaj/"
POST = "https://www.linkedin.com/feed/update/urn:li:activity:"

FILMS = [
 ("21UYvy6_iic", "Launching Genloop", "1:50", "Genloop, with Wolfram Laboratories", "Shot on Sony Burano with Cooke SP3 lenses."),
 ("2Dvqfh06HnA", "Ananth, Bengaluru", "3:33", "Ananth Technologies, with Wolfram Laboratories", "Inside the Bengaluru facility, with the founder’s interview."),
 ("u1df5MblC-E", "Mission SANA", "3:00", "Red Balloon Aerospace", "Launch day for India’s first super pressure balloon, 27 May 2026."),
 ("yKpAK-e-eUE", "Drone drop test", "1:39", "Inbound Aerospace, with Wolfram Laboratories", "A parachute drop from a drone, out in the field."),
 ("IEkJMwbr8dA", "Launch readiness", "2:08", "Red Balloon Aerospace", "The full rehearsal, two weeks before SANA flew."),
 ("XaQjxk0Q7-c", "Rocket Nimbus", "3:14", "DJS Impulse", "A documentary on a student team and their first rocket."),
 ("Ng8mvrNF5n8", "Welcome to Red Balloon", "0:38", "Red Balloon Aerospace", "Inside the facility where the balloon was built by hand."),
]
SETS = [
 dict(id="khushi", title="ಯಾವುದು ಖುಷಿ?", lang="kn", sub="Which one is happiness?", imgs=["s1-3","s1-2","s1-6","s1-5","s1-7","s1-0"],
  cr=[("Concept, capture and edit","Sumukha Bharadwaj"),("In frame","Ranjini Prabhu"),("Styling","Nikitha K R"),("Make-up","Demure by Manisha"),("Outfit","Elarni"),("Caption","Ravi R Prabhu")]),
 dict(id="alone", title="The urge to be alone", imgs=["s2-0","s2-1","s2-3","s2-6","s2-4"],
  cr=[("Capture and edit","Sumukha Bharadwaj"),("In frame","Shamita Gowda"),("Concept and styling","Nikitha K R"),("Make-up","Plavanya"),("Outfit","Elarni")]),
 dict(id="daydream", title="A daydream", imgs=["s3-0","s3-2","s3-3","s3-5"],
  cr=[("Creative direction, photography and edit","Sumukha Bharadwaj"),("Muse","Sangeetha Bhat"),("Styling","Nikitha K R"),("Make-up","Nethra Rajesh")]),
 dict(id="child", title="To be the child that I was", imgs=["s4-3","s5-2","s4-9","s4-1","s4-0"],
  cr=[("Capture and edit","Sumukha Bharadwaj"),("Muse","Sangeetha Bhat"),("Concept and styling","Nikitha K R"),("Make-up","Nethra Rajesh"),("Outfit","Elarni")]),
]
BE = "https://www.behance.net/gallery/"
ME = [("Photography and edit","Sumukha Bharadwaj")]
SETS = [dict(id="urban", title="Urban nights", sub="And the struggles with solitude", imgs=["u4-1","u4-0","u3-2","u2-1","u3-7","u2-2"], cr=ME, be="230621133/Urban-nights-and-the-struggles-with-soltitude")] + SETS[:2] + [
 dict(id="nymph", title="Nymph", imgs=["n6-0","n5-0","n6-1","n5-1","n6-7"], cr=ME, be="230619857/Nymph-")] + SETS[2:3] + [
 dict(id="meta", title="Metamorphosis", imgs=["m37-2","m40-3","m40-0","m40-5","m37-4"], cr=ME, be="210286889/Metamorphosis")] + SETS[3:]
WALL = [("warm-0","Warmth in her heart","210351115/Warmth-in-her-heart-"),("kushee-4","Kushee","211997253/Kushee"),("matsya-1","Matsya Kanya","210289239/Matsya-Kanya-"),
 ("canary-0","Canary","210274751/canary"),("shanti-0","Shantiniketan","210356459/SHANTINIKETAN"),("streams-0","Streams","210354557/Streams"),("nikki-0","Nikki","210270077/Nikki-")]
PLACES = [
 dict(id="antara", title="Antara", sub="By Sanctity Ferme, near Bengaluru", imgs=["a-15","a-7","a-4","a-17","a-2","a-11"], cr=[("Photography, film and edit","Sumukha Bharadwaj")]),
 dict(id="house", title="A house in the trees", sub="Real estate photography", imgs=["h-14","h-12","h-16","h-0","h-2","h-17"], cr=[("Photography","Sumukha Bharadwaj")]),
]
REELS = [("r1","7434879931773353984","The White Room Café"),("r4","7434878045007527936","The White Room Café"),("r3","7434878368753336320","From pot to plate, The White Room Café"),("r5","7431750303709831168","Antara by Sanctity Ferme")]

def size(p):
    d = p.read_bytes(); i = 2
    while True:
        m, l = d[i+1], unpack(">H", d[i+2:i+4])[0]
        if m in (0xC0, 0xC1, 0xC2):
            h, w = unpack(">HH", d[i+5:i+9]); return w, h
        i += 2 + l
def img(n, alt, eager=False):
    w, h = size(ROOT/"img"/f"{n}.jpg")
    return f'<img src="img/{n}.jpg" width="{w}" height="{h}" alt="{e(alt)}"' + ('' if eager else ' loading="lazy"') + '>'
def credits(cr): return '<p class="billing">' + ' '.join(f'<span><small>{e(a)}</small> {e(b)}</span>' for a, b in cr) + '</p>'
def film(f, lead=False):
    i, t, d, c, x = f
    return f'''<a id="{'sana' if i == 'u1df5MblC-E' else 'film-'+i}" class="film{' lead' if lead else ''}" href="https://www.youtube.com/watch?v={i}" data-yt="{i}" data-title="{e(t)}">
<span class="shot">{img("yt-"+i, f"Still from {t}")}<b class="time">{d}</b></span>
<span class="ft"><strong>{e(t)}</strong><em>{e(c)}</em></span><span class="fd">{e(x)}</span></a>'''
def group(s, kind):
    lang = f' lang="{s["lang"]}"' if "lang" in s else ''
    sub = f'<p class="sub">{e(s["sub"])}</p>' if "sub" in s else ''
    frames = ''.join(f'<a href="img/{n}.jpg" data-set="{s["id"]}">{img(n, s.get("sub", s["title"]) + ", frame " + str(k+1))}</a>' for k, n in enumerate(s["imgs"]))
    more = f'<p class="more"><a href="{BE}{s["be"]}" target="_blank" rel="noopener">See the full shoot on Behance</a></p>' if "be" in s else ''
    return f'<section class="set {kind} {s["id"]}" id="{s["id"]}" data-title="{e(s["title"])}"><header><h3{lang}>{e(s["title"])}</h3>{sub}</header><div class="frames n{len(s["imgs"])}">{frames}</div>{credits(s["cr"])}{more}</section>'

wall = ''.join(f'<a href="{BE}{u}" target="_blank" rel="noopener">{img(n, t)}<span>{e(t)}</span></a>' for n, t, u in WALL)
ad = f'''<a class="film lead" href="{BE}249547433/Mock-AD-shoot" target="_blank" rel="noopener"><span class="shot">{img("ad","Mixer grinder and jars lit against a dark set")}<b class="time">Behance</b></span><span class="ft"><strong>Silencio mixer</strong><em>Concept ad</em></span><span class="fd">A practice commercial, not a client commission. Cinematography: Vijay VR Nambiar and Sumukha Bharadwaj</span></a>'''
adaptation = f'''<a class="film lead" href="https://vimeo.com/1258475826" data-vimeo="1258475826" data-title="Savaari"><span class="shot">{img("vm-1258475826","Auto driver in his yellow auto, seen from the side through a doorway")}<b class="time">14:43</b></span><span class="ft"><strong>Savaari</strong><em>Short film</em></span><span class="fd">Director of photography: Sumukha Bharadwaj</span></a>'''
documentary = f'''<a class="film lead" href="https://www.youtube.com/watch?v=0DHr04xYv6s" data-yt="0DHr04xYv6s" data-title="ALAI"><span class="shot">{img("yt-0DHr04xYv6s","Surfer in a yellow shirt riding a breaking wave, seen from above")}<b class="time">13:59</b></span><span class="ft"><strong>ALAI</strong><em>Surfing</em></span><span class="fd">Director of photography: Sumukha Bharadwaj</span></a>'''
# (logo file, name shown beside it or None, full name, where it links)
BRANDS = [("redballoon.png","Red Balloon Aerospace","Red Balloon Aerospace","#sana"),("ananth.png",None,"Ananth Technologies","#film-2Dvqfh06HnA"),
 ("inbound.png",None,"Inbound Aerospace","#film-yKpAK-e-eUE"),("genloop.svg",None,"Genloop","#film-21UYvy6_iic"),("djs.jpg",None,"DJS Impulse","#film-XaQjxk0Q7-c"),
 ("sanctity.png","Sanctity Ferme","Sanctity Ferme","#antara"),(None,"The White Room Café","The White Room Café","#reels"),("wolfram.jpg","Wolfram Laboratories","Wolfram Laboratories","#films")]
def brands(copy):
    hide = ' aria-hidden="true"' if copy else ''
    tab = ' tabindex="-1"' if copy else ''
    return f'<ul{hide}>' + ''.join(f'<li><a href="{h}"{tab}>' + (f'<img src="logos/{f}" alt="{"" if t else e(n)}">' if f else '') + (f'<span>{e(t)}</span>' if t else '') + '</a></li>' for f, t, n, h in BRANDS) + '</ul>'
logos = ''.join(brands(i) for i in range(4))
from urllib.parse import quote
PHONE = "917892540486"
BUSINESS = "Hi Sumukha, I saw your portfolio and I'd like to talk about a shoot for my business.\n\nCompany: \nWhat we need: \nDate and place: "
PERSONAL = "Hi Sumukha, I saw your portfolio and I'd like to book a personal shoot.\n\nName: \nType of shoot: \nDate and place: "
def wa(label, hint, msg): return f'<a href="https://wa.me/{PHONE}?text={quote(msg)}" target="_blank" rel="noopener"><strong>{label}</strong><span>{hint}</span></a>'
whatsapp = wa("Business inquiry","Brand films, events, products, property",BUSINESS) + wa("Individual inquiry","Portraits, fashion, personal shoots",PERSONAL)
SERVICES = [("Brand films","#films"),("Event coverage","#sana"),("Portraits and fashion","#portraits"),("Real estate","#places"),("Food and café reels","#reels")]
services = ''.join(f'<li><a href="{h}">{e(t)}</a></li>' for t, h in SERVICES)
hero = ''.join(f'<a href="#{h}" aria-label="{e(a)}">{img(n, a, True)}</a>' for n, h, a in [("s1-3","khushi","Woman in teal beside a bare tree"),("s2-6","alone","Woman in cobalt at the edge of a temple tank"),("s3-0","daydream","Woman in magenta among fallen flowers"),("s4-3","child","Woman in denim holding marigold and pink flowers")])
reels = ''.join(f'<a href="{POST}{u}/" target="_blank" rel="noopener"><video src="video/{v}.mp4" poster="video/{v}.jpg" muted loop playsinline preload="none" aria-label="{e(t)}"></video><span>{e(t)}</span></a>' for v, u, t in REELS)

page = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Sumukha Bharadwaj, Director of Photography</title>
<meta name="description" content="Films, portraits and real estate shot by Sumukha Bharadwaj, a freelance director of photography in Bengaluru.">
<link rel="canonical" href="https://sumukha-bharadwaj.github.io/">
<meta property="og:type" content="website"><meta property="og:url" content="https://sumukha-bharadwaj.github.io/"><meta property="og:title" content="Sumukha Bharadwaj, Director of Photography"><meta property="og:description" content="Films, portraits and real estate, shot in Bengaluru."><meta property="og:image" content="https://sumukha-bharadwaj.github.io/img/yt-u1df5MblC-E.jpg"><meta property="og:image:width" content="1280"><meta property="og:image:height" content="720"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="img/avatar.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Sofia+Sans:wght@400;600&family=Sofia+Sans+Extra+Condensed:wght@500;800&family=Noto+Sans+Kannada:wght@700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css"></head><body>
<nav><a href="#films">Films</a><a href="#portraits">Portraits</a><a href="#places">Real estate</a><a href="#reels">Reels</a><a href="#contact">Contact</a></nav>
<main>
<div class="hero"><div class="strip">{hero}</div><h1>Sumukha Bharadwaj</h1><p>Director of photography, Bengaluru</p></div>
<div class="brands" role="region" aria-label="Brands and teams Sumukha has worked with"><div class="track">{logos}</div></div>
<div class="films" id="films"><h2>Films</h2>
<section id="corporate"><h3>Corporate</h3>{film(FILMS[0], True)}<div class="rest">{''.join(film(f) for f in FILMS[1:])}</div></section>
<section id="concept"><h3>Concept ads</h3>{ad}</section>
<section id="adaptation"><h3>Adaptation</h3>{adaptation}</section>
<section id="documentary"><h3>Documentary</h3>{documentary}</section></div>
<div id="portraits"><h2 class="vh">Portraits</h2><div class="fold" id="fold">{''.join(group(s,"tall") for s in SETS)}
<section class="wall"><h3>More portraits</h3><div class="mason">{wall}</div><p class="more"><a href="https://www.behance.net/summibharadwaj" target="_blank" rel="noopener">See every project on Behance</a></p></section></div>
<p class="seemore" hidden><button aria-controls="fold">See more</button></p></div>
<div id="places"><h2 class="vh">Real estate</h2>{''.join(group(s,"wide") for s in PLACES)}</div>
<section class="reels" id="reels"><h2>Reels</h2><div class="row">{reels}</div></section>
<section class="training" id="training"><h2>Trained at LV&nbsp;Prasad Film &amp;&nbsp;TV&nbsp;Academy</h2><div class="two"><p class="years">2021 to 2023</p>
<p>Sumukha studied at LV Prasad before going freelance as a director of photography in August 2023. His training covered camera operation, short films, storytelling, writing, editing and post-production.</p></div></section>
<section class="contact" id="contact"><h2>Have something to shoot?</h2>
<div class="two"><ul>{services}</ul>
<div><p>Sumukha shoots, grades and edits. He is based in Bengaluru and available for freelance work. He has shot on the Sony Burano with Cooke SP3 lenses, and on the Sony a7 IV.</p>
<h3>WhatsApp Sumukha</h3><div class="wa">{whatsapp}</div>
<p class="links"><a href="{LI}" target="_blank" rel="noopener">Message on LinkedIn</a><a href="{IG}" target="_blank" rel="noopener">See more on Instagram</a><a href="https://www.behance.net/summibharadwaj" target="_blank" rel="noopener">Full archive on Behance</a></p></div></div></section>
</main>
<a class="totop" href="#top" aria-label="Back to top"><svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="3" aria-hidden="true"><path d="M12 21V4M4 12l8-8 8 8"/></svg></a>
<dialog id="view"><button class="x" aria-label="Close">Close</button><div class="stage"></div><div class="bar"><button class="prev">Previous</button><span class="cap" aria-live="polite"></span><button class="next">Next</button></div></dialog>
<script src="script.js"></script></body></html>'''
(ROOT/"index.html").write_text(page, encoding="utf-8")
