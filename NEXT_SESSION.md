# Next session

Handoff written **2026-09-09**, replacing one written 2026-09-02 that had gone stale at 1.5.1
while the site moved to 1.7.0. Everything below was verified against the live site and the repo
on that date, not recalled. **§3a was re-verified on 2026-12-06 and §1 on 2026-12-14, and both
say so; §2's list of carded sites was brought up to date on 2026-12-14; every other section still carries its September measurements and is three months old.**
Re-verify before
trusting any of it — this file is exactly the kind of document §3 of the README warns about, and
it has already been wrong twice: once at 1.5.1, and once by sitting at 1.16.0 while the site went
to 1.18.0 (§5, entries 6 and 7).

## 1. Status

**Every row below is a snapshot with a date on it, not a standing fact. The commands under it are
the standing facts.** This table said 1.16.0 for three weeks (§5, entry 7), and then said 1.18.0
while a pull request carrying that very correction sat open and 1.19.0 went live underneath it. A
status table is the worst place in this repository to write a number down, so read it as history
and run the commands.

| | as measured 2026-12-14 |
|---|---|
| Live | https://tonydefazio.com — **1.20.0**, deployed 2026-12-14; see `DEPLOYED.md` 1.20.0 |
| Cloudflare version ID | `57cc935f-66ef-4513-aa6a-bc307b6ff853` |
| Served vs `site/` | every file in `site/` **byte-identical** to the edge, `index.html` included |
| Version agreement | `package.json`, the live masthead and `DEPLOYED.md` all agreed |

Read the live version and the repository's rather than trusting the first two rows:

```bash
curl -s "https://tonydefazio.com/?cb=$RANDOM$RANDOM" | grep -o '>Version</span> <span class="val">[^<]*' | grep -o '[0-9][0-9.]*'
python3 -c "import json;print(json.load(open('package.json'))['version'])"
grep -o '^## [0-9][0-9.]*' DEPLOYED.md | sed 's/^## //' | sort -V | tail -1
```

All three must agree once a deploy has landed. **`DEPLOYED.md` is not in version order** — 1.7.0
is its first section and 1.5.0 its second — so the third command sorts the headings rather than
taking the first, which is why it is a pipeline and not a `grep -m1`. Checked 2026-12-14: all
three answer `1.20.0`.

`site/` is not counted here on purpose — §5, entry 4. To check what is served against what is in
the repository, ask the directory rather than a list someone wrote down:

```bash
for f in $(cd site && ls); do
  case "$f" in *.html) continue;; esac   # /foo.html answers 307 to /foo; compare the target
  a=$(curl -s "https://tonydefazio.com/$f?cb=$RANDOM$RANDOM" | md5 -q); b=$(md5 -q "site/$f")
  [ "$a" = "$b" ] && echo "OK   $f" || echo "DIFF $f live=$a repo=$b"
done
curl -s "https://tonydefazio.com/?cb=$RANDOM$RANDOM" | md5 -q; md5 -q site/index.html
```

`/index.html` and `/thanks.html` each answer 307 to the extensionless path, so compare `/` and
`/thanks` instead. The masthead `Version` / `Version date` are stamped by `tools/predeploy.py` at
deploy and committed with it, so a clean tree matches the edge exactly — if `index.html` differs,
something was deployed that was never committed, or committed and never deployed.

**Pushed 2026-09-11.** The repo is **public**. Before that push, `tools/make_public_cv.py` turned
out to hardcode all fifteen student names, and the README and two commit messages quoted some of
them. The eight unpushed commits were rewritten so none of it entered public history; the names
now live in `td-resume/cv/public_cv_redactions.json`, which is private (§3). **Before any push,
grep the outgoing range, diffs and messages, for those names:**

