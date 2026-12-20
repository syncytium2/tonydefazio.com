# Deployed

| | |
|---|---|
| **Worker** | `tonydefazio-com` |
| **Version ID** | `b230a0ee-26c0-4cce-bbe0-d5a4126a271a` |
| **Deployed** | 2026-12-19 |
| **Site version** | 1.21.2 |
| **Commit** | see `git log` for the commit this file lands in |
| **Account** | tony.defazio@gmail.com (`9915fb1a39095fa035bccfd49c9434d7`) |

## 1.7.0 — 2026-09-09 — the CV, with fifteen students taken out of it

Version ID `c0187e47-8151-43dc-bd66-9afdade72516`. Two assets uploaded: `/index.html` and
`/cv.pdf`. **`site/` now holds a binary**, which it never has before.

The masthead gained **CV (PDF)** → `/cv.pdf`, beside GitHub / ORCID / Publications.

**What is served is not the CV Tony sends people.** The file td-resume produced named 7
graduate mentees, 6 undergraduates and 2 dissertation-committee students, most from
2009-2011. `robots.txt` invites every crawler, so publishing it as-is would have made former
students searchable against a document they never agreed to appear in — and one carried a
health-adjacent internship detail. Each block is now a count and its institutions, and the
page-1 header says so and gives `tony@tonydefazio.com` for the real one. Built by
`tools/make_public_cv.py`; see README §3 for what the link asserts.

**⚠ THIS FILE WILL GO STALE AND NOTHING HERE WILL NOTICE.** The four corrections in the
private CV (degree fields, PhD advisor, a duplicated chapter, the Physiol 578 lecture count)
live in Symplectic Elements records, not in the document. The next CV generated from Elements
has all four defects back and disagrees with the published copy on a date nobody picks. The
durable fix is in Elements. Whoever replaces `site/cv.pdf` must re-run `make_public_cv.py`,
which fails loudly rather than quietly publishing a name.

### Verified at the edge, 2026-09-09

- `/cv.pdf` 200, `content-type: application/pdf`, **byte-identical to `site/cv.pdf`**
- **Zero of the fifteen student names** in the PDF text pulled back off the live URL — checked
  against the served file, not the local one
- The `Full CV on request — tony@tonydefazio.com` header line is present in the live file
- `/`, `/robots.txt`, `/sitemap.xml`, `/thanks`, `/cv.pdf` all byte-identical to source
- masthead reads 1.7.0; 0 matches for `beacon.min.js`; 0 external subresources

> **`/index.html` 307s to `/`, exactly as `/thanks.html` 307s to `/thanks`.** Byte-comparing
> the served page needs `curl -sL` or the check reports DIFFERS against a redirect body. This
> bit during the 1.7.0 edge checks and looked briefly like a host-injection failure. It is the
> assets Worker's default `auto-trailing-slash`, not a fault.

## Live

- https://tonydefazio.com — **apex, custom domain**
- https://www.tonydefazio.com — custom domain, same page. **Took roughly an hour** to go
  from `wrangler deploy` to serving 200; the apex was live within seconds. A first
  custom-domain claim provisions its cert asynchronously, so a 000 on www right after a
  deploy is expected, not a failure. Confirmed byte-identical to the apex, with the
  canonical tag on both pointing at the bare apex.
- https://tonydefazio-com.tonydefazio.workers.dev — workers.dev

## Verified at the edge on deploy day

- `/` 200, `<title>` and `rel="canonical"` correct, canonical points at the bare apex
- `/robots.txt` 200 and **byte-identical to `site/robots.txt`** — ours is served, not a
  host-injected copy. (This is the failure bugarach hit; worth re-checking after any
  Cloudflare zone-setting change.)
- `/sitemap.xml` 200
- **No Cloudflare beacon injected** — 0 matches for `beacon.min.js` in the served HTML, so
  the page's privacy claim is true as served, not just as authored. Since the contact form
  landed, that claim is "no fonts, no JavaScript, no cookies, no analytics; exactly one
  network request, and only if you send the form" — the beacon check is what keeps the
  *first* half honest.
- All five subdomains still 200 — `custom_domain` routes claim only the exact hostname,
  so lookedright / kernel / nopeak / bugarach / murderboard were untouched.

## Masthead provenance strip

Since **1.1.0** the masthead carries `Born / Version / Version date` directly above the
wordmark. `Born` is the first deploy (2026-08-25) and does not change; the other two track
`package.json` and the deploy date. **They are hand-written in `site/index.html`** — there is
no build step to interpolate them, so bumping the version means editing both the JSON and
the `.meta` block, and the `<time datetime>` attributes alongside the visible text.

**The one-row wordmark ended at 1.5.0, and the warning that used to live here is why.**
Until then it was sized to sit on one row at every viewport: `min(2.7rem, (content width)/21)`
with `white-space: nowrap`, the 21 being the string's measured width in ems (18.09 at weight
800 in SF Pro) plus ~16% slack for wider non-Apple sans fallbacks — with a note that editing
the text invalidates the constant, because `body` sets `overflow-x: hidden` and a long string
is therefore **clipped rather than scrolled, and looks deliberate.**

That is exactly what happened. 1.5.0's wordmark is 61 characters ~ 27em against the old 38 ~
18.1em, and measured in Chromium it overflowed at 360, 414, 768, 1024 and 1440 — every
viewport, by 100–260px. Holding one row would have meant a **10px** headline at 360px.

So it wraps now: `clamp(1.5rem, 5vw, 2.4rem)` with `text-wrap: balance` and no `nowrap`. Two
rows on a desktop, three at 360px, nothing clipped. **The rule survives in its new form** — if
the wordmark text changes again, re-measure in a browser rather than trusting either constant.

## Card copy

**1.2.0 cut each card to a single sentence** and removed the licence chips. What the cards
say is paraphrase, not quotation — checked against the five live sites, four on 2026-08-26 and
lookedright on 2026-08-31, none of the card sentences appears verbatim on the site it
describes; only the short chips do.
See README § *Keeping it honest* for which claims survive and which were retired.

The page now names **no licence anywhere**. The footer defers to the repositories, which is
deliberate: a licence can change upstream without this page becoming wrong.

## Graphical abstracts

**1.4.0 inlined a figure into each of the four cards**, and the fifth arrived with the
It Looked Right card on 2026-08-28. They are inline `<svg>` carrying
geometry only; every stroke and fill comes from the `graphical abstracts` block in the page
stylesheet, via `currentColor` and each card's `--c`. That is what gives five accent
colours from one copy of each figure — and it is why the SVGs are useless to look at
outside the page. *(It also gave both themes until 2026-09-04, when dark mode was removed;
see §1.6.1.)*

Source, generator and a viewer live in `~/Dropbox/darkroom/tonydefazio/figures/`, not in
this repo. `make_figures.py` regenerates them; `FIGURES.html` displays them with captions.
**The figures here are hand-inlined** — editing them means regenerating there and pasting
back, and `figures/HOW-TO-VIEW.md` records why.

The AP panel was redrawn in 1.5.1. Two defects, one visual and one real: the spikes had a
fast upstroke and a long ski-slope repolarisation, nothing like the published record; and the
AHP, at `AHP_TD = 4.0 ms`, took **10.56 ms to recover inside an 8 ms panel**, so it never came
back and the trace simply ended below rest. The AHP onset is now raised to a power (`AHP_P`)
so it no longer bites the peak, and `PEAK_MV` / `AHP_AMP` were re-solved so the measured peak
(+35.8 mV) and trough (−72.7 mV) are held **exactly** — both numbers are unchanged from 1.4.0.
Recovery is 5.1 ms. Sampling density was picked by measurement: at 0.040 ms the drawn peak sits
0.028 px below the true one against a 1.5 px stroke, where the first attempt used 0.012 ms and
spent 4 KB of path on 0.027 px nobody can see.

