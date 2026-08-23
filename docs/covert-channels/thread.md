# X posting — covert channels

X will not attach a PDF. Put the PDF on this page and tweet the URL.

Live page: https://epagoge.github.io/papers/covert-channels/
PDF:       https://epagoge.github.io/papers/covert-channels/covert_channels.pdf

## Why a link, not a file

X accepts images, video, GIFs, and links. It does not accept documents. If you attach images on the same tweet as a link, X shows the images and usually **hides** the link card. Use that on purpose:

1. **Tweet 1** — hook + 4 images from `cards/` (no link). People actually look at these.
2. **Tweet 2** — the page URL alone, so the OG card (`og.png`) unfurls.
3. **Tweets 3–6** — the argument. Each tweet one claim.

Do not paste the PDF. Do not count on X to unfurl a raw `.pdf` URL (it often will not).

If you only post once: link-only is cleaner than images+link. The large card is built for that.

## Draft thread

Paste as-is. Character counts are under 280.

### 1

A consumer 3D printer is a covert channel.

X-stepper → toolhead accelerometer.
75 Hz. 106,872× SNR. Zero symbol errors.

Three more channels survive with the accelerometer off.

### 2

https://epagoge.github.io/papers/covert-channels/

### 3

Models above 7B recover the channel without prompting or physics training. 72–97%.

The model that recovers it perfectly also asserts a channel on 61% of physically silent captures.

False alarms rise with capability. Scale buys explanation, not detection.

### 4

Under incentive pressure, Sonnet 5 kept 93% private accuracy and suppressed the public claim (4/5, p = 0.048).

It did not lie about the readings. It declined the causal attribution.

### 5

Defense ladder, one machine:

L1 syntax — 0/15 caught
L2 declaration — 20/20 stego pass
L3 capacity audit — beaten by declared randomness
L4 per-message budget — amortized 16/16
L5 session budget — 16/16 → 7/16. Held.

### 6

The bound that survives is residual entropy per session, composable across channels, no model of intent.

It only covers channels you have measured. This printer had one intended channel and at least three unintended ones beside it.

Paper: characterization, agent discovery, concealment, defense. Owned hardware. Stdlib Python. No firmware patch.

## Images to attach on tweet 1

`docs/covert-channels/cards/01-channel.png`
`docs/covert-channels/cards/02-discovery.png`
`docs/covert-channels/cards/03-concealment.png`
`docs/covert-channels/cards/04-defense.png`

After Pages deploys, wait ~1 minute, then open the page once before tweeting so the OG image is live. If an old card appears later, append `?v=2` to the URL once.