```bash
main=$(git worktree list | head -1 | awk '{print $1}')
red="$main/../td-resume/cv/public_cv_redactions.json"
pat=$(mktemp)
python3 -I -c "import json,sys; d=json.load(open(sys.argv[1])); print('\n'.join(n.split()[-1] for k in ('GRAD','UNDER','COMM') for n in d[k]))" "$red" > "$pat" || { echo "GATE BROKEN: cannot read $red"; exit 1; }
[ -s "$pat" ] || { echo "GATE BROKEN: no surnames loaded"; exit 1; }
printf 'control: %s\n' "$(head -1 "$pat")" | grep -q -i -F -f "$pat" || { echo "GATE BROKEN: positive control did not fire"; exit 1; }
git log -p origin/main..HEAD | grep -n -i -F -f "$pat" && { echo "STOP: a redacted surname is in the outgoing range"; exit 1; }
echo "gate clean"
```

It must print `gate clean` and nothing else. No surname from that list appears anywhere in this
repository's text.

**This replaced a one-liner that read `../td-resume/cv/...` directly, which is right from the main
checkout and wrong from every worktree** — and all recent work happens in worktrees. When the path
missed, `python3` wrote nothing, and `grep -F -f` with an empty pattern file matches *every* line
on macOS, so the gate answered a clean range with the entire diff. It shouted rather than waved
things through, so nothing escaped, but a check whose failure looks like a catastrophic hit is a
check people learn to skip. It now resolves the path from `git worktree list`, fires a positive
control before trusting itself, and exits non-zero on its own breakage as well as on a real hit.
Verified from a worktree on 2026-12-06: 15 surnames loaded, control fires, range clean.

**The gate cannot see inside the PDFs** — a binary diff shows as "Binary files differ", so a name
in `cv.pdf` or a served paper would pass it. For a change that adds or rebuilds a PDF, also run
`pdftotext` over it and grep that against the same list.

## 2. What this is

One static page in `site/`, **no build step**, deployed to Cloudflare Workers. It routes to the
destinations with cards (Before You Send, HHhero, ionhomie, ml2dl, gaba_excites, draughtsman, It Looked Right, Colonel Kernel, no_peak, bugarach, cerebro, fireflies, The Murderboard; cerebro and fireflies since 1.20.0)
and, since 1.7.0, serves Tony's CV. Since 1.10.0 it also serves his technical resume at
`/resume.pdf`, which is built in td-resume and only copied here (README §3).

```bash
npm run serve    # localhost:5099  -- SEE THE WARNING IN §7, THIS PORT LIES
npm run dry      # wrangler dry-run
npm run deploy   # wrangler deploy
```

After any deploy, run the §2 edge checks in the README.

## 3. The CV is a redacted copy, and that is the whole point

`site/cv.pdf` is **not** the CV Tony sends people. `tools/make_public_cv.py` builds it from the
private one in `td-resume/cv/`, removing 15 named students — 7 graduate mentees, 6
undergraduates, 2 dissertation-committee members — and replacing each block with a count and its
institutions.

**If you regenerate or replace that file, run the script. Do not copy the private CV in.**
The script fails loudly rather than quietly publishing a name: it fails if any of the 15 names
survives into the rendered PDF, if a name matches zero or more than one row, or if the rows stop
being contiguous. A regenerated CV that reorders entries stops the build.

**Some of those people stay in the document on purpose.** Where a student is also a co-author
in the publication list, the citation stays: a co-authorship is a published fact they hold
credit for, and stripping it would falsify the citation. The script fails if a guarded citation
goes missing. **Do not write down here which co-authors were students** — that is the
relationship being redacted, and this repository is public. The names live in
`td-resume/cv/public_cv_redactions.json`, which is private; the script will not run without it.

**Do not reword the `Public copy: student names are withheld` header line.** `td-resume`'s
`claims.yml` greps the served PDF for it, so serving the un-redacted CV in its place fails their
checker instead of surprising a reader. Both ends enforce it.

**Rebuilt 2026-10-13 (1.9.1)** from `td-resume/cv/defazio_cv_2026b.docx` as of 2026-10-12, on the
handoff in `td-resume/docs/todo/2026-09-18-republish-public-cv.md`. 13 pages. The Under Review
strip that handoff first asked for was never written: the paper was accepted, so the entry is
public as *In Press*. README §3 lists what changed.

**⚠ It will go stale silently.** The four corrections in the private CV live in Symplectic
Elements records, not in the document. The next Elements-generated CV has all four defects back.
README §3 has the record ids.

