# EPAGOGE — Papers

Static paper pages, served by GitHub Pages from `/docs`.

Live: https://epagoge.github.io/papers/

## Contents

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