The data in three of the five is **computed but simulated**. Nothing on this page comes from
a real recording, deliberately, since the page is public. The other two (murderboard, It
Looked Right) are process diagrams, not data.

Two decisions that must not be quietly reverted, both taken 2026-08-26:

- **Nothing marks the coordinated events** in the bugarach figure. Vertical bands (`.ev`)
  and recoloured ticks (`.tk.hi`) both existed and were both removed. The events are found
  by eye and by the rate trace, or the figure colours in the answer the detector is meant
  to earn. Neither rule remains in the stylesheet.
- **The kernel panel draws real action potentials** — peak +36 mV, half-width 0.42 ms, AHP
  trough −73 mV. **The 8 ms expanded time base was retired in 1.5.1, deliberately and at
  Tony's call**, in favour of the 40 ms base the 1996 paper's Fig. A2 uses. The old rule read
  "the waveform shows what a spike is, not its scale against the trace"; the new one gives up
  morphology on purpose — at 40 ms the half-width is 0.8 px, so the panel shows *that* it
  spiked, which is what the convolution is over. **What survives unchanged is the requirement
  that the `aria-label` state the base**, and it does: "on a 40 ms base". If the figure changes
  again, keep that.

Page weight went 20 KB → 42 KB (13.4 KB gzipped on the wire). Still no fonts, no scripts,
no cookies, and no network request unless the form is sent.

## Contact form

Verified end to end on **2026-08-25**: submitted from a real browser against the live page,
reached `/thanks`, and **the message arrived in the inbox**. The shared Web3Forms key
(`b8c22a4e-…`, also used by `no_peak`) delivers correctly. See README § *The contact form*
for how to re-test — and for why `curl` cannot.

## 1.5.0 — the counting fixes

**Deployed 2026-08-31.** No new card; this is the commit that made the page agree with the
shelf it already had. The fifth destination landed 2026-08-28 and fixed three counting sites;
this one fixed the rest, including the wordmark, which was the largest text on the page and
said "Three instruments and one murderboard" above five cards for three days.

Re-verified at the edge on deploy day: apex and www **200 and byte-identical to `site/`**,
`robots.txt` byte-identical, `/sitemap.xml` and `/thanks` 200, **0 matches for
`beacon.min.js`**, five `<a class="card">` served, JSON-LD parses with `subjectOf` of five,
canonical on the bare apex, masthead reading 1.5.0.

**One claim was false, not stale**, and is worth remembering as a category: "each repository
carries an instruction file written for an agent" held for four repositories and not the
fifth (`short-course` has `.claude/` and a HANDOFF.md, no CLAUDE.md or AGENTS.md). Adding a
destination can falsify a sentence that names no number at all — counting the cards is not
enough to find everything a new card breaks.

**`19 worked failures` is the one unverified number on the page.** See README §3. It was
deployed as-is rather than quietly dropped, because an unverified claim that is recorded as
unverified is a different thing from one that looks checked.

## 1.6.0 — the sixth destination

**Deployed 2026-09-04**, version ID `11997c97-b38f-49fd-8d81-a0d70bc3e88a`. Two files
changed at the edge (`index.html`, `thanks.html`); `robots.txt` and `sitemap.xml` were
already current.

**What 1.6.0 is.** A sixth destination, `draughtsman` — readable architecture diagrams for
PyTorch models — placed first on the shelf and carrying the `NEW` star, which it takes from
It Looked Right on the honest grounds that it is newer (first commit 2026-09-01 against
2026-08-28). It linked to `github.com/syncytium2/draughtsman` at first, because
`draughtsman.tonydefazio.com` served over HTTP with no certificate. **Resolved 2026-09-04
and the card now points at the site.** GitHub had never *requested* the certificate — the
domain was set by committing a `CNAME` file rather than through the Pages API, so
`https_certificate` read `state: None`, not `in_progress` and not an error, for about ten
hours. Re-setting the custom domain through the API fired the request and it issued within
seconds:

```bash
gh api -X PUT repos/<owner>/<repo>/pages -f cname=''
gh api -X PUT repos/<owner>/<repo>/pages -f cname='<host>'
```

**That distinction is the useful part**: `state: None` means never asked, and waiting longer
would never have fixed it. `in_progress` is the one you wait on.

**Also in 1.6.0: a `Born` stamp on every card**, being that repository's first commit,
emitted as `<time datetime=…>`. Born only — no version, no revised date. Both of those move
on every upstream commit and this page has no build step, so a copy of either becomes a
second source that rots silently. Born cannot move. The estate runs two conventions and
this page follows the first: `Born` means repo birth (colonel_kernel, no_peak), `First
published` means page birth (bugarach, short-course). See README §3, including the trap
that three of six destinations are client-side apps whose stamps are invisible to `curl`.

**The recount §4 warns about was run and found four more.** Two README sentences, two
`thanks.html` comments. One went *false* rather than stale: the no-external-requests
posture, which draughtsman's page does not hold — it requests a webfont from
`fonts.googleapis.com`. Narrowed rather than widened; nothing shipped was ever wrong.

**The card's figure is draughtsman's own output, as of 2026-09-04.** It was a schematic, on
the measurement that all ten figures rendered detail type between 1.6px and 3.6px at 420×104
against a screen floor near 8px. Tony's condition for revisiting was stated in advance —
*once draughtsman has an icon mode that drops text rather than shipping it as grey noise* —
and it was met the same day. `render --icon 420x104` on `examples/gallery/lenet` fits at
0.86x and carries no text at all. **The condition was written down before it was met, which
is why the swap took one measurement rather than an argument.**

bugarach's card took the same treatment from `examples/tube` — the model bugarach actually
runs, vendored from draughtsman — on 2026-09-04, as an **editorial** change rather than a
repair. **It was reverted on 2026-10-15 at Tony's call**: the card shows the raster again,
which illustrates the card's sentence where the model mark did not. The tube mark is still in
the darkroom as `ds-b.svg`, so either direction is a one-block swap.

**The marks' stage fills are restatable.** draughtsman emits `var(--ds-fill-<kind>, <hex>)`.
This page restated the nine kinds for dark mode; since 1.6.1 there is no dark mode and the
hex fallback is what renders. The mechanism is worth keeping in mind rather than deleting:
it is how a host supplies its own ground. Its rule
is *hue is the family, value is the kind* — the three convolutional kinds must stay apart by
value so a figure survives a greyscale print. Verified here rather than assumed: within-family
separation is preserved and mostly improved (kernel|conv 1.083:1 → 1.139:1, conv|stack 1.114 →
1.194), and all three greens stay green-dominant. **Do not flatten these to `currentColor`** to
make them match the card accent; that discards a tested property.

## Verified at the edge on 2026-09-04

- `index.html`, `robots.txt`, `sitemap.xml` **byte-identical** to `site/`.
- **`thanks.html` needs a followed redirect, and this is not a fault.** `/thanks.html`
  returns **307 → `/thanks`**; the Workers assets runtime drops the `.html` extension.
  A plain `diff <(curl -s …/thanks.html) site/thanks.html` therefore compares against an
  empty body and reports DIFFERS. With `curl -sL` it is byte-identical. **Use `-L` for that
  one file** — this cost a few minutes on deploy day and would read as a broken page to
  anyone who did not.
- **No analytics as served**: zero `beacon.min.js`, and — checked properly this time — no
  external `<script>`, `<img>` or stylesheet, and no webfont reference. The page's one
  `<script>` is `type="application/ld+json"`, which is data, not executable JavaScript, so
  the colophon's "runs no JavaScript" holds as served. Counting *anchor hrefs* to other
  sites is the wrong check and reports 21; those are links, not loads.
- Six `<a class="card">` served, six `Born` stamps, two draughtsman model marks, version
  strip reads 1.6.0, `HTTP/2 200`.
- The deploy gate held: `github.com/syncytium2/draughtsman` returned 200 to an anonymous
  request immediately before upload.

## 1.6.1 — light only