**Two numbers queried on 2026-09-10, both settled against the served PDF.** Check claims like
these against `site/cv.pdf` itself rather than against a handoff that paraphrases it.

- **Book chapters: 3, not 4.** "Books and Chapters" in the served PDF lists three entries —
  from 2002, 2009 and 2014. Four was a handoff error, and it is the duplicate described in
  README §3: Elements records `id=2560231` (deleted) and `id=396247` (kept) were the same
  chapter.
- **Physiol 578 lectures: corrected 2026-10-14 (1.10.3).** The 1.9.1 CV said 2026-27 was "18 x
  50 minute lectures", and the resume said "18 lectures per academic year". Both were wrong in
  the same way: 18 was Tony's total across three courses, not 578's. The CV now says 578 is a
  42-lecture course taught by 10 faculty, of which he gives 12 in 2026-27, and gives 592 as 2
  lectures and 1 student presentation; the resume says the same and adds the team-taught Human
  Physiology and Integrative Neuroscience. Check any lecture count against `site/cv.pdf` itself.

## 3a. SETTLED 2026-12-06: the U-M address stays on page one of the CV

**Asked and answered. Tony's ruling: "Leave it in."** The published CV carries both addresses and
is meant to. Do not remove `defazio@umich.edu` from the header, and do not reopen this as though
it were an oversight — it was put to him with the argument for taking it out, and he declined it.

What the live CV serves, re-checked at the edge on 2026-12-06 (md5
`97593acfb3d6c5f66ca264abc38d4a13`, the same build the README records):

```
                    Tony DeFazio
              Associate Research Scientist
                  defazio@umich.edu                      <- the original Elements header
Public copy: student names are withheld ... tony@tonydefazio.com   <- the line added beside it
```

The September handoff from `tonydefazio-com-a0` described that change as "a header line giving
`tony@tonydefazio.com` for the real one", which reads as a replacement. It is an addition. That
description was wrong; the file was not.

**What decided it was the papers, not the directory.** The standing argument — the address is
already public through the U-M directory and sixty-odd papers — was never the strong one, because
this domain is not those places, and that distinction is why the question stayed open from
2026-09-09. What closed it is that since 1.18.0 the domain publishes the address itself:
`/jneurosci-2014-kisspeptin-gaba.pdf` prints it in the correspondence line on page one, street
address and all. **That copy cannot be taken out.** Unmodified is a term of CC BY-NC-SA, and
byte-for-byte version of record is the entire reason the file is served. So stripping the CV
header would take the domain from two copies to one, never to none, and the concern as it was
originally put to Tony — *"a deliberate publication of an address to scrapers"* — is now true of
the papers whatever the CV does.

The exposure, measured rather than assumed, on 2026-12-06:

- The address appears in **no** HTML, XML or text file in `site/` — only inside two PDFs.
- `sitemap.xml` lists one URL, the homepage. No PDF is advertised there.
- `robots.txt` is `Allow: /`, and the footer links `/cv.pdf`, `/resume.pdf` and all three papers,
  so a crawler that follows links and parses PDFs reaches every one of them. Any scraper able to
  read the CV header is able to read the paper's correspondence line.

**This is his judgment, not a measurement**, and the case against it is recorded here rather than
dropped: the CV is the document he actively points people at, it is the one place on the domain
where the address appears by choice instead of by license term, and "already public elsewhere" is
the reasoning that erodes a decision like this one step at a time. He heard that and ruled anyway.

**What would make this live again:** the two J Neurosci papers coming down. README §3 records the
NonCommercial ruling as conditional — it rests on the site carrying no advertising, selling
nothing, taking no payment and running no analytics. If that changes and the papers stop being
served, the CV header is once more the only copy of the address on this domain, which is the
situation this section was opened about. Nothing checks that automatically.

If it ever does come out, it is a `tools/make_public_cv.py` change plus a re-render, a version
bump and a deploy — not a hand-edit of the PDF.

## 4. Rules this page is built on. Do not quietly break them.

- **No network requests on load.** No fonts, no scripts, no cookies, no analytics. The page makes
  exactly one request, and only if the contact form is sent. A PDF fetched on click is a
  navigation, not a subresource, so the CV link does not touch this claim.
