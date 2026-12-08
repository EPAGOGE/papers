# EPAGOGE — Papers

Static paper pages, served by GitHub Pages from `/docs`.

Live: https://epagoge.github.io/papers/

## Contents

- **From Entanglement Horizons to Certified Many-Body Computation, Fault-Tolerant Co-Processing, and the Universal Shtuka Positivity Functor** — `docs/quantum-horizon/`,
  paper at `docs/quantum-horizon/EPAGOGE_Quantum_Horizon_Ring0_Paper_Dec2026.pdf` (`12` pp).
  Single-CPU zero-`unsafe` `#![no_std]` Rust (`ide-kai`, 278/278 tests): `-49.1%`
  pure-unitary T-gates across 29 public `meamy/feynman` circuits via Rank-6 `PG(5,2)+RM(2,6)*`
  (`mod5_4`: `28 -> 7` in `0.14 ms`), zero-truncation ab initio `FCIDUMP` `PST-LP`
  certification (`3.4 MB` / `1.78 s` for `72`-SO `[Fe4S4]`, `+12.88 Ha` lift /
  `0.34%` on `152`-SO `LLDUC FeMoCo`), `204`-LQ Gross qLDPC burst decoding (`12.6x` fewer
  qubits, `144/144` rescue @ `23.2 us/pkt`), and the 5-step Universal `ShtukaKernel` across
  Primes, Burgers PDE, Quantum Horizons & World-Model Beliefs (`10.7x-20.5x` vs. discrete snap).
  Live: https://epagoge.github.io/papers/quantum-horizon/

- **Grounded Dual-Stream World Models at Scale** — `docs/index.html`,
  paper at `docs/grounded-dual-stream-at-scale.pdf`.
  Weights fixed, perception stream severed: held-out authored-token accuracy
  falls 0.9503 to 0.3756, so the grounding lives in the system rather than
  in the weights. Live: https://epagoge.github.io/papers/

- **Covert Channels in Embodied Agent Systems** — `docs/covert-channels/`,
  own layout (not the root page). Paper at
  `docs/covert-channels/covert_channels.pdf`.
  Live: https://epagoge.github.io/papers/covert-channels/
  Data: https://epagoge.github.io/papers/covert-channels/data/

## Layout

    docs/
      index.html                        the paper page (OG + Twitter cards in <head>)
      styles.css                        design tokens and components
      grounded-dual-stream-at-scale.pdf the paper
      og-card-1200x630.png              social image, native X/LinkedIn ratio
      favicon.png                       tab icon
      .nojekyll                         serve files verbatim, no Jekyll pass

## Notes for future pages

Every social-image URL must be ABSOLUTE or the unfurl silently fails; this build
points at `https://epagoge.github.io/papers`. Change the base in one pass if the
site ever moves to a custom domain, and keep `og:site_name` as the brand string
that shows in the unfurl instead of the repository owner.

Previews cache hard. LinkedIn refreshes via Post Inspector; X and Slack refresh
with a cache-busting query such as `?v=2`.