**Deployed 2026-09-04.** Removed the `prefers-color-scheme: dark` palette and the
`[data-theme="dark"]` override from both pages, and declared `color-scheme: light` on
`:root`.

**Why: most of the figures were wrong on a dark ground, and that is not a palette problem.**
They are drawn as plates on paper. `no_peak`'s pulse bands are pale blue highlights behind a
trace; inverted they read as heavy navy slabs that look like the data. Both draughtsman model
marks went muddy — their stage fills were restated dark and still sat too close to the card.
Supporting a second ground meant every figure had to work twice, and half did not.

**A defect the removal exposed.** With the dark block gone, `form.contact button` was still
governed by `:root:not([data-theme="light"]) form.contact button { color: #1B1719 }`, which
matches when no `data-theme` is set — i.e. always — and outranks a plain `form.contact
button` on specificity. The Send button would have rendered dark text on the dark red button.
Both `[data-theme]` rules are gone and the colour is stated once. **A conditional rule whose
condition can never be false is not a conditional rule**, and deleting the branch that made
it look conditional is what surfaced it.

Verified after: page renders identically under `prefers-color-scheme: dark`, all six accents
resolve, Send is `#fff` on `#8A1C2B` in both OS settings.

## A comment quoting the old byline, and a report that was not caused by it

**Deployed 2026-09-10**, version ID `957f99da-8676-4013-b7e2-e70a55b64423`. One file
uploaded: `/index.html`. No rendered output changed — the edit is to a CSS comment above
`.whois` that quoted the superseded byline, `Neuroendocrinology & calcium imaging`,
verbatim. Comments in `site/index.html` ship, because there is no build step and
`wrangler deploy` uploads the file as committed. Removing the quotation is mild
housekeeping and stands on its own.

**The reason recorded here at first was wrong, and the correction is the point.** A
reviewer had reported three defects on the live site — the old byline, the draughtsman
card linking to GitHub, and draughtsman missing from the footer's "The sites". All three
were false against the live page. This entry originally claimed the reviewer had found the
string by reading the delivered source, and that the comment was therefore a live false
claim. That was a guess presented as a cause. The reviewer never saw the source; they were
working from extracted rendered text, where a CSS comment is invisible. And the comment
could not have produced the other two findings at all.

**The actual cause was a stale cached fetch.** The reviewer was served a copy of the page
predating `f2ed3b1`, stamped `Version 1.6.0 · 2026-09-04`. That build is internally
consistent with everything they reported: the old byline rendered in the markup, the
draughtsman card's href resolving to `github.com/syncytium2/draughtsman`, a five-item
footer with draughtsman absent, and prose reading "all five sites". `19c28a3` changed the
href, the footer and the count together; `f2ed3b1` had changed the byline just before it.
One stale build explains all three findings. The comment explains none of them.

**The version stamp is a weaker check than it looks.** `Version` and `Version date` do not
move per commit — `1.6.0 · 2026-09-04` covers the broken build *and* the repaired one, so
the stamp cannot distinguish them. It would have caught this particular case only because
the stale copy was five days and one minor version behind. For site-state claims, fetch
with `curl` and diff against `site/index.html`; treat the stamp as a coarse smoke test, not
proof.

Verified after: `curl https://tonydefazio.com/` contains zero occurrences of the old
string, the `.whois` byline renders unchanged, and `draughtsman.tonydefazio.com` still
appears three times — the card link, the footer's "The sites" entry, and the `WebSite`
schema block.

## 1.7.1 — 2026-09-11 — neurophysiologist

Version ID `d16ecbe6-a0c7-4419-8575-8208cc0b5dfc`. One asset uploaded: `/index.html`.

The byline read "Neuroendocrinologist by training". Tony is a neurophysiologist and said so, so it
now reads **"Neurophysiologist by training"**. `knowsAbout` in the JSON-LD gains `Neurophysiology`;
`Neuroendocrinology` stays in that list as a topic, not a title — the hormone-pulse tools are real
work in it. Masthead and `package.json` move to 1.7.1, dated 2026-09-11.

**The table above had been stale since 2026-09-10.** That day's comment-only deploy (`957f99da`,
below) was recorded in its own section but never reached this file's header, which went on
naming 1.7.0's `c0187e47`. Corrected here.

Verified after: apex and `www` both byte-identical to `site/index.html`; the byline, version and
date render as committed; no identity-sense "Neuroendocrinologist" remains on the page.

## 1.8.0 — 2026-09-23 — gaba_excites, the seventh card

Version ID `cee1d4c0-6759-48f4-b4e7-cd6c33334054`. One asset uploaded: `/index.html`.

A card for `gaba.tonydefazio.com`, first on the shelf, in `--c-gaba` `#B5461A`. The NEW
sticker moves to it from draughtsman. Its figure is gaba_excites' own simulation (README §3):
one 600 pA step, the same GABA in each panel, E_GABA at −80 / −60 / −35 mV, firing 0 / 0 / 4.
The footer, JSON-LD `subjectOf`, meta descriptions and deck gain it; "six" becomes "seven"
wherever the page counts. Masthead and `package.json` move to 1.8.0, dated 2026-09-23.

Verified after, by `curl` with a cache-busting query: `/`, `/robots.txt`, `/sitemap.xml`,
`/thanks`, `/cv.pdf` byte-identical to `site/`; `www` byte-identical to `site/index.html`;
seven `class="card"` served; masthead 1.8.0; 0 matches for `beacon.min.js`.

## 1.9.0 — 2026-09-25 — ml2dl, the eighth card

