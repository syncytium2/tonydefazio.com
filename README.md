# tonydefazio.com

The apex landing page. It is a **router**: one screen that tells a visitor which of the
destination sites is closest to their problem, and gets them there. `Before You Send` became
the eleventh on 2026-11-06 and carries the NEW sticker; `HHhero` became the tenth on 2026-11-02. Since 1.16.0 the sites sit in three groups,
Education, Tools, and Review and AI, with Colonel Kernel in both Education and Tools; Before You
Send, It Looked Right and The Murderboard (its wide card) make up Review and AI. `ionhomie` became the ninth on 2026-10-20; `ml2dl` became the eighth on 2026-09-25 and
`gaba_excites` the seventh on 2026-09-23. `draughtsman` became the sixth
on 2026-09-04, when its GitHub Pages certificate finally issued; before that its card pointed
at the repository.

Since 1.14.0 a switch above the groups shows the sites three ways: **Cards** (the default),
**Icons** and **List**. Icons and List also carry live subdomains that have no card
(beta_max, Bloodhound, homunculus, Overlook, RepTimer) under "More sites", at Tony's request on
2026-11-06. Four of the five set `noindex`; linking them here makes them easier to find, and
Tony chose that. The group says the page's shared claims are checked for the carded sites only.
The switch is radio buttons and `:has()`, so the page still runs no JavaScript; a browser
without `:has()` gets the cards and no switch. The icons are each site's own favicon, copied
inline into the stylesheet on 2026-11-06 (they will not follow a site that changes its icon);
the seven sites without a favicon get a monogram in their card's hue. Each list description is
a short paraphrase of the card, or of the site's own meta description. hummerbat joined "More sites" in
1.15.0, the day it went live (monogram in ruby `#A8325E`, for the ruby-throated hummingbird; its
repository is private). repro-neuro-endo (`hpg.tonydefazio.com`, the reproductive neuroendocrine
axis) joined in 1.16.0 with its own favicon, and RepTimer's icon was recopied that day: the site had
replaced its red barbell with a blue weight plate, and the inline copy does not follow on its own. cerebro
(`cerebro.tonydefazio.com`, electrophysiology analysis in the browser) joined Tools in Icons and List in 1.19.0,
the day it went live, with its own favicon and no card; its repository is private. **Since 1.20.0
cerebro has a card in Tools, and fireflies (`fireflies.tonydefazio.com`, calcium-imaging plots and
mixed models) joined beside it with a card and a monogram, at Tony's request on 2026-12-14.**
**Since 1.21.0 nwb-roundtrip
(`nwb-roundtrip.tonydefazio.com`, patch-clamp recordings to NWB and back, byte for byte) is in Tools in Icons and
List, after fireflies, with its own favicon (an ouroboros) copied inline and no card, at Tony's request on
2026-12-18, the day its page went live; its repository is public.**
Both figures (cerebro's and fireflies') are drawn in this repository from simulated data: `tools/make_cerebro_figure.py`
(the Detect screen: a trace, a dashed threshold, a dot under each detected event, and the review
gallery) and `tools/make_fireflies_figure.py` (the before-and-after figure: cells, slice means and
the group mean, four groups). Neither repository is public.
In the same release Tony moved beta_max, hummerbat, repro-neuro-endo and homunculus into Education
and Bloodhound into Review and AI, leaving Overlook and RepTimer under "More sites". Icons and List
now open with one note that they list sites without cards, and that the page's shared claims are
checked for the carded sites only.

**Since 1.15.0 every link to another site opens in a new tab** (`target="_blank"
rel="noopener"`), at Tony's request, so tonydefazio.com stays open behind it. Same-site links
(the CV, the resume, the contact form) still open in place.

**Live:** https://tonydefazio.com — *not yet deployed, see §2.*