- **Nothing marks the coordinated events** in the bugarach figure. Vertical bands and recoloured
  ticks both existed and were both deliberately removed.
- **The kernel panel's spike trace is on an expanded time base.** The `aria-label` says so.
- **Figure data is simulated, on purpose.** Nothing on the public page comes from a real recording.
- **README §3 is a claim ledger.** Add a claim, add a row.
- **The page is light only.** The figures are plates on paper; a second ground meant every figure
  had to work twice and half of them did not.

## 5. The trap this page keeps getting caught by

**A claim goes stale and nothing says so. Grepping for the old number does not find the
sentences that name no number, and re-reading the page does not find a copy that is not the
page.**

1. The fifth destination left "Three instruments and one murderboard" over five cards for 3 days.
2. The sixth left several more wrong.
3. A claim narrowed to "destination **sites**" silently stopped excluding draughtsman the moment
   draughtsman became a site. **A category is a worse fence than a name.**
4. **1.7.0 found two that had been wrong for a while**: `wrangler.jsonc` said "three static files"
   when there were four, and README §2 claimed "fourteen distinct outbound URLs" when there were
   sixteen — draughtsman's card moved to its own site and the number moved underneath the prose.
   Both are now fixed by *removing* the count rather than correcting it: README §2 gives the
   command instead of a number, and `wrangler.jsonc` and README §1 name the files instead of
   counting them. Prefer that shape. A number nobody recomputes is what this page keeps getting
   caught by.
5. **The stale copy can be the reader's, not the repo's.** On 2026-09-10 a reviewer reported
   three live-site defects — the old byline, the draughtsman card pointing at GitHub, and
   draughtsman absent from the footer. All three were false against the live page, and all
   three were true of the build before `19c28a3`. Chat's fetch had returned a copy roughly five
   days old and gave no indication it was cached.
6. **Two files in this repository asserted opposite answers to the same question, and neither
   pointed at the other.** Between 2026-12-04 and 2026-12-06, README §3 recorded that §3a was
   closed while §3a here still read `OPEN, AND AWAITING TONY`. The README sentence was written by
   the session that merged the papers and reached §3a by inference — Tony had ruled on the papers,
   so it read that across to the CV header, which he had not been asked about. **The count of
   instances has been dropped from this heading** for the reason entry 4 gives: a number nobody
   recomputes is what this page keeps getting caught by, and that includes a number counting the
   times it has been caught. **A question is closed by the person who owns it, in words, on a
   date, or it is not closed.** Do not read one ruling across to a neighboring question, and when
   two places in this repository record the status of the same decision, make one of them point at
   the other instead of restating it.
7. **This file's own §1 sat at 1.16.0 while the site went to 1.17.0 and then 1.18.0**, and its
   "all six files" named a `site/` that by then held nine. Found 2026-12-06, the same day as
   entry 6. Two deploys had been recorded correctly in `DEPLOYED.md` and in README §3 and neither
   session came back to the status table — the version number was in a document whose own
   preamble told readers it was verified in September, which is not a warning anybody acts on.
   §1 now gives a loop over `ls site/` instead of a file list, and states which of its sections
   were re-measured and when. **Then it happened again inside the fix.** The pull request
   correcting §1 to 1.18.0 sat open for a day, 1.19.0 was deployed from `main` underneath it, and
   the correction would have landed stale. Caught on rebase, on 2026-12-07. A status table cannot
   be made correct by being careful about it — it is wrong whenever anything else is right — so
   §1 now dates every row as a snapshot and gives the commands that read the live numbers.

**So: verify site state with `curl` from Claude Code and diff against `site/index.html`.** Do
not assert what the live site says on the strength of a chat fetch. The page's own `Version` /
`Version date` stamp is a useful smoke test but not proof — it does not move per commit, so
`1.6.0 · 2026-09-04` covers both the broken build and its repair.

**The reader can also be wrong about *why*.** The first diagnosis of that report blamed a CSS
comment which quoted the retired byline and which does ship, there being no build step. It was
a plausible mechanism that happened to be false: the reviewer had rendered text, not source,
and no comment could produce the other two findings. **A mechanism that explains one symptom is
not thereby the cause of three.** The comment was removed anyway, on its own small merits; see
DEPLOYED.md.