Version ID `00d2ee03-37e6-49bc-b164-3587fa0d1489`, deployed by Tony from the `ml2dl-card`
worktree (the session's own `npm run deploy` was refused by its permission check).

A card for `ml2dl.tonydefazio.com`, first on the shelf, in `--c-ml2dl` `#A3246A`, carrying a
`development preview` chip because the site says it is one. The NEW sticker moves to it from
gaba_excites. Its figure is ml2dl's own XOR lesson (README §3): best single line 75%, two ReLU
hidden units 100%. **ml2dl's repository is private**, so it has no source link and the common
thread now reads "Seven of the eight repositories are public". "Seven" becomes "eight" wherever
the page counts. Masthead and `package.json` move to 1.9.0, dated 2026-09-25.

Verified after, by `curl` with a cache-busting query: `/`, `/robots.txt`, `/sitemap.xml`,
`/thanks`, `/cv.pdf` byte-identical to `site/`; `www` byte-identical to `site/index.html`;
eight `class="card"` served; masthead 1.9.0; 0 matches for `beacon.min.js`.

## 1.9.1 — 2026-10-13 — the CV rebuilt from the October source

Version ID `ff7d31ce-87e4-40db-a6e3-b650d3bf62c6`, deployed from the `cv-republish` worktree.
Two assets uploaded: `/index.html` and `/cv.pdf`.

`site/cv.pdf` is rebuilt by `tools/make_public_cv.py` from `td-resume/cv/defazio_cv_2026b.docx`
as it stood on 2026-10-12, on td-resume's handoff of 2026-09-18. The script itself did not
change: the Under Review strip that handoff first asked for was overtaken when the paper was
accepted, so the entry is published under *In Press*. README §3 lists what the new copy carries
that the 1.7.0 copy did not. 13 pages (`/Count` read from the file), 551,855 bytes, MD5
`8195c30d5e1b3dbd9589e0601171cde2`. Nothing on the page changed but the version strip.

Build output: positive control 15/15 names found in the unredacted source, 0/15 in the
published copy, co-author citations intact, header line present. The name grep over the
outgoing commit returned nothing, and the same pipe counted a word known to be in the diff.

Verified after, by `curl` with a cache-busting query: `/`, `/robots.txt`, `/sitemap.xml`,
`/thanks`, `/cv.pdf` byte-identical to `site/`; `www` byte-identical to `site/index.html`;
`/cv.pdf` 200, `application/pdf`. In the text pulled back off the live URL: 0 of 15 names, with
`DeFazio` found by the same matcher; the public-copy header line once; the In Press entry
present and no Under Review heading; all guarded co-author citations present. Eight
`class="card"` served; masthead 1.9.1; 0 matches for `beacon.min.js`.

## 1.10.0 — 2026-10-13 — a resume beside the CV

Version ID `30dc724c-1a26-441e-9ce6-2f14342155ba`, deployed from the `cv-republish` worktree.
Two assets uploaded: `/index.html` and `/resume.pdf`. `site/` now holds two binaries.

The masthead gained **Resume (PDF)** → `/resume.pdf`, ahead of CV (PDF). The file is td-resume's
technical variant, copied in as built and not generated here; README §3 has what the link
asserts. Tony approved the electrophysiology-led cut for the site the same day, after td-resume
and this session both raised the unpublished lab figures it carries. 2 pages, 99,735 bytes, MD5
`381384d6b11627cadaf95f84c24ce5a2`.

Verified after, by `curl` with a cache-busting query: `/`, `/robots.txt`, `/sitemap.xml`,
`/thanks`, `/cv.pdf`, `/resume.pdf` byte-identical to `site/`; `www` byte-identical to
`site/index.html`; `/resume.pdf` 200, `application/pdf`; eight `class="card"` served; masthead
1.10.0; 0 matches for `beacon.min.js`.

## 1.10.1 — 2026-10-13 — one prose width in the masthead

Version ID `b7dab007-f1e5-487d-a4a3-a04e88bb6765`, deployed from the `cv-republish` worktree.
One asset uploaded: `/index.html`.

Tony counted about five different column widths above the cards. The byline and the intro
paragraph each set a width in `ch` at a different font size, so they ended at different right
edges, and the fifth link added in 1.10.0 wrapped alone onto its own line. Both paragraphs now
use `--measure`, set in `rem` (34rem) and shared with the common-thread prose, and the identity
links sit in a row of their own beneath the byline. The headline keeps its balanced wrap, so
there are three right edges above the cards: the full rule, the headline and the prose. Looked
at in headless Chrome at 1100 px and 500 px before upload.

**The edge lagged after the 1.10.0 upload.** The first `curl` of `/` straight after that deploy
returned the 1.9.1 page while `/resume.pdf` was already served; repeat checks returned 1.10.0.
A DIFFERS in the first seconds after a deploy is worth one retry before it is believed.

Verified after, by `curl` with a cache-busting query: `/`, `/robots.txt`, `/sitemap.xml`,
`/thanks`, `/cv.pdf`, `/resume.pdf` byte-identical to `site/`; `www` byte-identical to
`site/index.html`; eight `class="card"` served; masthead 1.10.1; 0 matches for `beacon.min.js`.

## 1.10.2 — 2026-10-13 — the masthead on the cards' grid

Version ID `8348a1d8-4a13-44d6-83f9-8e61920fe7d6`, deployed from the `cv-republish` worktree.
One asset uploaded: `/index.html`.

1.10.1 was not enough: Tony looked at it in Chrome and it still read as sloppy, with three
right edges above the cards and the right half of the page empty beside the prose. The masthead
now sits on the same two-column grid as the cards (`--col-min`, `--col-gap`). The byline takes
the first column and the identity links the second, on a shared baseline. The intro is two
paragraphs, one per column, split where it turns from the instruments to the rest; its words
are unchanged. Below 1030 px, where the grid is one column, the byline and intro are capped at
`--measure` so the lines do not run the full width. The headline is untouched.

Looked at in headless Chrome at 1440, 1206, 1040, 1020 and 700 px before upload.

Verified after, by `curl` with a cache-busting query: `/`, `/robots.txt`, `/sitemap.xml`,
`/thanks`, `/cv.pdf`, `/resume.pdf` byte-identical to `site/`; `www` byte-identical to
`site/index.html`; eight `class="card"` served; masthead 1.10.2; 0 matches for `beacon.min.js`.

## 1.10.3 — 2026-10-14 — the lecture line corrected on the CV and the resume

Version ID `3133564b-caa9-4a02-99d3-7035e887be04`, deployed from the `teaching-line` worktree.
Three assets uploaded: `/index.html`, `/cv.pdf`, `/resume.pdf`.

On td-resume's request, which said Tony asked for it that day; Tony confirmed it on 2026-10-16.
Both documents had given 18 lectures for Physiol 578, which was Tony's total across three
courses. The CV now says 578 is a 42-lecture course taught by 10 faculty, 12 of the lectures his
in 2026-27, and gives 592 as 2 lectures and a student presentation; its footer is dated
`10/14/2026`. The resume carries the same figures and adds the team-taught Human Physiology and
Integrative Neuroscience. Source: td-resume `main`, commit `62b2871`.

`cv.pdf` rebuilt by `tools/make_public_cv.py`: positive control 15/15, published copy 0/15,
co-author citations intact, header line present. 13 pages, 551,765 bytes, MD5
`aef30e89772b887c8c8c095d73d516d9`. `resume.pdf` copied from td-resume's `out/technical.pdf`:
2 pages, 99,865 bytes, MD5 `2f57f1623d32c0883d06d1f99c9bb465`. Name grep over the outgoing
commit: nothing.

Verified after, on 2026-10-14, by `curl` with a cache-busting query: all six files
byte-identical to `site/`; `www` byte-identical to `site/index.html`; both PDFs 200,
`application/pdf`. In the text pulled back off the live URLs: 0 of 15 names in either, with the
control found; the 42-lecture line in both and no 18-lecture line in either; the CV's header
line once and its guarded citations all present. Eight `class="card"`; masthead 1.10.3.

The record itself was not committed that day; the permission check refused the command.

### Overwritten at the edge on 2026-10-15, and put right by 1.10.4

`wrangler deployments list` shows version `034ad65c-5fd7-47fe-8553-5a97eb1c6046`, created
2026-10-15T16:59Z, after this one. Checked on 2026-10-16, it serves:

- `/index.html` with the bugarach raster card from the `bugarach-raster` worktree, but stamped
  **`1.10.3` / `2026-10-13`**: a version number that described a different page, and a date
  older than this deploy;
- **the 1.9.1 `cv.pdf`** (MD5 `8195c30d…`, 551,855 bytes, footer `10/12/2026`) and **the 1.10.0
  `resume.pdf`** (MD5 `381384d6…`, 99,735 bytes) — both with the old 18-lecture line.

So the lecture correction above is **not live**, though nothing on the page says so. The
`bugarach-raster` branch (`0536561`, `8e6875a`) already sits on top of this commit and holds the
corrected PDFs; deploying it, or this branch, puts them back. Whoever does that: re-verify the
two PDFs by MD5 at the edge rather than trusting the masthead, which is exactly what failed here.

**Resolved 2026-10-16 by 1.10.4.** The overwriting deploy came from `bugarach-raster` before it
was rebased onto this commit (its tree then was `3f0742a`, cut from a `main` that did not have
`f033004`), so it was on a branch, just not one anyone kept: the rebase replaced it.

## 1.10.4 — 2026-10-16 — the bugarach raster, the corrected PDFs back, American spelling

Version ID `d15a1944-9497-4965-b356-faefeaab2ce3`, created 2026-10-16T17:30Z, deployed by Tony
with `npm run deploy` from the `bugarach-raster` worktree at `2365334`.

- **The bugarach card shows the raster/rate abstract again**, in place of draughtsman's `tube`
  mark, at Tony's call. `ga-bugarach.svg` from the darkroom, inlined unchanged; the other five
  data figures were confirmed byte-identical to their darkroom files first. README §3 has the
  editorial reasoning; the mark is kept in the darkroom as `ds-b.svg`.
- **The 1.10.3 `cv.pdf` and `resume.pdf` are live again**, undoing the 2026-10-15 overwrite.
- **American spelling:** analyze and license in visible text; recognizable (homepage and
  thanks page), recolored and depolarized in the stylesheet comments, which ship.
- **`tools/predeploy.py` now runs before every `npm run deploy`.** It writes the
  `package.json` version and today's date into the masthead, and refuses the upload unless that
  version is greater than the one live. Either half would have stopped the 2026-10-15 deploy.

Verified after, by `curl` with a cache-busting query: `/`, `/robots.txt`, `/sitemap.xml`,
`/thanks`, `/cv.pdf`, `/resume.pdf` byte-identical to `site/`; `www` byte-identical to
`site/index.html`; `cv.pdf` MD5 `aef30e89772b887c8c8c095d73d516d9` and `resume.pdf` MD5
`2f57f1623d32c0883d06d1f99c9bb465`, both `200 application/pdf`; eight `class="card"`; the
raster (`ga-b`) served; masthead 1.10.4 / 2026-10-16; 0 matches for `beacon.min.js`.
Checked independently by two sessions.

## 1.10.5 — 2026-10-19 — the public CV's links go to PubMed

Version ID `f0c9ef5f-35aa-465e-bbff-290bda7d4cd2`, deployed from the `cv-pubmed-links` worktree
through `tools/predeploy.py`, which stamped the masthead 1.10.5 / 2026-10-19 against a live
1.10.4. Two assets uploaded: `/index.html` and `/cv.pdf`.

On td-resume's request, which Tony confirmed in this session before the deploy. td-resume moved
every citation link in the private CV from Symplectic (behind a U-M login) to the paper on
PubMed, and dropped the link from talks and posters with no PubMed record (td-resume `fcae9af`).
`cv.pdf` rebuilt by `tools/make_public_cv.py`: positive control 15/15, published copy 0/15,
co-author citations intact, header line present. 13 pages, 442,828 bytes, MD5
`97593acfb3d6c5f66ca264abc38d4a13`, footer `10/19/2026`. Name grep over the outgoing commit:
nothing.

Verified after, by `curl` with a cache-busting query: all six files byte-identical to `site/`;
`www` byte-identical to `site/index.html`; `/cv.pdf` 200, `application/pdf`. In the live CV: 461
`/URI` annotations, every one to `pubmed.ncbi.nlm.nih.gov`, none to Symplectic; 0 of 15 names
with the `DeFazio` control found; the header line once; 3 of 3 guarded citations; the
42-lecture line still present. Eight `class="card"`; masthead 1.10.5; 0 matches for
`beacon.min.js`.

## 1.11.0 — 2026-10-20 — ionhomie, the ninth card

Version ID `2f5d491b-c046-46c0-b497-41e439c85e39`, deployed from the `ionhomie-card` worktree
through `tools/predeploy.py`, which stamped 1.11.0 / 2026-10-20 against a live 1.10.5. One asset
uploaded: `/index.html`.

Tony: "add ionhomie as a new tile", and "make sure it has a return tag". The card went out only
after ionhomie v0.1.4 (release commit `3a6f88b`) put "← tonydefazio.com" in the top bar of every
route; checked in its live bundle and in a screenshot of the live page first. The card is first
on the shelf and takes the NEW sticker from ml2dl; accent `#4A4FC0`; figure `ga-i`, ionhomie's
rundown computed by ionhomie (README §3). The sentences that counted the sites now name no
number. Figure drift check before upload: the three known rows and nothing new.

Verified after, by `curl` with a cache-busting query: all six files byte-identical to `site/`;
`www` byte-identical to `site/index.html`; nine `class="card"`, the first and the one with the
NEW sticker both ionhomie; `ga-i` present; masthead 1.11.0; 0 matches for `beacon.min.js`.

## 1.11.1 — 2026-10-21 — the ionhomie tile shows the living cell

Version ID `9b40a5eb-b7b3-4741-83c6-aab73e2ac738`, deployed from the `ionhomie-cell` worktree
through `tools/predeploy.py` (1.11.1 / 2026-10-21 against a live 1.11.0). One asset uploaded:
`/index.html`.

Tony rejected the 1.11.0 rundown graph ("we've got these beautiful animations and you pulled a
graph that half or more of our audience will ignore"), then a light restyle of the cell ("are
those the original colors?"). What shipped is ionhomie's home-page cell drawn through its own
stage code at ionhomie `5c225e6`: dark ground, its own ion colors and labels, a 12 s CSS loop
of the model's fluxes, a still frame under reduced motion. The page's first moving figure; still
no script. Its styles are scoped to `.ga-i`. Tony approved it from screenshots before upload.

Checked before upload in headless Chrome at 1206 and 500 px: the figure moves between frames,
does not under `--force-prefers-reduced-motion`, and no other card changes over time. Figure
drift check: the three known rows only.

Verified after, by `curl` with a cache-busting query: all six files byte-identical to `site/`;
`www` byte-identical to `site/index.html`; nine `class="card"`; `ga-i` at viewBox 420×210;
one `<script`, the JSON-LD block (`application/ld+json`, not executable, unchanged), so
no executable script; masthead 1.11.1; 0 matches for `beacon.min.js`.

## 1.11.2 — 2026-10-22 — the ionhomie tile's pump rocks instead of spinning

Version ID `5b8b20ed-7539-4dfd-a182-45f87a80e24e`, deployed from the `ionhomie-rocker` worktree
through `tools/predeploy.py` (1.11.2 / 2026-10-22 against a live 1.11.1). One asset uploaded:
`/index.html`.

ionhomie `3c25f02` (its ADR-0017) redrew the Na⁺/K⁺ pump as an alternating-access rocker with
an "ATP → ADP" flash; the rotor suggested ATP synthase. Only the pump changed in the tile. It
was staged and held until ionhomie's own site carried the rocker, so the tile never showed a
pump the site did not: ionhomie v0.1.6 (release commit `baeb981`, which contains `3c25f02`),
checked in its live bundle before this upload. Tony approved shipping once that was live.

Checked before upload in headless Chrome: the figure moves, holds still under
`--force-prefers-reduced-motion`, and no other card changes.

Verified after, by `curl` with a cache-busting query: all six files byte-identical to `site/`;
`www` byte-identical to `site/index.html`; nine `class="card"`; the `atp` label present; one
`<script`, the JSON-LD block; masthead 1.11.2; 0 matches for `beacon.min.js`. The figure drift
check run against the served page: the three known rows only.

## 1.21.2 — 2026-12-19 — two corrections in the public CV

Version ID `b230a0ee-26c0-4cce-bbe0-d5a4126a271a`, deployed from `main` through `tools/predeploy.py`
(1.21.2 against a live 1.21.1). Two assets uploaded: `/index.html` (the masthead stamp only) and
`/cv.pdf`. Tony approved both corrections on 2026-12-19: agent-directed work began in May 2026 (the
CV said April), and the award is the "Endowment for Basic Sciences Teaching Award" (the CV said
"Basic Science"). A text diff against the previous live copy shows those two lines and the footer
date, nothing else. 13 pages, 544,832 bytes, MD5 `db271b6aec7a9100dd6629b61e958ed3`.

`tools/make_public_cv.py`: positive control 15/15 names found in the unredacted source, 0/15 in the
published copy, co-author citations intact, header line present.

Verified after, by `curl` with a cache-busting query: `/`, `/robots.txt`, `/sitemap.xml`, `/thanks`,
`/cv.pdf` and `/resume.pdf` byte-identical to `site/` on the apex and on `www`; both corrected lines
read back off the live PDF.

## 1.21.1 — 2026-12-19 — two open-access papers on volatile metabolomics of melanoma

Version ID `29ccd19a-374e-498b-98bd-9fff4ae7e1fd`, deployed from `main` through `tools/predeploy.py`
(1.21.1 against a live 1.21.0). Three assets uploaded: `/index.html` (the masthead stamp only),
`/plosone-2010-melanoma-volatiles.pdf` and `/metabolomics-2013-melanoma-volatiles.pdf`. Tony asked
for it on 2026-12-19 ("do it"), so that a td-resume cover letter can link the papers themselves.
Nothing on the page links to them.

Both are the publishers' PDFs, unmodified, and both are Creative Commons Attribution:

- Abaffy T, Duncan R, Riemer DD, Tietje O, Elgart G, Milikowski C, DeFazio RA. *PLoS One*
  5(11):e13813, 2010. PMID 21079799, PMC2973952, DOI 10.1371/journal.pone.0013813. The paper's own
  copyright line: "an open-access article distributed under the terms of the Creative Commons
  Attribution License". From journals.plos.org. 12 pages, 957,838 bytes, MD5
  `e42da670a8c1c2d947aad1c401b6056c`.
- Abaffy T, Möller MG, Riemer DD, Milikowski C, DeFazio RA. *Metabolomics* 9(5):998–1008, 2013.
  PMID 24039618, PMC3769583, DOI 10.1007/s11306-013-0523-z. "© The Author(s) 2013 ... distributed
  under the terms of the Creative Commons Attribution License". From PubMed Central's open-access
  bucket (`PMC3769583.1.pdf`, `license_code` CC BY). 11 pages, 1,487,284 bytes, MD5
  `b1fa2b97c620a22a79690853c680e7a6`.

The licences were read from PubMed Central's records and from each PDF's own text on 2026-12-19.
The papers print their authors' affiliations and a corresponding author's address, as published.

Verified after, by `curl` with a cache-busting query: all eleven files byte-identical to `site/` on
the apex and on `www` (`/` for the page, `/thanks` for `thanks.html`); both new files 200 and
`application/pdf`, page-one titles read back off the live address; Version 1.21.1; 0 matches for
`beacon.min.js`.

## 1.21.0 — 2026-12-18 — nwb-roundtrip joins Tools in Icons and List

Version ID `0c646da1-38a5-4d50-af36-739fa4c88282`, deployed from `main` through `tools/predeploy.py`
(1.21.0 against a live 1.20.0). One asset uploaded: `/index.html`. Tony asked for it on the day the
page went live at its estate address ("yes, deploy the icon and add it to tonydefazio.com").

nwb-roundtrip (`nwb-roundtrip.tonydefazio.com`, patch-clamp recordings to NWB and back, byte for
byte) joins Tools in Icons and List, after fireflies, with its own favicon (an ouroboros) copied
inline. It has no card. Its repository is public.

Looked at before the upload, in a headless browser from `file://`: the icon in Icons and the row in
List, no console error.

Verified after, by `curl` with a cache-busting query: all nine files byte-identical to `site/`
(`/` for the page, `/thanks` for `thanks.html`); `www` byte-identical; fourteen `class="card`;
one `<script`, the JSON-LD block; Version 1.21.0; 0 matches for `beacon.min.js`; 93
`target="_blank" rel="noopener"`; nwb-roundtrip linked twice (icon and list);
`nwb-roundtrip.tonydefazio.com` answers 200 and serves its page byte for byte (that site's own deploy
check, made through Cloudflare's resolver: the deploying computer's DNS cache still held the new
name as missing).

## 1.20.0 — 2026-12-14 — cerebro and fireflies get cards in Tools

Version ID `57cc935f-66ef-4513-aa6a-bc307b6ff853`, deployed from `main` through `tools/predeploy.py`
(1.20.0 against a live 1.19.2) after pull request #9 was merged. One asset uploaded: `/index.html`.
Tony asked for it on 2026-12-14 ("add fireflies and cerebro to the main website", then "merge and
deploy").

cerebro, in Icons and List since 1.19.0, gets a card in Tools. fireflies (`fireflies.tonydefazio.com`,
live since 2026-12-13) joins with a card, an `ff` monogram in Icons and List, and entries in the
footer and the JSON-LD. Both figures are drawn in this repository from simulated data by
`tools/make_cerebro_figure.py` and `tools/make_fireflies_figure.py`.

Verified after, by `curl` with a cache-busting query: every file in `site/` byte-identical to the
edge (`/` for the page, `/thanks` for `thanks.html`); `www` byte-identical; fourteen `class="card`;
one `<script`, the JSON-LD block; Version 1.20.0, dated 2026-12-14; 0 matches for `beacon.min.js`;
91 `target="_blank" rel="noopener"`; cerebro and fireflies each linked five times (card, icon,
list, footer, JSON-LD); both subdomains answer 200.

## 1.19.2 — 2026-12-12 — the public CV and resume rebuilt in Arial and Helvetica

Version ID `8e4cd292-d4ca-4343-9a11-0d3e630b0209`, deployed from `main` at 14:19 (Cloudflare
19:19:26 UTC), six minutes after 1.19.1. Assets changed: `/index.html`, `/cv.pdf` and
`/resume.pdf`.

The CV is the 1.19.1 text again, now set in Arial and Helvetica: LibreOffice 26.8 headless had not
seen the system fonts, and copying Arial and Helvetica into its profile's `user/fonts` fixed it.
CV MD5 `b52408df9bd4dacab31ad22c2b584d00`. The resume is the technical variant rebuilt from
td-resume branch `mni`: the 2026 paper as published, and the Igor suite as 2000-2024 with no line
count. Resume MD5 `af8efda4b736da148783fd43403c0cd9`. README §3 has both builds.

Verified after, by the session that deployed it: checked at the edge (commit `5aa2449`).

## 1.19.1 — 2026-12-12 — the public CV rebuilt with the 2026 paper as published

Version ID `b1e9246d-b64e-439a-8f67-7ed420232f88`, deployed from `main` at 14:13 (Cloudflare
19:13:46 UTC). Assets changed: `/index.html` and `/cv.pdf`.

The public CV rebuilt from td-resume `cv/defazio_cv_2026b.docx` of 2026-12-12: the 2026 paper is
in the journal list rather than In Press, and the Responsible Conduct of Research entry reads
2012-2015. This build was set in Liberation Sans, not Arial, because LibreOffice could not reach
the system fonts. 1.19.2 replaced it six minutes later. CV MD5
`8d439e46960ba064d35016f9262f4204`.

Verified after, by the session that deployed it: the served CV's MD5 matched, and 0 of the 15
redacted names were found in it (commit `3649e7a`).

**Added 2026-12-14, after the fact.** Neither deploy was written up here when it happened. Version
IDs and times come from `npx wrangler deployments list`. Each one is matched to its release
because it landed seconds before the commit that recorded it: 14:13:46 against 14:14:03, and
14:19:26 against 14:19:42. The changed assets are the `site/` files each commit touched, not
Wrangler's upload log, and the checks are the ones those commit messages report.

## 1.19.0 — 2026-12-06 — cerebro joins Tools in Icons and List

Version ID `d66f39c2-6c98-45cb-9c4f-117dd5370a63`, deployed from `main` through `tools/predeploy.py`
(1.19.0 against a live 1.18.0). One asset uploaded: `/index.html`. Tony asked for it on the day
cerebro went live ("use the estate method, icon on tonydefazio.com", then "deploy").

cerebro (`cerebro.tonydefazio.com`, electrophysiology analysis in the browser) joins Tools in Icons
and List, after no_peak, with its own favicon copied inline. It has no card. Its repository is
private.

Verified after, by `curl` with a cache-busting query: all nine files byte-identical to `site/`
(`/` for the page, `/thanks` for `thanks.html`); `www` byte-identical; twelve `class="card`; one
`<script`, the JSON-LD block; Version 1.19.0; 0 matches for `beacon.min.js`; 85 `target="_blank"
rel="noopener"`; cerebro linked twice (icon and list); `cerebro.tonydefazio.com` answers 200. That
last check was made through Cloudflare's resolver: the deploying computer's DNS cache still held
the new name as missing.

## 1.18.0 — 2026-12-04 — the 2014 and 2019 Journal of Neuroscience papers, under CC BY-NC-SA 4.0

Version ID `8e355490-673d-4623-93b0-ba330578d127`, deployed from the
`jneurosci-2014-2019-pdfs-f2a47e` worktree through `tools/predeploy.py` (1.18.0 against a live
1.17.0). Three assets uploaded: `/index.html`, `/jneurosci-2014-kisspeptin-gaba.pdf` and
`/jneurosci-2019-kisspeptin-dynamic-clamp.pdf`. Both papers are the publisher's version of record,
unmodified, served for a td-resume cover letter and resume that cite these addresses.

**Two rulings from Tony on 2026-12-04 make this lawful and deliberate**, both recorded in README §3:
the site counts as non-commercial ("Yes, non-commercial"), and the U-M address printed in the 2014
paper and the senior author's address in the 2019 paper may be published ("Yes, publish both"),
which also closes `NEXT_SESSION.md` §3a. The license rests on Crossref's CC BY-NC-SA 4.0, the
stricter of two sources; the journal's rights page differs, and README §3 says how.

**Right after `wrangler deploy` the apex still served 1.17.0 and 404'd both papers while `www`
already had one.** It converged within about 30 seconds. A 404 on a new asset in the first minute
is propagation, not a failed upload.

### Verified at the edge, 2026-12-04

- `/jneurosci-2014-kisspeptin-gaba.pdf` 200, `application/pdf`, **byte-identical to `site/`** —
  MD5 `b08245a7fbc4e1cf42ba105afec2f84a`, 2,414,089 bytes, `%PDF`, 13 pages, page-one title read
  back off the live URL
- `/jneurosci-2019-kisspeptin-dynamic-clamp.pdf` 200, `application/pdf`, byte-identical — MD5
  `42b1c3eebccbb06b7f47ec4685f6aed1`, 2,315,459 bytes, `%PDF`, 14 pages, page-one title read back
- `/jne-2026-kisspeptin-calcium.pdf`, `/cv.pdf` and `/resume.pdf` still 200 and byte-identical
- The same five files and the page on `www`, all byte-identical
- `/` byte-identical to `site/index.html` (with `curl -sL`); masthead 1.18.0; 0 matches for
  `beacon.min.js`; each new PDF path appears three times in the page

## 1.17.0 — 2026-12-03 — the Journal of Neuroendocrinology paper, under CC BY 4.0

Version ID `b38f5dde-4c44-4912-82f2-68e15aace5b6`, deployed from the `jne-paper-pdf-7d1fdb`
worktree through `tools/predeploy.py` (1.17.0 against a live 1.16.0). Two assets uploaded:
`/index.html` and `/jne-2026-kisspeptin-calcium.pdf`. Tony asked for the paper to be served from
his own site rather than hotlinked from PMC.

**`site/` now holds a document this site did not produce.** `cv.pdf` and `resume.pdf` are Tony's
own; this is Wiley's published version of record, copied in byte-for-byte and unmodified, and
**CC BY 4.0 is the only thing that makes hosting it lawful** — being first author is not the
permission. The footer's Publications column links it, and a new `.cite` block of fine print
above the colophon carries what the license requires: all five authors, the journal, volume,
issue, article number and year, the DOI, the PMC record, the copyright line, and `CC BY 4.0`
named and linked. README §3 records what that link asserts. **The URL is cited by a resume
outside this repository and must not move.**

**Getting the file is the part that will bite the next person.** PMC does not serve that PDF to
a plain `curl`: it answers with a 1,817-byte HTML interstitial titled "Preparing to download …"
carrying a proof-of-work challenge, at HTTP 200, through a redirect to a `.pdf` filename — it
looks exactly like success. Wiley's `pdfdirect` and Europe PMC both answer 403. The copy served
here came from Tony's own `~/Downloads`, fetched in a browser. **Verify any replacement before
committing it**: first bytes `%PDF`, `pdfinfo` reporting 15 pages, and `pdftotext` on page one
showing the title, DeFazio first, and the Creative Commons Attribution notice.

### Verified at the edge, 2026-12-03

- `/jne-2026-kisspeptin-calcium.pdf` 200, `content-type: application/pdf`, **byte-identical to
  `site/`** — MD5 `860e7a636cdabaed93fce51ad1f82098`, 5,642,113 bytes, `%PDF-1.7`, 15 pages, and
  the served copy's page-one title read back off the live URL
- `/cv.pdf` and `/resume.pdf` also still 200, `application/pdf`, byte-identical
- `www` serves the paper too, 200 and `application/pdf`
- `/` byte-identical to `site/index.html` (with `curl -sL`); masthead 1.17.0; 0 matches for
  `beacon.min.js`; the PDF path appears twice in the page
- `https://doi.org/10.1111/jne.70298` 302s to `onlinelibrary.wiley.com/doi/10.1111/jne.70298`,
  which then answers `curl` with 403 — **that is Wiley's bot filter, not a dead link.** The PMC
  record and the Creative Commons deed both answer 200.
- The figure drift check reports its known rows only: `ga-h`, `ga-l`, `ga-y` ORPHAN, `ga-g`
  DRIFTED, `ds-b` and `ga-d` UNUSED. **README §2 and `NEXT_SESSION.md` §6 both call the second
  UNUSED row `ga-b`; the tool says `ds-b`.** Nothing in this deploy touched an SVG, so that
  disagreement predates it — but one of the two is wrong and neither has been checked.
  **Checked and settled 2026-12-07, after Tony asked what the mismatch was: the tool is right
  and both documents were wrong.** `ga-b` is bugarach's abstract and is embedded in the page, so
  it cannot be UNUSED; the leftover is `ds-b`, bugarach's draughtsman model mark, drawn and never
  used. Only draughtsman swapped its card to a model mark, which is why its abstract `ga-d` is
  genuinely spare. The old wording would have waved through a real regression — `ga-b` going
  UNUSED means bugarach's figure left the page. README §2 is corrected and `NEXT_SESSION.md` §6
  no longer carries a list of its own; it points at README §2, per §5's rule about counts and
  lists nobody recomputes. **The correction is to the documents only — no page and no figure
  changed, so it needs no deploy of its own.** (1.19.0 was live by the time this was settled.)

## 1.16.0 — 2026-11-18 — repro-neuro-endo, a new RepTimer icon, and a Review and AI group

Version ID `65e20346-0152-4118-aefb-390198501320`, deployed from the `hpg` worktree through
`tools/predeploy.py` (1.16.0 against a live 1.15.0). One asset uploaded: `/index.html`. Tony
asked for each change and said deploy.

repro-neuro-endo (`hpg.tonydefazio.com`) joins Icons and List with its own favicon. RepTimer's
inline icon is recopied from its live favicon, now a blue weight plate. The sites sit in three
groups in every view: Education, Tools, and Review and AI (Before You Send, It Looked Right,
Bloodhound, The Murderboard). beta_max, hummerbat, repro-neuro-endo and homunculus move into
Education; Overlook and RepTimer stay under "More sites". The note that the shared claims cover
carded sites only now opens the Icons and List views.

Verified after, by `curl` with a cache-busting query: all six files byte-identical to `site/`
(`/` for the page, `/thanks` for `thanks.html`); `www` byte-identical; twelve `class="card`; one
`<script`, the JSON-LD block; Version 1.16.0; 0 matches for `beacon.min.js`; 74 `target="_blank"
rel="noopener"`; hpg linked twice; "Review and AI" in all three views; the seven uncarded
subdomains all 200.

## 1.15.0 — 2026-11-06 — hummerbat, and other sites open in a new tab

Version ID `4a313218-3a05-44a1-a35e-e3f3b6c42903`, deployed from the `hummerbat` worktree through
`tools/predeploy.py` (1.15.0 against a live 1.14.0). One asset uploaded: `/index.html`. Tony
approved the deploy after the auto-mode check held it.

hummerbat went live today and joins "More sites" in Icons and List, with a ruby `hb` monogram (it
has no favicon). All 72 links to other sites now carry `target="_blank" rel="noopener"`; the CV,
the resume and the contact form still open in place.

Verified after, by `curl` with a cache-busting query: all six files byte-identical to `site/`;
`www` byte-identical; 72 `target="_blank" rel="noopener"`; hummerbat linked twice (icon and list);
Version 1.15.0; 0 matches for `beacon.min.js`.

## 1.14.0 — 2026-11-06 — Cards, Icons and List, and every live subdomain

Version ID `bc270303-f621-49f4-9bc2-1222b105c74d`, deployed from the `views` worktree through
`tools/predeploy.py` (1.14.0 against a live 1.13.0). One asset uploaded: `/index.html`. Tony
asked for an icon view of every subdomain and a list view with short descriptions, saw
screenshots, and said deploy.

A switch above the groups shows the sites as cards (the default), icons or a list. Icons and
List add five live subdomains without cards under "More sites": beta_max, Bloodhound,
homunculus, Overlook and RepTimer; four of them set `noindex`. The subdomains came from the
deploy configs in `~/Developer`, so a site hosted elsewhere could be missing. Details in the
README.

Verified after, by `curl` with a cache-busting query: all six files byte-identical to `site/`;
`www` byte-identical; twelve `class="card`; one `<script`, the JSON-LD block; Version 1.14.0;
0 matches for `beacon.min.js`; all 16 linked subdomains 200. In Chromium on the live page,
each switch position shows only its own view, and every favicon tile has its image.

## 1.13.0 — 2026-11-06 — Before You Send, the eleventh card

Version ID `cc1a88dd-c656-49e3-a876-a7ba03e7114a`, deployed from the `bys-card` worktree
through `tools/predeploy.py` (1.13.0 against a live 1.12.3, deployed minutes before). One asset
uploaded: `/index.html`. Brief from the before-you-send session, which relayed Tony's OK; Tony
confirmed the release order here.

Before You Send joins Education with the NEW sticker, taken from HHhero; accent `#485566`;
figure `ga-y`, the site's own sales draft with one flagged sentence per check. Its repository is
private, so it has no source link or `codeRepository`, and the "Open source" line names it
beside ml2dl. It Looked Right's eyebrow now reads "Working with coding agents", so the two cards
read as different things. Card claims are recorded in the README.

Verified after, by `curl` with a cache-busting query: all six files byte-identical to `site/`;
`www` byte-identical; twelve `class="card` (eleven destinations, Kernel twice); one `<script`,
the JSON-LD block; Version 1.13.0; 0 matches for `beacon.min.js`;
before-you-send.tonydefazio.com 200.

## 1.12.3 — 2026-11-06 — the gaba_excites card shows the Old school scope

Version ID `e8573450-8553-493c-876a-f1b5a172b716`, deployed from the `gaba-card` worktree
through `tools/predeploy.py` (1.12.3 against a live 1.12.2). Committed on 2026-11-03 and held for
Tony's go-ahead, which came on 2026-11-06 together with Before You Send's card. One asset
uploaded: `/index.html`.

The gaba_excites card describes the site as it now is: six cell models, voltage clamp and a live
oscilloscope. Its figure is the site's green-phosphor scope, rendered by gaba_excites from its own
settings, in place of three current-clamp traces. `ga-g` now reports DRIFTED against
`make_figures.py` on purpose.

Verified after, by `curl` with a cache-busting query: all six files byte-identical to `site/`;
`www` byte-identical; 0 matches for `beacon.min.js`.

## 1.12.2 — 2026-11-03 — the Murderboard strip from 640px

Version ID `2ec48785-ffe4-4be8-af73-c8445264a42f`, deployed from the `strip-mid` worktree
through `tools/predeploy.py` (1.12.2 against a live 1.12.1). One asset uploaded: `/index.html`.

Tony saw the Murderboard as an ordinary tile in Safari: below 1030px the strip layout did not
apply. It now runs from 640px as two columns, with the text beside the figure. Checked in WebKit
on the live page at 900px (grid, not flex).

Verified after, by `curl` with a cache-busting query: all six files byte-identical to `site/`;
`www` byte-identical.

## 1.12.1 — 2026-11-02 — the Murderboard strip, and HHhero's card about teaching

Version ID `2e6aca2f-15c8-44ee-b0f7-c23823137279`, deployed from the `tiles-trim` worktree
through `tools/predeploy.py` (1.12.1 against a live 1.12.0). One asset uploaded: `/index.html`.
Deployed for Tony's review.

The Murderboard card is a short full-width strip, ruled off below the two groups: title, text
and figure share one row at 1030px and wider, 261px tall. The HHhero card leads with teaching
(students on phones, the instructor projecting, both views built in). It names α, β, x∞ and τ
without explaining them, and so does its figure.

Verified after, by `curl` with a cache-busting query: all six files byte-identical to `site/`;
`www` byte-identical; eleven `class="card`; one `<script`, the JSON-LD block.

## 1.12.0 — 2026-11-02 — HHhero, and the cards in Education and Tools groups

Version ID `93ec4b06-46c4-4b87-9a7d-6449efecae61`, deployed from the `tiles-up` worktree
through `tools/predeploy.py` (1.12.0 / 2026-11-02 against a live 1.11.3). One asset uploaded:
`/index.html`.

The intro paragraphs under the headline are gone: they repeated the cards and the closing
section. The headline reads "Neuroscience tools for education and research", and the Born /
Version strip moved to the foot of the page. The cards sit in two groups. Education: HHhero,
ionhomie, ml2dl, gaba_excites, It Looked Right, Colonel Kernel. Tools: draughtsman, bugarach,
no_peak, Colonel Kernel. Kernel's card appears in both, and the JSON-LD lists it once. The
Murderboard has a wide card below both groups. HHhero is the tenth destination and takes the
NEW sticker from ionhomie. Its figure comes from `tools/make_hhhero_figure.py`.

Verified after, by `curl` with a cache-busting query: all six files byte-identical to `site/`;
`www` byte-identical to `site/index.html`; eleven `class="card` (ten destinations, Kernel
twice); one `<script`, the JSON-LD block; Version 1.12.0 in the strip; 0 matches for
`beacon.min.js`. Figure drift check: `ga-l` and `ga-h` ORPHAN, `ds-b` and `ga-d` UNUSED, all
known.

## 1.11.3 — 2026-11-02 — the ionhomie tile's pump shows its ATP

Version ID `d3a667aa-d8c8-4fed-939e-66d5b623ed90`, deployed from the `ionhomie-atp` worktree
through `tools/predeploy.py` (1.11.3 / 2026-11-02 against a live 1.11.2). One asset uploaded:
`/index.html`.

The pump in the tile now carries a five-pointed ATP star docked in a cutout, breaking into a
four-pointed ADP star and a P as the Na⁺ bind (ionhomie `7f33fe5`, its ADR-0018/0019). Staged
on 2026-10-22 and held until ionhomie's site carried it. **ionhomie shipped it on 2026-10-28
(v0.1.7, release `7b29036`) and nobody told this repository**, so for five days the tile
showed the older rocker pump the site no longer drew. Found on 2026-11-02 when Tony asked
whether the session was safe to close. Before this upload the tile was regenerated with
`node scripts/tile-svg.ts` from a detached worktree at `7b29036`: identical to the staged
figure apart from its commit line, though one commit since `7f33fe5` touched `draw.ts`. Tony
approved shipping.

Verified after, by `curl` with a cache-busting query: all six files byte-identical to `site/`;
`www` byte-identical to `site/index.html`; nine `class="card"`; one `<script`, the JSON-LD
block; masthead 1.11.3; 0 matches for `beacon.min.js`. Figure drift check: the three known rows.

## Rolling back

```bash
npx wrangler delete --name tonydefazio-com
```

Removes the Worker **and** both DNS records, returning the apex and www to the empty state
they were in before 2026-08-25. Nothing else on the zone is affected.