| Destination | What it is |
|---|---|
| [before-you-send.tonydefazio.com](https://before-you-send.tonydefazio.com) | Before You Send — a 16-minute practice for non-technical office staff in catching mistakes in AI-drafted work, under four checks (Facts, Match, Promises, Audience). Self-paced, or run live with a team. A draft for a pilot; **its repository is private.** Added 2026-11-06, carries the NEW sticker |
| [hhhero.tonydefazio.com](https://hhhero.tonydefazio.com) | HHhero — the Hodgkin–Huxley gates two ways: as rates (α, β) or as steady state and time constant (x∞, τ). Its figure is drawn by `tools/make_hhhero_figure.py` from the 1952 rate equations. **Added 2026-11-02, carries the NEW sticker** |
| [ionhomie.tonydefazio.com](https://ionhomie.tonydefazio.com) | ionhomie — ion homeostasis built one mechanism at a time: diffusion, Nernst, GHK, rundown, pumps, and the NKCC1/KCC2 cotransporters that set E_GABA. For graduate and medical students. Added 2026-10-20 |
| [ml2dl.tonydefazio.com](https://ml2dl.tonydefazio.com) | ml2dl — deep learning built up from its parts, on models small enough to see every number. A development preview; **its repository is private.** Added 2026-09-25 |
| [gaba.tonydefazio.com](https://gaba.tonydefazio.com) | gaba_excites — a patch-clamp rig for teaching excitability (UM Physiol 578): six cell models, current and voltage clamp, a live oscilloscope, and a movable GABA reversal. Added 2026-09-23; card text refreshed 2026-11-03 |
| [lookedright.tonydefazio.com](https://lookedright.tonydefazio.com) | It Looked Right — four challenges in working with coding agents, for researchers. Ships out of [`short-course`](https://github.com/syncytium2/short-course). Added 2026-08-28 |
| [cerebro.tonydefazio.com](https://cerebro.tonydefazio.com) | cerebro — detect and review action currents in loose-patch PatchMaster recordings, in the browser; nothing is uploaded. A port of the lab's Igor procedures. **Its repository is private.** Listed 2026-12-06; card added 2026-12-14 |
| [fireflies.tonydefazio.com](https://fireflies.tonydefazio.com) | fireflies — an R toolkit for calcium imaging: cells, slices and groups on one figure, and mixed models that respect the nesting. The site is a gallery on simulated data; running it on your own data is planned, not built. **Its repository is private.** Added 2026-12-14 |
| [nwb-roundtrip.tonydefazio.com](https://nwb-roundtrip.tonydefazio.com) | nwb-roundtrip — converts PatchMaster `.dat` and Axon `.abf` recordings to NWB so that the original file can be rebuilt from the NWB file byte for byte. A command-line tool; the site is its page. No card: Icons and List only. Listed 2026-12-18 |
| [kernel.tonydefazio.com](https://kernel.tonydefazio.com) | Colonel Kernel — calcium-imaging convolution / deconvolution |
| [nopeak.tonydefazio.com](https://nopeak.tonydefazio.com) | no_peak — CLUSTER hormone pulse detection |
| [bugarach.tonydefazio.com](https://bugarach.tonydefazio.com) | bugarach — coordinated-event detection + raster viewer |
| [murderboard.tonydefazio.com](https://murderboard.tonydefazio.com) | The Murderboard — adversarial document review harness |

## 1. What is here

Everything in [`site/`](site/) is committed as-is — `index.html`, `thanks.html`, `robots.txt`,
`sitemap.xml`, `cv.pdf`, `resume.pdf` and three published papers. **There is no build step**, so
`wrangler deploy` uploads exactly what is in the repository and no generated artifact can
drift from source.

```
site/index.html     the page — self-contained, ~176 KB
site/thanks.html    where the contact form lands after a send (noindex)
site/robots.txt     allow-all + sitemap pointer
site/sitemap.xml    one URL
site/cv.pdf         the redacted public CV (§3), 433 KB
site/resume.pdf     the technical resume (§3), built in td-resume and copied in, 97 KB
site/jne-2026-kisspeptin-calcium.pdf
                    the 2026 Journal of Neuroendocrinology paper (§3), the
                    publisher's version of record under CC BY 4.0, 5.4 MB
site/jneurosci-2019-kisspeptin-dynamic-clamp.pdf
                    the 2019 Journal of Neuroscience paper (§3), the publisher's
                    version of record, CC BY-NC-SA 4.0 per Crossref, 2.2 MB
site/jneurosci-2014-kisspeptin-gaba.pdf
                    the 2014 Journal of Neuroscience paper (§3), the publisher's
                    version of record, CC BY-NC-SA 4.0 per Crossref, 2.3 MB
site/plosone-2010-melanoma-volatiles.pdf
                    Abaffy et al. 2010, PLoS One 5(11):e13813 (PMID 21079799), the
                    publisher's PDF, CC BY, 0.9 MB; added 1.21.1
site/metabolomics-2013-melanoma-volatiles.pdf
                    Abaffy et al. 2013, Metabolomics 9(5):998-1008 (PMID 24039618),
                    the publisher's PDF from PubMed Central, CC BY, 1.4 MB; added 1.21.1
```

**The three papers are 9.9 MB of the 10.6 MB in `site/`** — fourteen times everything else put
together. None of it loads with the page; a PDF fetched on click is a navigation, not a
subresource.

`tools/make_public_cv.py` builds `site/cv.pdf` from the private CV. It is **not** a build step
for the site: `site/` is still uploaded exactly as committed, and the script is run by hand when
the CV changes. It lives in the repo rather than outside it on purpose — the inlined figures are
generated by a script that is *not* here, and §5 of `NEXT_SESSION.md` calls that the page's one
structural weakness. Repeating it for the CV would have been the same mistake twice.

`index.html` inlines its own CSS and its favicon (a data-URI SVG). It loads **no fonts, runs
no JavaScript, sets no cookies, and carries no analytics** — **every destination site but
`draughtsman` holds the same posture** (on the no-fonts, no-external-requests half: `gaba_excites` is a
JavaScript app, but its CSP forbids any off-origin request), and `draughtsman`'s is the exception: it requests a webfont
stylesheet from `fonts.googleapis.com` (§3). That is also why this page renders identically
from `file://`,
air-gapped, or behind a captive portal.

**One exception, and the page says so rather than burying it:** the contact form posts to
Web3Forms. That request happens *only* when a visitor presses Send — nothing is contacted on
load — which is why the colophon reads "exactly one network request, and only if you send
the form" rather than the flat "no network requests" it used to claim.

### The contact form

A **plain HTML `POST`**, no JavaScript. `no_peak` solves the same problem with a `fetch` and
React state; this page has no bundle to put that in, and a native form submit keeps the
scriptless posture intact while degrading perfectly.

- **Relay:** Web3Forms. The access key is `b8c22a4e-…`, **shared with `no_peak`** — it is
  public by design (client-side keys only name a destination inbox and can read nothing
  back). Submissions are tagged `subject: "tonydefazio.com contact form"` so the two sites
  are distinguishable in the inbox.
- **Destination:** the address registered with that key. **The address appears nowhere on
  the page or in the source**, which is the point — a scraper has nothing to take. Delivery
  lands at `tony@tonydefazio.com`, a Cloudflare Email Routing address on this zone (the
  zone's MX records point at `route{1,2,3}.mx.cloudflare.net` with SPF configured).
- **After a send:** Web3Forms redirects to `https://tonydefazio.com/thanks`.
- **Spam:** a `botcheck` honeypot field, hidden off-canvas — the same trick `no_peak` uses.

#### Testing it — what does and does not work

**Verified end to end on 2026-08-25**: a real submission from a real browser against the
live page reached `/thanks`, which Web3Forms redirects to only on success.

Getting there ruled out two dead ends worth writing down, because both look like a broken
form and neither is:

| How you test | What happens | Why |
|---|---|---|
| `curl` to the API | **403** — *"Use our API in client side"* | Web3Forms blocks server-side POSTs on the free plan. Adding an `Origin` header does not help. |
| `curl` with browser headers | Cloudflare **"Just a moment…"** interstitial | The API sits behind Cloudflare bot protection. curl cannot pass it, ever. |
| Headless browser, default | Stuck on Turnstile *"Verifying…"* | Cloudflare detects `navigator.webdriver`. |
| Headless browser, flag masked | **Reaches `/thanks`** | Turnstile clears immediately. This is the test that works. |

The working recipe, using `bugarach`'s Python Playwright:

```python
b = pw.chromium.launch(args=["--disable-blink-features=AutomationControlled"])
ctx = b.new_context(user_agent="Mozilla/5.0 (Macintosh; …) Chrome/140.0.0.0 Safari/537.36")
ctx.add_init_script("Object.defineProperty(navigator,'webdriver',{get:()=>undefined})")
```

**Delivery confirmed 2026-08-25.** Reaching `/thanks` proves only that Web3Forms accepted
and relayed the submission; the key→inbox mapping lives on their side and nothing here can
read it. So the last step was done by eye: the test message arrived, which confirms the
shared key really does deliver to Tony. The chain is verified end to end — page → Web3Forms
→ inbox.

Only one message arrived, not two. The first (unmasked headless) attempt died at the
Turnstile challenge without submitting, so it never reached the relay.

**Ordinary visitors are unaffected.** A normal browser passes Turnstile without seeing it;
the interstitial above is an artifact of automation, not something a person hits.

> **Rotating the key breaks two sites.** If the Web3Forms key is ever regenerated, both this
> page and `no_peak/src/Contact.tsx` need the new one. Nothing enforces that.

> **`/thanks` only resolves on Cloudflare.** `wrangler.jsonc` sets no `html_handling`, so the
> assets Worker uses the default `auto-trailing-slash` and serves `thanks.html` at `/thanks`.
> A local `python -m http.server` **404s** on `/thanks` and serves only `/thanks.html`. That
> is a local-preview artifact, not a bug — but it means the redirect cannot be fully tested
> from `npm run serve`.

### Design

The palette, the Charter body face, and the mono kickers are inherited from
`murderboard.tonydefazio.com`, which is the most fully designed of the destinations.
This page is deliberately the **parent** of that language rather than another dialect. What
it adds is **one accent hue per destination**, taken from that site's own accent where it
had one, so a card is recognisable before its title is read:

| Card | Hue | Source |
|---|---|---|
| Before You Send | `#485566` | assigned here — a slate gray-blue; the site's own accent `#1f52c8` is too close to no_peak's. 7.6:1 on white |
| draughtsman | `#1F6B45` | assigned here — the one hue the other five leave free |
| ml2dl | `#A3246A` | assigned here — ml2dl's own site is neutral black on white, and its link blue is too close to no_peak's |
| ionhomie | `#4A4FC0` | its `--link` periwinkle (`#b4b9ff`, on a dark ground), darkened to 6.6:1 on white. Hue 237, between no_peak's 213 and colonel_kernel's 273; its `--accent` is a Vm yellow that no darkening keeps clear of lookedright's ochre |
| gaba_excites | `#B5461A` | its `--orange`, darkened to 5.5:1 on white — its `--accent` is a blue too close to no_peak's |
| It Looked Right | `#8A5D0F` | the site's own caution ochre |
| Colonel Kernel | `#7A1FC4` | its `--accent-solid` |
| no_peak | `#1F63B8` | its `--accent`, darkened to clear AA on white |
| cerebro | `#9A2FA0` | cerebro's own `--purple` (`#8a3fb5`), turned toward magenta to stand clear of colonel_kernel. Hue 297, between colonel_kernel's 273 and ml2dl's 327. 6.4:1 on white |
| fireflies | `#3D7A1A` | fireflies' own `--glow` chartreuse (`#e6f45f`, on a dark ground), darkened. Hue 98, in the gap between HHhero's olive 68 and draughtsman's green 150. 5.3:1 on white |
| bugarach | `#0E6674` | assigned here — bugarach's own site is neutral |
| The Murderboard | `#8A1C2B` | its `--blood` |

**The page is light only, and that is a decision rather than an omission.** It carried a
`prefers-color-scheme: dark` palette and a `[data-theme]` override until 2026-09-04; both are
gone and `:root` declares `color-scheme: light`, which is what stops a browser rendering form
fields and scrollbars dark around a light page.

*Why:* the figures are drawn as **plates on paper** — pale fills, hairline rules, traces that
assume ink on white. On a dark ground `no_peak`'s pulse bands became heavy navy slabs instead
of faint highlights, and both draughtsman model marks went muddy against the card. A second
ground meant every figure had to work twice, and half of them did not. One ground, and every
figure drawn for it.

The dark values are recoverable from git (`git log -S'--c-kernel: #C79BF5'`) if this is ever
revisited — but reviving them means re-drawing the figures, not restoring a palette.

## 2. Deploying

An **assets-only Cloudflare Worker**, the same shape `colonel_kernel` and `bugarach` use.

```bash
npm install         # once per clone — installs the pinned wrangler
npx wrangler login  # once per machine — OAuth browser flow, cannot be scripted
npm run dry         # everything except the upload
npm run deploy      # upload
```

**Bump the version, then deploy; the masthead takes care of itself.** `npm version patch
--no-git-tag-version` (or `minor`) moves `package.json`. `npm run deploy` runs
`tools/predeploy.py` first, which writes that version and today's date into the masthead and
**refuses to upload unless the version is newer than the one live**. That refusal is what
catches a branch cut from a `main` that lags the last deploy — on 2026-10-15 one shipped over an
unmerged deploy and put the uncorrected CV back. Call `wrangler deploy` directly and none of
this runs; use `npm run deploy`.

`wrangler.jsonc` declares the apex as a `custom_domain` route, so **`wrangler deploy` creates
the DNS record and the Worker binding itself.** There is nothing to click in the Cloudflare
dashboard and nothing to do at Porkbun, which is only the registrar — `tonydefazio.com`'s
nameservers already delegate to Cloudflare.

> **Read before the first deploy.** As of 2026-08-25 the apex resolves to **nothing** —
> `dig +short tonydefazio.com` is empty, while all four subdomains answer. So the first
> deploy *creates* the apex record rather than replacing one, and there is nothing to lose.
> If that ever stops being true, look before you deploy: a `custom_domain` route takes the
> hostname over.

### Look at it before you upload

```bash
npm run serve       # http://127.0.0.1:5099
```

Then click **every card and every footer link** — the page is made almost entirely of links,
so a dead one is the whole failure mode. **This paragraph no longer states the count**, because
the count kept going stale faster than anyone reread it: it said thirteen, then fourteen, and was
sixteen by 2026-09-09 without a word of the sentence changing — draughtsman's card moved from
GitHub to its own site and the number moved underneath the prose. Compute it instead:

```bash
python3 -c "import re,io;h=re.findall(r'href=\"(https?://[^\"]+)\"',io.open('site/index.html').read());print(len(set(h)))"
```

**That command is `https?://` only, so it does not see the five served PDFs.** `/cv.pdf`,
`/resume.pdf` and the three papers are same-origin and relative, which is why adding *the links
themselves* left the outbound count untouched — but they are still links that can 404, and the
only links on the page whose targets are files in this repo rather than another site. **What did
move the count is the fine print each paper needs**: the `.cite` blocks carry DOI, PMC, Creative
Commons and publisher-policy links, and the two papers added in 1.18.0 took the count from 34 to
40. A citation is six outbound URLs, not nought.

Check the files by hand; each should be `200` with `content-type: application/pdf`:

```bash
for f in cv.pdf resume.pdf jne-2026-kisspeptin-calcium.pdf \
         jneurosci-2019-kisspeptin-dynamic-clamp.pdf jneurosci-2014-kisspeptin-gaba.pdf \
         plosone-2010-melanoma-volatiles.pdf metabolomics-2013-melanoma-volatiles.pdf; do
  curl -sI "https://tonydefazio.com/$f" | sed -n "1p;/[Cc]ontent-[Tt]ype/p" | tr '\n' ' '; echo "<- $f"
done
```

**And the bytes, not just the header.** A PDF that answers 200 can still be the wrong or a
truncated file, which no header shows:

```bash
for f in cv.pdf resume.pdf jne-2026-kisspeptin-calcium.pdf \
         jneurosci-2019-kisspeptin-dynamic-clamp.pdf jneurosci-2014-kisspeptin-gaba.pdf \
         plosone-2010-melanoma-volatiles.pdf metabolomics-2013-melanoma-volatiles.pdf; do
  curl -s "https://tonydefazio.com/$f" | cmp -s - "site/$f" && echo "SAME $f" || echo "DIFFERS $f"
done
```

**The papers also have page counts worth checking**, because `file(1)` gets one of them wrong —
it reports the 2014 paper as 7 pages. Use `pdfinfo`, which says 13, as the article's own page
range (16296–16308) confirms:

```bash
for f in jne-2026-kisspeptin-calcium:15 jneurosci-2019-kisspeptin-dynamic-clamp:14 \
         jneurosci-2014-kisspeptin-gaba:13; do
  n=$(pdfinfo "site/${f%%:*}.pdf" | awk '/^Pages:/{print $2}')
  [ "$n" = "${f##*:}" ] && echo "OK ${f%%:*} $n pages" || echo "WRONG ${f%%:*} $n != ${f##*:}"
done
```

**Before deploying, check the inlined figures against their generator.** They are hand-pasted
from the darkroom and nothing else links the two — the page's one structural weakness, and it
has already been paid for once: `ga-lookedright` was drawn straight into the page on 2026-08-28,
never added to `make_figures.py`, and went unnoticed for five days.

```bash
# resolve the darkroom rather than spelling it -- the path carries a personal name
ROOT=$(python3 ~/Developer/armory/tools/show.py --where | sed 's#/[^/]*$##')
python3 ~/Developer/armory/tools/inline_asset_drift.py \
  --generated "$ROOT/tonydefazio/figures" \
  --into site/index.html \
  --pattern '<svg[^>]*class="(?:ga|ds) (?P<id>(?:ga|ds)-[a-z0-9-]+)"[\s\S]*?</svg>'
```

Two families now: `ga-` are this page's own abstracts from `make_figures.py`; `ds-` are model
marks drawn by **draughtsman's** `render --icon`, regenerated by the recipe in
`HOW-THE-MODEL-MARKS-ARE-MADE.md` beside them. Today the check reports `ga-l` ORPHAN (the
five-day-old gap above) and `ds-b` / `ga-d` UNUSED — one abstract and one model mark, pointing
opposite ways. `ga-d` is draughtsman's abstract, replaced on its card by the model mark `ds-d`.
`ds-b` is bugarach's model mark, drawn and never used, because bugarach kept its abstract. Both
are still generated on purpose so either card can be swapped in one line. **Neither is a
regression; a NEW row is.** **Corrected 2026-12-07: this said `ga-b` / `ga-d` UNUSED, "the two
abstracts the model marks replaced", and both halves were wrong. Only one abstract was replaced,
and `ga-b` is on the bugarach card — so `ga-b` turning up UNUSED would be a real regression,
which the old wording would have waved through as known.** Since 1.12.0 `ga-h` (HHhero) is a third known ORPHAN: it is generated in this repository by `tools/make_hhhero_figure.py`, not in the darkroom. Since 1.12.3 `ga-g` (gaba_excites) reports DRIFTED on purpose: the card carries the Old school scope that gaba_excites rendered from its own code (`sim.ts` and `render.mjs`, in the darkroom's `gaba_excites/2026-11-03_card-oldschool/`). `make_figures.py` still draws the older three-trace figure. Do not regenerate it over the card. Since 1.13.0 `ga-y` (Before You Send) is a fourth ORPHAN: it is drawn by hand in `site/index.html`, from the site's own `sales1` draft. Since 1.20.0 `ga-c` (cerebro) and `ga-f` (fireflies) are a fifth and sixth ORPHAN: like `ga-h`, each is generated in this repository, by `tools/make_cerebro_figure.py` and `tools/make_fireflies_figure.py`.

Exit 0 clean, 1 on DRIFTED or ORPHAN, **2 on a precondition failure** — a distinction worth
respecting: 2 means it could not look, and must never be spent as though it had looked. Today it
exits 1 on `ga-l`, which is the known orphan above and not a regression. Scope the pattern to
`ga-`; a wider selector also matches `new-star`, which is page furniture and never generated.

⚠ **If that exits 2 with `No such file`, the armory checkout is behind, not the tool missing.**
The tool is on `origin/main` (`570e2af`, warning fixed at `7d71642`); `~/Developer/armory` is a
**shared working tree** — several sessions use it at once and it routinely sits behind the
remote, so a path into it is not evidence about what exists. That happened while this very
paragraph was being written: the command above exited 2 on this machine with the tool sitting on
`origin/main` the whole time.

```bash
git -C ~/Developer/armory fetch --quiet
git -C ~/Developer/armory cat-file -e origin/main:tools/inline_asset_drift.py && echo present
git -C ~/Developer/armory rev-list --count HEAD..origin/main   # how far behind the tree is
```

`git -C ~/Developer/armory pull --ff-only` fast-forwards it — but **check with the other sessions
first**; that tree is shared and has carried uncommitted work in flight. `git branch --contains`
is the wrong instrument here: it lists local branches only and will tell you a commit is nowhere
when it is on `origin/main`. Use `git branch -r --contains` after a fetch.

What a local server cannot tell you, the same caveat `bugarach/docs/deploy.md` records: the
edge serves HTTPS and adds Cloudflare's own headers, and `robots.txt` may be host-injected
unless ours wins. After the first deploy, confirm ours is the one being served:

```bash
diff <(curl -s https://tonydefazio.com/robots.txt) site/robots.txt
curl -sI https://tonydefazio.com/ | head -1
```

## 3. Keeping it honest

The page makes claims about the projects. Each was checked against the source
repository on 2026-08-25 — the fifth on 2026-08-31, the sixth on 2026-09-02/03, the seventh on
2026-09-23, the eighth on 2026-09-25, the ninth on 2026-10-20 — not written from memory.

⚠ **NARROWED TWICE ON 2026-09-04, and the second time undid the first.** §1 said the
no-fonts/no-external-requests posture was "the same posture the five destinations hold". It was
first narrowed to *destination **sites***, which excluded draughtsman because it was then a
repository card. **Hours later draughtsman became a site**, its certificate issued, and the
narrowing silently stopped excluding anything. §1 now states the exception by name rather than
by category: five of six hold the posture, and `draughtsman.tonydefazio.com` requests a webfont
stylesheet from `fonts.googleapis.com` — measured 2026-09-04, after the switch.
  - **A category is a worse fence than a name.** "Destination sites" was true when written and
    false a few hours later without a word of it changing, because the *world* moved across the
    category rather than the sentence moving. `NEXT_SESSION.md` §4 warns about sentences that
    name no number; this is the same failure one level up — a sentence that names no *instance*.
  - draughtsman is the only destination that phones out on load. Whether its page should drop
    the webfont is that repo's call; a `@font-face` with the file committed would get the same
    typography with no request. Nothing on this page claims otherwise, so nothing shipped is
    wrong.

**In 1.2.0 each card was cut to a single sentence**, which retired most of those claims from
the page. What the cards still assert:

- **The `11 roles` and `3 gate scripts` chips** — `murderboard/README.md`; the three gates are
  `murderboard_freshness.sh`, `murderboard_roster.sh`, `require_commit_before_message.sh`
  (`fetch_paper.py` is the lit tool, not a gate).
- **"Draft, attack, repair, re-attack, deliver"** — the site's own section heading for the
  process, quoted verbatim. Six steps, one of which loops.
- **"a reviewer shown neither the findings nor the fixes"** — the site describes Verify as
  "blind, then follow-up": "a reviewer who has not seen the findings reads it again, because
  fixes break things."
- **"stops after three rounds whether it converged or not" / the `≤3 rounds` chip** — the site
  states "≤3 re-review rounds, then it stops, converged or not"; the return edge from Verify
  to Review is labelled as capped at three.
- **"one fixed report"** — "Eleven reviewer roles, three scripts, one fixed report format."
- **"tied to no field"** — "Free, tied to no field, the same whether the reviewers are humans
  or AI." Note this is a claim about *scope*, not a denial of the vendoring: murderboard **is**
  vendored into the three research-tool repositories. The page no longer says so, and should
  not be read as saying the opposite.
- **"by being run against itself and by what people send back"** — the site records the full
  panel running against its own page on 2026-08-25, catching among other things a false
  self-contained claim and a fabricated quotation, with "most of the current wording"
  post-dating that pass; and its Feedback section solicits unsupported-claim reports.
- **The It Looked Right card and its `4 challenges` / `3 reading depths` chips** — checked
  against the live site on 2026-08-31: "Coding is no longer the barrier. Four challenges
  remain", enumerated as Communication / Idiosyncrasies / Validation / The forever asymptotes;
  the depth control offers *Headlines*, *+ incidents*, *+ sources*. **The `19 worked failures`
  chip is the one unverified number on this page.** The live page carries 26 `<details>`
  blocks, not all of which are incidents, and the count is not stated anywhere in the source —
  so 19 is neither confirmed nor refuted here. It also tracks a page that moves: lookedright
  was at version 0.1.57 on 2026-08-31, three days after first publication. Recount it or drop
  the chip.
- **The draughtsman card, and its `10 worked models` / `zero runtime deps` / `coverage-checked`
  chips** — checked against the repository on 2026-09-02, not from memory. The card sentence is
  `draughtsman/README.md`'s own opening, quoted verbatim: "Readable architecture diagrams for
  PyTorch models. The tracer supplies the facts, an agent supplies the abstraction, and a
  coverage check proves nothing was silently dropped." That makes it the **second** deliberate
  quotation on this page, alongside the Murderboard's "Draft, attack, repair, re-attack,
  deliver" — the rule below says the card sentences are paraphrase; these two are the
  exceptions and are marked as such.
  - `10 worked models` — ten committed figures, each with the `graph.json` it was measured from:
    nine in `examples/gallery/` (mlp, lstm, lenet, dual, vae, transformer, whisper, unet, resnet)
    plus `examples/tube/` alongside it. Verified against `origin/main` on 2026-09-03, not against
    a local checkout.
  - **The card links to `draughtsman.tonydefazio.com`, not the repository**, since 2026-09-04.
    The subdomain served over HTTP for about ten hours with no certificate: GitHub had never
    *requested* one, because the domain was set by committing a `CNAME` file rather than through
    the Pages API, and `https_certificate` read `state: None` rather than `in_progress` or an
    error. Re-setting the custom domain through the API fired the request and it issued within
    seconds. The repository is still linked from the footer's source list.
    **This chip was `11` for about four hours and is the page's first worked example of the
    hazard it exists to document.** `cascade` was removed on 2026-09-03 (`3652d81`): CascadeTorch
    is GPL-3.0 against draughtsman's BSD-3 — latent while the repo is private, real on the day it
    is not — so it moved to `haruspex`, which is private and is itself a CASCADE reimplementation.
    Recount here whenever that directory changes; do not infer the number from any sentence.
    **Upstream now derives it rather than asserting it.** When this chip was written the repo's
    README said ten while the directory held eleven; that turned out to be six stale prose counts,
    all invalidated by one addition and unnoticed for a day. `draughtsman/tests/test_counts.py`
    now derives every one from the directory and the committed graphs. A seventh count —
    `len(REPRODUCIBLE) >= 10` in `test_reproduces.py` — was the only one that was *executed*, and
    it was the only one that failed loudly when `cascade` came out. Executed counts fail loudly;
    prose counts go stale in silence. That is the page's own §4 lesson arriving from a repository
    it links to, and it is the best single answer to why that repo is worth a reader's time.
  - `zero runtime deps` — `pip install -e .` installs nothing but draughtsman; the layout engine
    and SVG emitter are in-repo. Asserted upstream by an install into an empty virtualenv that
    renders byte-identically to the committed `figure.svg`.
  - `coverage-checked` — every traced node must be accounted for in exactly one stage; a node
    may be `elided` only explicitly, with a reason.
  - **The figure on this card IS draughtsman's own output**, as of 2026-09-04 — `render
    --icon 420x104` on `examples/gallery/lenet`, fitted at 0.86x. It replaced a hand-drawn
    schematic, and the condition for the swap was set in advance and then met: icon mode drops
    text rather than shipping type nobody can read, so the mark is a mark instead of an
    unreadable diagram. Before it existed, every figure scaled to this slot rendered detail type
    between 1.3pt and 3.5pt against a screen floor near 8pt, and shipping one would have been the
    exact failure `draughtsman/README.md` convicts pytorch-graph of.
    **LeNet rather than ResNet**, on draughtsman's own measurement: ResNet is sparse at any size
    (0.17x at their 192x96 slot) and reads as a thin line of blocks. The retired schematic is
    still generated as `ga-d` and shows as UNUSED in the drift check; that is deliberate, not a
    leak.
  - **The card does NOT quote an install command.** `pip install draughtsman-nn` would name a
    package that does not exist: the distribution was renamed off PyPI's `draughtsman` (Kyle
    Fuller's API Blueprint parser, last released 2020) but nothing has been uploaded. The import
    name, the CLI and the repository all keep the unabbreviated spelling.
- **The `Born` stamps.** Each is the destination repository's **first commit**, read from
  `git log --reverse` on 2026-09-03 (gaba_excites on 2026-09-23, ml2dl on 2026-09-25, ionhomie on 2026-10-20, HHhero on 2026-11-02, cerebro and fireflies on 2026-12-14): fireflies `db0013c` 2025-12-15 · cerebro `fb58827` 2026-09-18 · HHhero `c288c74` 2026-10-30 · ionhomie `98282a8` 2026-10-20 · ml2dl `4c7ecae` 2026-09-23 · gaba_excites `c134eaf` 2026-09-21 · draughtsman `ddc332f` 2026-09-01 · short-course `5a6ffc4`
  2026-08-26 · colonel_kernel `511893f` 2026-06-21 · no_peak `1827d70` 2026-08-07 · bugarach
  `3622dee` 2026-08-10 · murderboard `4a92748` 2026-07-20. Emitted as `<time datetime=…>` so a
  consumer can read them without scraping prose — the contract bugarach already offers and
  short-course does not.
  **fireflies is dated from the toolkit, not the site.** `fireflies-site`, which serves the page,
  was started with fresh history on 2026-12-13 (`a0bd5d9`) so that none of the private history
  would be published. The card is about the toolkit, which is what was born on 2025-12-15.
  **Born only: no version, no revised date.** Those move on every upstream commit and this page
  has no build step, so a copy of either would be a second source that rots silently. Born is
  immutable by construction, and both repos that publish it say so — `no_peak/src/version.ts:2`
  ("BORN is the date of the first commit and never changes") and `murderboard/CLAUDE.md:48-51`
  ("Born never changes … a born-on date that can be quietly edited is just another mutable
  field").
  **The estate runs two conventions and this page follows the first:** `Born` means repo birth
  (colonel_kernel, no_peak); `First published` means page birth (bugarach 2026-08-13,
  short-course per-page). Both are used correctly upstream. Do not read a `Born` here as a
  publication date, and do not reconcile it against a destination's `First published` — they are
  different facts under different labels.
  ⚠ **How this was got wrong once, so it is not got wrong again.** The convention was first
  recorded here as page-birth, on the evidence that colonel_kernel and no_peak published no stamp
  at all. **They both do; they are JavaScript applications, and a `curl` that does not execute JS
  sees only their `<noscript>` summary.** Rendering them shows `Born June 21, 2026` and
  `born August 7, 2026`. Any future check of what a destination publishes must render the page,
  not fetch it — three of the six are client-side apps.
- **The bugarach card's figure is the raster/rate abstract again, as of 2026-10-15**, at Tony's
  call — `ga-bugarach.svg` from the darkroom, inlined unchanged: 22 cells over a ramping
  background with four coordinated events left deliberately unmarked. It illustrates the card's
  sentence, which is about finding those moments.
  From 2026-09-04 the card carried draughtsman's `render --icon 420x104` of `examples/tube`
  instead — the model bugarach actually runs (its `docs/learned/architecture.spec.json` is the
  vendored copy). That showed the detector rather than the problem. The mark is still generated
  as `ds-b.svg` in the darkroom, so putting it back is a one-block revert.
- **The `six detectors` chip** — `bugarach/README.md`.
- **The ionhomie card**, checked against `origin/main` (`20ef232`) and the live site (v0.1.3,
  release commit `0b4121b`) on 2026-10-20, and confirmed by the ionhomie session. The card
  waited for v0.1.4 (release commit `3a6f88b`), which put "← tonydefazio.com" in the top bar of
  every route, so the tile does not send anyone to a page with no way back.
  - The sentence paraphrases the repository's README ("Ion homeostasis, built one mechanism at
    a time, in the browser … the NKCC1 and KCC2 cotransporters that set E_Cl, and with it
    E_GABA").
  - `8 chapters` — `src/chapters/index.ts`: diffusion, drift, compartments, one channel, two
    ions and GHK, rundown, pumps, chloride. A ninth, "Sandbox", is listed as not built; it does
    not count until it is.
  - `NKCC1 & KCC2` — the chloride chapter.
  - `development preview` — the ionhomie session's recommendation, 2026-10-20: Tony is
    reviewing it chapter by chapter, how to show concentrations is still open, and transporter
    animation is proposed. Drop the chip when that settles.
  - The shared claims hold: the site's CSP is `connect-src 'none'` and `form-action 'none'`,
    the repository is public (MIT) and carries a `CLAUDE.md`.
  - **The figure is ionhomie's own drawing**: its home page's living cell, rendered by
    `node scripts/tile-svg.ts` at ionhomie `5c225e6` through the stage's own style module
    (`src/views/stage-style.ts`, which the site's `draw.ts` also draws with) and its CSS ion
    colors, so it is the stage as a visitor will meet it: dark ground, white Na⁺, light-blue
    K⁺, orange Cl⁻, the stage's own labels. Two declared differences: crossing dots r 4.2
    rather than 3.6 so they read on a phone, and every other ± of the rim. ViewBox 420×210 (the
    other plates are 420×104). A light restyle (`d3e3210`) preceded it the same day and was
    dropped when Tony asked for the original colors.
  - **The pump is an alternating-access rocker since 1.11.2** (ionhomie `3c25f02`, its ADR-0017):
    a body whose cleft opens to the cytoplasm, takes 3 Na⁺, flashes "ATP → ADP", rocks out,
    releases them, takes 2 K⁺ and rocks back. The rotor it replaced suggested ATP synthase.
    **Ship it only with or after the ionhomie deploy that carries the rocker**, so the tile
    never shows a pump the site does not.
  - **The pump shows its ATP throughout since 1.11.3** (ionhomie `7f33fe5`, its ADR-0018 and
    ADR-0019): a five-pointed ATP star docks in a star-shaped cutout on the pump's cytoplasmic
    face and breaks as the Na⁺ bind, a four-pointed ADP star drifting off and a P riding the
    pump while it faces out; a fresh ATP docks after it rocks back. Hollow rings mark the 3 Na⁺
    and 2 K⁺ binding sites. Tony asked for the pump to look unlike the transporters. An
    earlier pill-shaped ATP (`1ceb46c`) was staged and never shipped. Same rule: it ships only
    once ionhomie's own site carries `7f33fe5`. A 12 s loop with no script: CSS keyframes inside the SVG. The K⁺ leak carries 7
    out and 5 in, the Na⁺ leak 3 in, the Cl⁻ leak 3 each way, and the pump one cycle (3 Na⁺ out,
    then 2 K⁺ in), so the loop is the model's steady state. Under `prefers-reduced-motion` it
    stops on a still frame. **It is the only moving thing on this page.** Its `<style>` applies
    to the whole document once inlined, so `make_figures.py` prefixes every selector with
    `.ga-i` and every keyframe name with `ih-` and changes nothing else. It replaced a rundown
    line graph on 2026-10-21, which Tony rejected: "we've got these beautiful animations and
    you pulled a graph that half or more of our audience will ignore".
- **The ml2dl card**, checked against `origin/main` (`1b85963`) and the live site on
  2026-09-25. The sentence paraphrases the site's own opening ("Deep learning, built up from
  its parts and knocked down again. Each part is introduced only when the model without it
  visibly fails, and every model is small enough to see every number in it").
  - **The repository is private**, so the card carries no repository link, the footer's source
    list omits it, its JSON-LD entry has no `codeRepository`, and "What these have in common"
    says "Every repository but ml2dl's is public … ml2dl's is not yet" (worded without a count
    since 1.11.0, so a new card no longer falsifies it). **When it goes public, all four change
    together.**
  - `development preview` — the site's own banner: "Under construction: a development preview
    of ml2dl. Nothing here is finished." Its pages also carry `noindex, nofollow`; a link from
    here does not override that. Drop the chip when the banner goes.
  - `TF Playground, no analytics` — "our copy of TensorFlow Playground, with its analytics and
    outside fonts removed".
  - The shared claims hold: the site's CSP is `default-src 'none'`, so it can make no request
    at all, and the repository carries a `CLAUDE.md`.
  - **The figure is ml2dl's own computation**: `ga_ml2dl_sim.py` in the darkroom imports
    `ml2dl` and writes `ga-ml2dl-data.json`, using the XOR blobs and seeds of its `neuron_xor`
    and `relu_two_layer_xor` lessons. Best single line 75% (the trained neuron 50%), two ReLU
    hidden units 100%, matching those lessons' own docstrings. 12 of each blob's 50 points are
    drawn.
- **The Before You Send card**, checked against the repository's `docs/` and the live site on
  2026-11-06 (live files identical to `docs/`). Brief and go-ahead from the before-you-send
  session, which relayed Tony's OK.
  - **Written to read as a different thing from It Looked Right.** That card is for people
    working with coding agents (its eyebrow now says so); this one opens "Not for coders" and
    names office work. They overlap in theme: one of Before You Send's lessons is "looked
    right, but isn't how we write".
  - `16 minutes` (in the sentence) and `solo or with a team` — the site's own description: "A
    16-minute practice … Self-paced, or run live with a team." The timings are the site's
    estimates, not measured.
  - `4 checks` — Facts, Match, Promises, Audience, in `docs/content.js`.
  - `draft for a pilot` — the site's own banner: not yet tested with learners or reviewed by
    Legal, HR or Security. **Do not call it proven or evaluated.** Drop the chip when the banner
    goes.
  - **The repository is private** (`syncytium2/before-you-send`): no repository link, no
    footer source entry, no `codeRepository` in the JSON-LD, and "What these have in common"
    names it beside ml2dl's as private. **When it goes public, all four change together.**
  - The shared claims hold: CSP `connect-src 'none'`, `form-action 'none'`, nothing loaded from
    other sites, no cookies (progress is kept in `localStorage`, in the learner's browser), and
    `card.html` and `facilitator.html` are static accounts of the checks.
  - **The figure is the site's own exercise**, not a summary: the call notes and four flagged
    sentences of its `sales1` draft (every person and company in it is invented), one under each
    check. Sentences are cut with an ellipsis to fit; none is reworded.
- **The gaba_excites card**, checked against `origin/main` (`e065498`) and the live site on
  2026-09-23. The sentence paraphrases the site's own og:description ("GABA that hyperpolarizes,
  shunts, or excites depending on where its reversal sits").
  - `2 cell models` — the Pospischil 2008 regular-spiking pyramidal cell and the Adams 2018 GnRH
    neuron, per `gaba_excites/README.md`.
  - `NEURON-checked pyramidal` — **the pyramidal cell only.** The GnRH model has no public
    code; it is checked against the paper's reported firing instead. The chip names the cell so it
    cannot be read as covering both.
  - **The figure is gaba_excites' own simulation**, not a drawing: `ga_gaba_sim.ts` in the
    darkroom imports `gaba_excites/src/core` and writes `ga-gaba-data.json`, which
    `make_figures.py` draws. Published pyramidal cell, one 600 pA step (100–600 ms), the same
    200 Hz / 3 nS / 0.5–10 ms clock-like GABA in every panel; only E_GABA moves. Spike counts
    0 / 0 / 4 at −80 / −60 / −35 mV, and 1 with no GABA — so the −60 mV panel is the README's
    "depolarizes the cell — and still inhibits" row, shown against a dashed resting line.
- **The `Fortran + Igor implementations` chip** — 75/75 checks vs Igor; exact reproduction of
  CLUST5 v6.01 at documented defaults. The chip now carries this on its own, since the
  sentence that spelled it out is gone.
- **"each research-tool repository carries an instruction file written for an agent"** — in
  §*What these have in common*, which was not trimmed. The filename differs: `no_peak` uses
  `AGENTS.md`, `colonel_kernel` / `bugarach` / `murderboard` use `CLAUDE.md`. The page states
  the category rather than the filename for exactly this reason. `gaba_excites` carries both.
  **Narrowed on 2026-08-31.** It used to read "each repository", which the fifth destination
  falsified: `short-course` carries `.claude/` (hooks + `settings.json`) and a `HANDOFF.md`,
  but **no `CLAUDE.md` or `AGENTS.md`**. A handoff note is not an instruction file, so the
  claim was narrowed rather than stretched to cover it. If `short-course` ever gains one,
  the word "research-tool" can come back out.

Retired from the page in 1.2.0, and no longer this repo's problem to keep fresh: the 40%
CLUSTER miss rate, "validated point-by-point against both Igor Pro and the original Fortran"
as prose, "Six coordination detectors lifted out of MATLAB" as prose, "scored against planted
events with known times", "Vendored into the three projects above", and **the per-project
licence chips** (MIT / MIT / BSD-3 / Apache-2.0). The page no longer names a licence for any
of the five; the footer defers to the repositories, which is the only place a licence can go
stale without this page being wrong. For the record they were, on 2026-08-31: colonel_kernel
MIT · no_peak MIT · bugarach BSD-3-Clause · murderboard Apache-2.0 · short-course Apache-2.0.

### The CV link, added 1.7.0 (2026-09-09)

The masthead links **CV (PDF)** to `/cv.pdf`. **What is served is a redacted public copy, not
the CV Tony sends to people.** What that link asserts, and what will make it wrong:

- **It is Tony's current CV, with student names removed.** Built by
  [`tools/make_public_cv.py`](tools/make_public_cv.py) from `td-resume/cv/defazio_cv_2026b.docx`.
  13 pages, PDF 1.7, letter, no JavaScript, not encrypted, MD5 `b52408df9bd4dacab31ad22c2b584d00`
  (rebuilt 2026-12-12 for 1.19.2: the 2026 paper as published, no longer in press, and the
  Responsible Conduct of Research entry as 2012-2015; 1.19.1, the same day, was the same text set
  in Liberation Sans because LibreOffice 26.8 headless did not see the system fonts, fixed by
  copying Arial and Helvetica into its profile's `user/fonts`; 1.10.5 was
  `97593acf…`, rebuilt 2026-10-19; 1.10.3 was `aef30e89…`, 1.9.1 `8195c30d…`, the 1.7.0 build 11
  pages, `a638bec0…`). LibreOffice stamps a
  creation time into the file, so a rebuild from the same source has a different MD5.
  Rebuild with `python3 tools/make_public_cv.py <the .docx> out/`.
- **Fifteen named students were removed and replaced with counts and institutions** — 7 graduate
  mentees, 6 undergraduate mentees, 2 dissertation-committee members. On a CV sent to a search
  committee those names are ordinary; on an indexed public page they would make former students
  newly searchable against a document they never agreed to appear in, and one carried a
  health-adjacent internship detail. The page-1 header gains a line: *Public copy: student names
  are withheld and shown as counts. Full CV on request — tony@tonydefazio.com* (a live Cloudflare
  Email Routing address on this zone — the same one the contact form reaches).
- **Some of those people are still in the document, on purpose.** Where a student is also a
  co-author in the publication list, the citation stays. A co-authorship is a published
  bibliographic fact they hold credit for, and stripping it would falsify the citation. The
  redaction removes the *mentee relationship*, not the person. `make_public_cv.py` fails the
  build if a guarded co-author citation goes missing, so a future edit cannot quietly remove
  one. **Which co-authors were students is deliberately not recorded here** — that is the
  relationship being redacted. The names, and the citations guarded, are in
  `public_cv_redactions.json` beside the private source in `td-resume/cv/`; the script will
  not run without it.
- **The redaction is verified at build time, not asserted.** The script re-extracts the rendered
  PDF and fails if any of the fifteen names survives. It also fails if a name matches zero or
  more than one row, or if the rows stop being contiguous — so a regenerated CV that reorders
  entries stops the build instead of silently publishing a name.
- **The header line is load-bearing outside this repo. Do not reword it casually.**
  `td-resume`'s `claims.yml` registers a `cv.published` claim whose derive curls this URL for
  200 *and* greps the rendered text for `Public copy: student names are withheld`. That is
  deliberate: if the un-redacted CV is ever served in its place, their checker fails rather
  than a reader being the one to notice. `make_public_cv.py` fails the build if the line goes
  missing, so the coupling is enforced from both ends.
- **The leak check is proved able to fail on every run.** Before trusting `0 of 15 found` in
  the output, the script confirms the same matcher finds **15 of 15 in the unredacted source**;
  if it cannot, it refuses to publish, because a clean result from a probe that cannot ring is
  decoration rather than evidence. Verified by blinding the probe deliberately — it refuses.
- **Do not "improve" this by searching the PDF's decompressed content streams.** It looks like
  a stronger structural check than reading extracted text and it is the opposite: PDF text is
  drawn through subset fonts with custom glyph encodings, so the literal string is not in the
  stream at all. It finds nothing, reports no leaks, and *cannot fail*. td-resume-08 tried it
  and caught it with a control — `DeFazio`, certainly in the document, was not found. The XML
  check is sound only because `.docx` stores literal text in `<w:t>`; that does not transfer.
- **The leak check normalises text before searching, and that is not fussiness.** `pdftotext`
  breaks lines mid-token, so a name like `Jane Q.\nDoe` or `Mary-\nAnne Roe` would read as *absent*
  to a naive substring search while sitting in plain sight on the page — a false pass in the
  one direction that matters. The script rejoins hyphenated breaks, collapses whitespace, and
  checks the document XML as well as the extracted text. (The artifact was found by
  td-resume-08 on a chapter DOI, which `pdftotext` renders as `B978-0080450469.00517-9`
  because the hyphen lands on a line break. The DOI in the file is correct.)
- **Rebuilt 2026-10-13 from the private CV as it stood on 2026-10-12.** New against the 1.7.0
  copy: Research Interests rewritten in Tony's own prose; a new section, *Research Computing and
  AI-Assisted Development*; the publication list audited against NCBI, with PMIDs linking to
  PubMed; grant amounts removed and a note naming the Principal Investigator; an *In Press*
  entry for the kisspeptin calcium-events paper (*J Neuroendocrinol*, accepted 2026-10-07); a
  pending grant submission no longer listed; footer `Tony DeFazio`, dated `10/12/2026`
  (`10/14/2026` at 1.10.3, which corrected the Physiol 578 and 592 lecture lines; `10/19/2026`
  since 1.10.5, which moved every citation link from Symplectic to PubMed). The
  private source is now generated from the Elements export by `td-resume/cv/apply_elements_fixes.py`
  rather than corrected by hand, which narrows the warning below without removing it: the
  corrections are re-applied on each build, but the published copy still moves only when someone
  runs `make_public_cv.py` and deploys.
- **⚠ IT WILL GO STALE SILENTLY, AND NOTHING HERE WILL NOTICE.** At 1.7.0 the private source was
  `defazio_cv_2026a` plus four hand-applied corrections: degree fields (BS Physics, PhD Biology),
  PhD advisor (John P. Walsh), a duplicated book chapter removed, and the Physiol 578 lecture
  count for 2026-27. **All four defects live in Elements records, not in the document** — the
  duplicate chapter is records `id=2560231` (deleted there) and `id=396247` (kept); the lecture
  range is a Teaching Activity record; the degree fields and advisor are absent from Elements
  altogether. **The next CV generated from Elements will have all four defects back**, and will
  disagree with this published copy on a date nobody picks. The durable fix is in Elements.
  `td-resume/cv/README.md` has the token-level diff.
- **`defazio@umich.edu` remains in the header, and Tony ruled on 2026-12-06 that it stays.**
  `robots.txt` allows all crawlers, so it is indexable and scrapable by design. Asked directly
  whether to take it out, he answered "Leave it in." Until that date this entry claimed the
  address was "a decision, not a side effect", which was more than the record supported: the
  handoff that published the CV described the added line as replacing the U-M address rather than
  sitting beside it, and `NEXT_SESSION.md` §3a was opened on 2026-09-09 precisely because he had
  never been told it stayed. He has now been told, shown the argument for removing it, and ruled.
  §3a carries the evidence and the one condition that would reopen it.
- **Every link in it goes to PubMed, since 1.10.5.** Until then 646 of its `/URI` annotations
  pointed at `umich.elements.symplectic.org`, baked in by Elements and resolving for nobody outside
  U-M. td-resume now points each citation at the paper on PubMed and drops the link from talks
  and posters with no PubMed record: 461 links, all to `pubmed.ncbi.nlm.nih.gov`, measured with
  `strings site/cv.pdf | grep '/URI'`. The one remaining "Symplectic" in the file is the
  producer name in its XMP metadata (`Symplectic Ltd.`), which is not a link.

### The resume link, added 1.10.0 (2026-10-13)

The masthead links **Resume (PDF)** to `/resume.pdf`, ahead of the CV. What that link asserts,
and what will make it wrong:

- **It is Tony's technical resume, and it is not built here.** td-resume builds it as
  `out/technical.pdf` from `variants/technical.md` (td-resume `main`, commit `62b2871`); this repo
  holds a copy. 2 pages, letter, no JavaScript, MD5 `af8efda4b736da148783fd43403c0cd9` (rebuilt 2026-12-12 for 1.19.2
  from td-resume branch `mni`: the 2026 paper as published, the Igor suite as 2000-2024 with no
  line count; the 1.10.3 copy was `2f57f162…`). Unlike the CV there is no generator in this repo, so **a resume rebuilt in td-resume does
  not reach the site until someone copies it in and deploys.** Do not hand-edit the PDF.
- **It is the electrophysiology-led cut**, made from the variant written for one lab with the
  lab-specific material and the location line removed. Tony, 2026-10-13: "the ephys leading
  resume is fine for now". A software-led cut may replace it.
- **It carries no student names.** Checked against the same private list as the CV, with a
  control: 0 of 15 in the extracted text, `DeFazio` found by the same matcher. Named PIs and
  published co-authors are there on purpose.
- **It states unpublished lab figures, by Tony's decision.** The paired loose-patch and imaging
  recording counts, the sentence marked *(unpublished)*, and the in-progress segmentation
  comparison had not been public before this page. td-resume and this session both raised it
  before publication; Tony approved the page as built.
- **Its lecture line agrees with the CV's since 1.10.3**: 42 lectures by 10 faculty, 12 of them
  Tony's. Until then it said "18 lectures per academic year", which was his total across three
  courses.
- **Every link in it goes to Tony's own sites, GitHub, Zenodo or NCBI**, and one is
  `tonydefazio.com/cv.pdf`. If the CV moves, the resume's link breaks with it.

### The paper link, added 1.17.0 (2026-12-03)

The footer's **Publications** column links **Kisspeptin calcium events (PDF)** to
`/jne-2026-kisspeptin-calcium.pdf`, and a `.cite` block of fine print above the colophon carries
the full citation and the license. This is the first third-party-published document the site
serves; `cv.pdf` and `resume.pdf` are Tony's own documents, and the rules are not the same.
What that link asserts, and what will make it wrong:

- **It is the publisher's version of record, byte-for-byte and unmodified.** 15 pages, PDF 1.7,
  595.276 × 782.362 pt, no JavaScript, not encrypted, MD5
  `860e7a636cdabaed93fce51ad1f82098`, 5,642,113 bytes. Produced by Wiley's own
  typesetting chain (`Arbortext Advanced Print Publisher` / `Acrobat Distiller 20.0`), not by
  anything in this repository. **There is no generator for it and there must not be a
  hand-edit** — "unmodified" is a term of the license, not a preference.
- **Hosting it is legal because the article is CC BY 4.0, and only because of that.** The
  article's own first page carries the notice: "This is an open access article under the terms
  of the Creative Commons Attribution License". Crossref records the version of record under
  `http://creativecommons.org/licenses/by/4.0/`, effective 2026-10-27. Copyright stays with the
  authors: © 2026 The Author(s), published by John Wiley & Sons Ltd on behalf of British
  Society for Neuroendocrinology. **Tony being first author is not the permission** — Wiley
  publishes it, and CC BY is what lets anyone redistribute it, Tony included.
- **CC BY 4.0 requires attribution and a statement of the license, so the `.cite` block is not
  decoration.** Remove or truncate it and the site is redistributing the paper outside its
  license terms. It names all five authors, the journal, volume, issue, article number and
  year, the DOI, the PMC record, the copyright line, and links
  `https://creativecommons.org/licenses/by/4.0/` by name. **Do not trim it for layout.**
- **The citation is**: R. Anthony DeFazio, Christian R. Burgess, Laura L. Burger, Amanda G.
  Gibson and Suzanne M. Moenter, "Arcuate kisspeptin neurons display two types of calcium
  events: Regulation by sex, gonads, and senktide," *Journal of Neuroendocrinology* 38, no. 11
  (2026): e70298, doi:10.1111/jne.70298. PMID 42935294, PMC13711095. Funded by the Eunice
  Kennedy Shriver National Institute of Child Health and Human Development. Checked against the
  PDF's own first page, not against a metadata record.
- **The URL is load-bearing outside this repository and must not move.** A resume prepared in
  td-resume cites this address rather than the PMC copy, which is why the file is named for the
  journal, year and subject rather than for anything that could be renumbered. If it ever has to
  move, the old path needs a redirect, not a deletion.
- **It is 5.4 MB, and still the largest single thing in `site/`** — though no longer twelve
  times the rest of the site, which is what this bullet said until 1.18.0 added two more papers.
  §1 gives the arithmetic now rather than a multiple. It costs nothing until clicked — a PDF
  fetched on click is a navigation, not a subresource, so the no-network-requests claim in §1
  still holds.
- **It is not in `sitemap.xml`**, the same decision as `/cv.pdf` (`NEXT_SESSION.md` §8).

### The two Journal of Neuroscience papers, prepared 1.18.0 (2026-12-04)

The footer's **Publications** column also links **Kisspeptin dynamic clamp (PDF)** to
`/jneurosci-2019-kisspeptin-dynamic-clamp.pdf` and **Kisspeptin GABA transmission (PDF)** to
`/jneurosci-2014-kisspeptin-gaba.pdf`, and a second `.cite` block above the colophon carries both
citations and their license. They follow the calcium paper's pattern, **but the license evidence
is weaker and that difference is the point of this entry.** What those two links assert:

- **Both are the publisher's versions of record, byte-for-byte and unmodified.** Downloaded from
  `jneurosci.org`, both PDF 1.4, 585 × 783 pt, not encrypted, `Creator: XPP` — the Society for
  Neuroscience's own typesetting chain, not anything in this repository.
  - `jneurosci-2014-kisspeptin-gaba.pdf` — **13 pages**, MD5
    `b08245a7fbc4e1cf42ba105afec2f84a`, 2,414,089 bytes.
  - `jneurosci-2019-kisspeptin-dynamic-clamp.pdf` — **14 pages**, MD5
    `42b1c3eebccbb06b7f47ec4685f6aed1`, 2,315,459 bytes.
  **There is no generator for either and there must not be a hand-edit** — "unmodified" is a
  term of the license, not a preference.
- **`file(1)` reports the 2014 paper as 7 pages and is wrong.** `pdfinfo` says 13, and the
  article's own page range 16296–16308 says 13. Check page counts with `pdfinfo` (§2).
- **Both carry JavaScript, which the calcium paper does not.** `pdfinfo` reports
  `JavaScript: yes` for both; `pdfinfo -js` shows what it is — a handful of
  `app.launchURL(...)` calls on link annotations, so that clicking an ORCID, a lab URL or a
  `mailto:` in a reader opens it. Nothing is fetched when the PDF is served, and the page itself
  still runs no JavaScript. **Recorded because §1's claim is about the page, not about the
  documents it serves, and the distinction had not been written down.**
- **Hosting them rests on Crossref's license record, not on the papers themselves.** Neither
  prints a Creative Commons notice anywhere in its 13 or 14 pages — grep the extracted text and
  there is no match for "creative commons", "license" or "open access". Each prints only a
  copyright line: "Copyright © 2014 the authors 0270-6474/14/3416296-13$15.00/0" and
  "Copyright © 2019 the authors". **So the page-one evidence that made the calcium paper
  straightforward does not exist here.** Crossref records, for both DOIs, a license on the
  version of record (`content-version: vor`) at
  `https://creativecommons.org/licenses/by-nc-sa/4.0/` — effective 2015-06-03 after a 182-day
  delay for the 2014 paper, and 2020-05-27 after a 222-day delay for the 2019 one. Both
  effective dates are years past. Re-queried 2026-12-04 at
  `https://api.crossref.org/works/<doi>`.
- **The journal's own rights page says something different, and this repository names the
  stricter reading rather than the convenient one.**
  `https://www.jneurosci.org/content/rights-permissions`, updated December 2025, states that
  material published 2010–2014 is licensed CC BY-NC-SA **3.0 Unported**, and that articles
  published 2015–2025 sit under an SfN exclusive license for six months and are then available
  under **CC BY 4.0**. So for the 2014 paper the two sources disagree on the license *version*,
  and for the 2019 paper they disagree on whether NonCommercial and ShareAlike apply **at all**.
  **CC BY-NC-SA 4.0 is used for both**: it is what the publisher machine-asserts for the version
  of record, and it is the more restrictive of the two candidates in every respect. Both sources
  are named in the `.cite` block so a reader can see the disagreement rather than take this
  repository's word for it.
- **Tony being an author is not the permission**, exactly as for the calcium paper. The license
  is.
- **NonCommercial is a condition the calcium paper does not carry, and Tony has ruled that this
  site satisfies it.** Asked on **2026-12-04** whether he considers tonydefazio.com
  non-commercial, so that the two papers can be served under CC BY-NC-SA, he answered
  **"Yes, non-commercial"** — relayed through the td-resume session that put the question to
  him. **That is a judgment, not a measurement.** NonCommercial turns on the purpose of the
  site; the author of these papers is also its owner, so his reading of that purpose is the
  right evidence, but it is a reading. Creative Commons defines NonCommercial as not primarily
  directed toward commercial advantage or monetary compensation, and the argument on the other
  side is real: this site serves a CV and a resume and exists in part to attract paid
  employment, and these two papers were added while a job application was citing them.
- **The ruling is conditional, and this is where a future session will look for the condition.**
  It rests on the site having no advertising, selling nothing, taking no payment and running no
  analytics, all of which is true today. **If any of that changes, these two copies have to come
  down** — the fix is to stop serving them and link PMC instead, never to reword the citation.
  Nothing checks this automatically. The ruling settles whether NonCommercial is satisfied; it
  settles nothing about *which* license governs, and the Crossref-versus-policy-page
  disagreement above stands unchanged.
- **ShareAlike imposes nothing on the rest of the site**, because redistribution is verbatim and
  nothing here is a derivative work. What it does impose: **no additional restrictions on the
  copies** — no DRM, no extra terms, no paywall, no login — and the license must be named and
  linked, which the `.cite` block does.
- **The citations are** (both read off each PDF's own first page, not off a metadata record):
  - Richard A. DeFazio, Carol F. Elias and Suzanne M. Moenter, "GABAergic Transmission to
    Kisspeptin Neurons Is Differentially Regulated by Time of Day and Estradiol in Female Mice,"
    *The Journal of Neuroscience* 34, no. 49 (3 December 2014): 16296–16308,
    doi:10.1523/JNEUROSCI.3057-14.2014. PMID 25471569, PMC4252544.
  - R. Anthony DeFazio, Marco A. Navarro, Caroline E. Adams, Lorin S. Milescu and Suzanne M.
    Moenter, "Estradiol Enhances the Depolarizing Response to GABA and AMPA Synaptic
    Conductances in Arcuate Kisspeptin Neurons by Diminishing Voltage-Gated Potassium Currents,"
    *The Journal of Neuroscience* 39, no. 48 (27 November 2019): 9532–9545,
    doi:10.1523/JNEUROSCI.0378-19.2019. PMID 31628184, PMC6880461.
- **The bylines differ between the two papers and are not normalized.** The 2014 paper prints
  "Richard A. DeFazio"; the 2019 paper prints "R. Anthony DeFazio", and its third author as
  "Caroline E. Adams". Attribution under the license is to the authors **as the work names
  them**, so the inconsistency is reproduced on purpose. PubMed's abbreviated author list is not
  a source for this; it gave "Charlotte E. Adams" to the session that prepared the change, and
  that is wrong.
- **The 2019 issue number is 48, not 47.** PubMed's summary record gives no issue; the PDF's
  first line (`39(48):9532–9545`) and Crossref both say 48.
- **The 2014 paper prints Tony's U-M correspondence address** in its text and in a link
  annotation. **Redacting it is not an option** — the license requires the copies be
  unmodified. The 2019 paper prints the senior author's address, a third party's, under the same
  constraint. **Tony ruled on 2026-12-04: publish both.** Asked whether merging should publish
  his U-M address on this domain, given that the license forbids editing the PDF and that the
  senior author's address is in the 2019 paper, he chose "Yes, publish both": the addresses are
  already public at the publisher and at PMC. **That ruling is about the papers and nothing
  else.** `NEXT_SESSION.md` §3a — whether the same address stays in the published CV header — was
  a separate question, and was deliberately not read across from this one. It was put to him on
  its own terms and answered on **2026-12-06: "Leave it in."** See §3a, now settled, for the
  evidence he was shown and for the one thing that would make it live again.
- **Both URLs are load-bearing outside this repository and must not move.** A cover letter and
  resume prepared in td-resume cite these addresses rather than the PMC copies, which is why the
  files are named for the journal, year and subject. If either has to move, the old path needs a
  redirect, not a deletion.
- **Neither is in `sitemap.xml`**, the same decision as `/cv.pdf` and the calcium paper.
- **Deployed 2026-12-04 as 1.18.0**, version ID `8e355490-673d-4623-93b0-ba330578d127`. Both
  URLs answered 200 with `application/pdf`, byte-identical to `site/`, on the apex and `www`.
  See `DEPLOYED.md` 1.18.0.

**If any of the surviving claims change, the page is stale.** Nothing checks this automatically.

The card sentences are **paraphrase, not quotation**, with one deliberate exception — checked
against the live sites on 2026-08-26, none appears verbatim on the site it describes except
the Murderboard's "Draft, attack, repair, re-attack, deliver", which is that site's own
section heading and is quoted on purpose. The short chips also match (`teaching demonstrator`,
`browser raster viewer`, `11 roles`). Otherwise treat the sentences as this page's words about
those projects, not as those projects' own words.

## 4. Known gaps

- **No inbound links.** The single biggest reason `kernel.tonydefazio.com` was never indexed
  (`colonel_kernel/docs/archive/NEXT_SESSION-history-2026-08-24.md`). This page fixes the
  *internal* half — the five sites now have a common parent — but the apex itself still needs
  an inbound link from somewhere real (a UMich page, a GitHub profile README) before search
  engines will care. Submitting `sitemap.xml` to Google and Bing is the other half.
- **The destinations do not link back here.** Adding a parent link to each site's footer
  would close the loop; that is five separate repositories and five separate deploys —
  `short-course`, `colonel_kernel`, `no_peak`, `bugarach`, `murderboard`. (It was already
  "five" when there were four destinations, which was wrong then and is right now by
  accident. Recount it if a sixth lands.)
- **DEPLOY GATE: `draughtsman` is a private repository.** The card links to
  `github.com/syncytium2/draughtsman` and the colophon says "All six repositories are public".
  Both were false until the repo was flipped. **CLEARED 2026-09-03** — measured, not assumed.
  This is the "went false rather than stale" class from `DEPLOYED.md` §1.5.0, caught before
  shipping rather than after.

  **Check it the way a visitor would, not the way an owner can.** `gh repo view … --json
  visibility` answers while authenticated as the owner, and an owner can see a private repo;
  the question that matters is whether an anonymous request reaches it. Those are different
  questions and only one of them is the reader's:

  ```bash
  curl -s -o /dev/null -w '%{http_code}\n' https://github.com/syncytium2/draughtsman   # want 200
  ```

  Credit to `murderboard-7a` for the general form: a probe that answers confidently about
  something it cannot actually see is the same defect whether it is an authenticated
  visibility check or a `curl` that does not run JavaScript (see §3, the `Born` stamps). Both
  return a clean answer to a question you did not ask.
- **Nothing detects a stale claim.** See §3. `bugarach` has a `site-staleness.yml` workflow
  that is the model if this ever earns one.

## Licence

Page content © 2026 Richard Anthony DeFazio. Each linked project is under its own licence.
