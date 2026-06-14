# Physics from the Ground Up

A static, intuition-first physics site, built in the same architecture as the
TMUA site: plain HTML + one shared stylesheet, mathematics rendered in-browser
by KaTeX (cdnjs CDN). No build step or server needed to deploy.

## Pages
- index.html            — home, philosophy, the symmetry-generates-dynamics through-line
- mechanics.html        — Topic 1: phase space, state, Newton-Lorentz
- lagrangian.html       — Topic 2: least action, Noether, Legendre, Hamilton's equations
- electromagnetism.html — Topic 3: potentials, gauge invariance, local symmetry as origin of force
- relativity.html       — Topic 4: spacetime, invariant interval, E=mc^2 as geometry
- quantum.html          — Topic 5: states as vectors, operators, Schrodinger, Aharonov-Bohm
- thermodynamics.html   — Topic 6: the four laws, heat engines, Carnot limit (classical/macroscopic)
- statmech.html         — Topic 7: entropy as counting, Boltzmann, temperature, irreversibility
- econophysics.html     — Topic 8: conserved wealth, Boltzmann-Gibbs, Brownian motion, Black-Scholes
- roadmap.html          — the condensed self-study reading list
- img/                  — 16 themed SVG diagrams (regenerate with make_diagrams.py)
- styles.css

## Deploying (free)
Vercel: drag the CONTENTS of this folder into a new project (or Vercel Drop on an
existing one). GitHub Pages / Netlify also work — index.html must sit at the root.

## Editing
Page content lives between the <main> tags of each file in dist/, or edit the
source bodies in bodies/ and rerun build.py to regenerate. Maths is LaTeX:
inline \( ... \), display \[ ... \] or $$ ... $$.

## Provenance
Content is distilled from the author's own study notes and past discussions,
following Susskind's Theoretical Minimum, Griffiths, and Landau & Lifshitz.
These are personal study notes, not a textbook.