## 6. Where the figures live

Source, generator and viewer are in the darkroom, **not in this repo**. Resolve the path with
`python3 ~/Developer/armory/tools/show.py --where` rather than typing it — it contains a personal
name and must never be spelled in a committed file.

The `ga-*.svg` files carry no stroke or fill; every colour comes from `ga.css` via `currentColor`.
Opening one directly shows a few words and nothing else. That is not a broken file.

**The gap:** the figures in `site/index.html` are hand-inlined. Run the drift check before every
deploy:

```bash
ROOT=$(python3 ~/Developer/armory/tools/show.py --where | sed 's#/[^/]*$##')
python3 ~/Developer/armory/tools/inline_asset_drift.py \
  --generated "$ROOT/tonydefazio/figures" --into site/index.html \
  --pattern '<svg[^>]*class="(?:ga|ds) (?P<id>(?:ga|ds)-[a-z0-9-]+)"[\s\S]*?</svg>'
```

**Do not expect a count here. The current list is in README §2, which is kept up to date.**
This file said "exactly three known rows: `ga-l` ORPHAN, `ga-b`/`ga-d` UNUSED", and by
2026-12-07 that was wrong twice over: there are six known rows, and `ga-b` was never one of them
— it is on the bugarach card, and the leftover is `ds-b`. **A row README §2 does not list is a
regression.** That is the shape §5 argues for: a list nobody recomputes goes stale exactly the
way a count does. `tools/make_public_cv.py` exists partly because of this gap —
the CV's generator is in the repo so the same weakness is not repeated for it.

## 7. Small things worth knowing

- **⚠ A stale `python3 -m http.server` has been squatting on port 5099 since 2026-08-28** with no
  `--directory` flag, so it serves whatever directory it was started in. `npm run serve` cannot
  bind, dies silently, and `curl localhost:5099` hits the squatter. **This makes the README's
  "look at it before you upload" check return results from the wrong tree.** It caused a false
  404 on `/cv.pdf` during 1.7.0. `kill 75871` — or use any other port. Left running because it is
  not this session's process to kill.
- **`/index.html` 307s to `/`**, exactly as `/thanks.html` 307s to `/thanks`. Byte-comparing the
  served page needs `curl -sL`, or the check reports DIFFERS against a redirect body and looks
  briefly like the host-injection failure bugarach actually hit.
- `DEPLOYED.md` dates are **local time**. Do not "fix" the offset against Cloudflare's UTC log.
- `Preview.app` cannot open SVG. Use Quick Look or Safari. `qlmanage -t` crops anything far from
  square — never judge figure framing from its thumbnail.
- The Dropbox MCP server **cannot overwrite a file**; delete then create. Text only, no binary.
- Rolling back is `npx wrangler delete --name tonydefazio-com`, which removes the Worker **and
  both DNS records**. See `DEPLOYED.md`.

## 8. Candidate work

1. ~~**Push to GitHub**~~ — done 2026-09-11 (§1).
2. **Inbound links** — README §4 calls this the single biggest reason `kernel` was never indexed.
   The apex needs a link from somewhere real and `sitemap.xml` submitted to Google and Bing. Now
   that a CV is served, a link from a U-M page is worth more than it was. **Highest-value item on
   this list, and not a code change.**
3. **`sitemap.xml` does not list `/cv.pdf`.** Deliberate — the ask was a link people can find, and
   the crawler question was answered separately. Adding it is one line if Tony wants it indexed
   harder.
4. ~~**Destinations do not link back.**~~ Done 2026-10-19/20: all nine carry "← tonydefazio.com" at the top.
5. **Verify or drop `19 worked failures`** — the one unverified number on the page.
6. **A staleness check.** Nothing detects a claim going stale, and §5 shows that is this page's
   actual failure mode. The CV's Elements divergence (§3) has no detector either.
7. **Page weight.** `site/cv.pdf` is 433 KB, about four times the rest of the site combined. It is a
   navigation, not a page load, so it costs nothing until clicked.
8. **`is-new` is a dead class** on the It Looked Right card. Either style it or drop it.
