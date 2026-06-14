#!/usr/bin/env python3
import os

PAGES = [
    ("index.html",          None, "Home",                       "Physics from the Ground Up — An Intuition-First Tour"),
    ("mechanics.html",      "1",  "Classical Mechanics",        "Classical Mechanics"),
    ("lagrangian.html",     "2",  "Lagrangian &amp; Hamiltonian","The Lagrangian and Hamiltonian"),
    ("electromagnetism.html","3", "Electromagnetism &amp; Gauge","Electromagnetism and Gauge Invariance"),
    ("relativity.html",     "4",  "Special Relativity",         "Special Relativity"),
    ("quantum.html",        "5",  "Quantum Mechanics",          "Quantum Mechanics"),
    ("thermodynamics.html", "6",  "Thermodynamics",             "Thermodynamics"),
    ("statmech.html",       "7",  "Statistical Mechanics",      "Statistical Mechanics"),
    ("econophysics.html",   "8",  "Econophysics",               "Econophysics"),
    ("roadmap.html",        None, "Self-Study Roadmap",         "A Self-Study Roadmap"),
]

HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="An intuition-first tour through physics: classical mechanics, the Lagrangian and Hamiltonian, gauge invariance, relativity, quantum mechanics, statistical mechanics and econophysics — the why before the equations.">
<link rel="stylesheet" href="styles.css">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/katex.min.css">
<script defer src="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/katex.min.js"></script>
<script defer src="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/contrib/auto-render.min.js"></script>
<script>
document.addEventListener("DOMContentLoaded", function() {{
  if (window.renderMathInElement) {{
    renderMathInElement(document.body, {{
      delimiters: [
        {{left: "$$", right: "$$", display: true}},
        {{left: "\\\\[", right: "\\\\]", display: true}},
        {{left: "\\\\(", right: "\\\\)", display: false}}
      ],
      throwOnError: false
    }});
  }}
}});
function toggleNav() {{ document.getElementById("sidenav").classList.toggle("open"); }}
</script>
</head>
<body>
<div class="shell">
<aside class="sidebar">
  <a class="brand" href="index.html">
    <span class="t1">Physics from<br>the Ground Up</span>
    <span class="t2">Intuition first · the why before the equations</span>
  </a>
  <button class="menu-toggle" onclick="toggleNav()" aria-expanded="false" aria-controls="sidenav">Topic menu ▾</button>
  <div id="sidenav">
  <hr>
  <p class="menu-label">Topics</p>
  <ul class="nav">
{nav}
  </ul>
  <hr>
  <ul class="nav">
    <li><a href="roadmap.html"{rm_active}><span class="n">▸</span> Self-Study Roadmap</a></li>
  </ul>
  </div>
</aside>
<main>
"""

FOOT = """
<footer><div class="inner">
<p><em>Physics from the Ground Up</em> — a personal set of intuition-first notes, written while working through Susskind's <em>Theoretical Minimum</em>, Griffiths, Landau &amp; Lifshitz and others. These are study notes, not a textbook; corrections and rabbit-holes welcome.</p>
</div></footer>
</main>
</div>
</body>
</html>
"""

def navhtml(current):
    rows = []
    for f, n, t, _ in PAGES:
        if n is None: continue
        cls = ' class="active"' if f == current else ""
        rows.append(f'    <li><a href="{f}"{cls}><span class="n">{n}</span> {t}</a></li>')
    return "\n".join(rows)

os.makedirs("dist", exist_ok=True)
for f, n, t, title in PAGES:
    with open(os.path.join("bodies", f)) as fh:
        body = fh.read()
    rm = ' class="active"' if f == "roadmap.html" else ""
    html = HEAD.format(title=title, nav=navhtml(f), rm_active=rm) + body + FOOT
    with open(os.path.join("dist", f), "w") as out:
        out.write(html)
    print("built", f)
