# CS/ECE 374 notes site — how to build, preview and host

This folder is a **Quartz 5** site (`quartz.config.yaml`, `quartz.ts`, `content/`, `quartz/styles/custom.scss`) — the same setup as the ECE 329 site. The notes are plain Markdown with Obsidian-style wikilinks and callouts, so `content/` also opens directly as an Obsidian vault.

The site is **archived** (Fall 2026 is over). The verification scripts, figure generators and writing specs that produced it were removed at archival; they remain in the git history.

## 1. Build and preview

Requirements: Node ≥ 22, npm ≥ 10.9, internet access for the two install steps.

```bash
cd quartz-374
npm ci                                    # Quartz's own dependencies
npx quartz plugin install --from-config   # clones + builds the plugins listed in quartz.config.yaml, writes quartz.lock.json
npx quartz build --serve                  # http://localhost:8080  (rebuilds on save)
```

`npx quartz build` alone writes the static site to `public/`; add `-c $(nproc)` to parse with every core. Plain `npx quartz plugin install` only reinstalls from `quartz.lock.json`, which git does not track, so on a fresh clone it prints a warning and installs nothing — the build then fails with `Could not resolve "./.quartz/plugins"`. Use `--from-config` as above (or `npm run install-plugins`, which is what the Docker builder runs).

## 2. Hosting

### Docker / Portainer (what `docker-compose.yml` does)

Two services, exactly as for the 329 site:

- **builder** (`node:22-bookworm`) clones `https://github.com/akakrabz/quartz-374.git` into a volume, checks `master` every `SYNC_INTERVAL` (300 s), and rebuilds whenever the branch moves. It builds into a staging folder and swaps it in, so a failed build leaves the previous site serving (on the very first deploy there is no previous site).
- **web** (`nginx:1-alpine`) serves the built site on **port 8374** with the one rewrite rule Quartz needs.

Deploy: Portainer › Stacks › Add stack › paste `docker-compose.yml` (or `docker compose up -d`), and point the reverse proxy for the site's host at port 8374. Publishing is then just `git push`. Needs Docker Compose ≥ 2.23.1 (inline `configs.content`).

### Any static web server

Quartz emits `page.html` files but links to them **without** the extension, and folders with a trailing slash. The server must try `$uri`, then `$uri.html`, then `$uri/`:

```nginx
location / {
    try_files $uri $uri.html $uri/ =404;
}
error_page 404 /404.html;
```

Opening `public/index.html` from disk (file://) does not work — search, graph and previews fetch JSON over HTTP. `configuration.baseUrl` in `quartz.config.yaml` is `notes.vops.ch/374` (used only for the sitemap and social previews). External requests at page load: Google Fonts and jsdelivr (KaTeX CSS); analytics are off.

## 3. Layout

```
content/index.md                       home
content/0-toolkit/                     notation, proof templates, the big picture, reviews (Ch 1–5, Ch 6–9, algorithms, the whole course), the algorithms cheat sheet, NP-hardness moves, how exams are graded, errata
content/1-models-of-computation/       Part 1: one page per book chapter (01-strings … 09-nondeterministic-turing-machines)
content/2-algorithms/                  Part 2: one page per book chapter (01-recursion … 12-np-hardness) and its solved exercises (01-recursion-exercises …)
content/3-homework-and-exams/          the course's own problems worked out: Midterm 1, Midterm 2 and final practice tests, a short-question review set, labs 6a–12b, homework write-ups HW6–HW9 and HW11, the HW10 study guide
content/4-lecture-notes/               Part 3: one info page per Erickson lecture note not in the books (01 … 13, 98, 99, a … j)
content/5-lecture-log/                 what was covered in class: one page per lecture day (`YYYY-MM-DD.md`), the Fall 2025 recordings in `fa25/`, and a hub (`index.md`)
content/concepts/                      glossary pages
content/problems/                      worked exam-style problems
content/practice/                      practice bank (hub, easy/medium/hard and topic lists, one page per chapter)
```

The Explorer orders files by name (numeric prefixes), see `quartz.ts`; titles stay clean.

## 4. Writing conventions (for any later edits)

- **Chapter pages** keep the book's `##` section headings (`## 4.5 NFA to DFA: the subset construction`) — other pages link to those anchors.
- **Math**: `$…$` inline, `$$…$$` on their own lines (prefixed with `> ` inside callouts). No macros (the vault must render in Obsidian); inside tables use `\lvert…\rvert` and `\mid`, never a bare `|`.
- **Links** with full paths: `[[1-models-of-computation/04-nondeterministic-automata#45-nfa-to-dfa-the-subset-construction|§4.5]]`, `[[concepts/fooling-sets]]`. Inside tables escape the pipe: `[[concepts/dfa\|DFA]]`. Aliases must be unique across the site.
- **Callouts**: `definition`, `key`, `template`, `recipe`, `trap`, `exam`, `intuition`, `proof` (folded with `-`), `derivation`, `example`, plus the standard Obsidian ones; the practice pages add `easy`, `medium`, `hard`, `hint`, `solution`. Styles in `quartz/styles/custom.scss`. Never a blank line inside a callout.
- **Figures** are inline SVG blocks (`<figure class="cs-fig">…</figure>`, one line, no blank lines inside). Strokes use `currentColor` and the variables `--accent`, `--accent2`, `--hi`, `--muted`, `--paper`, so dark mode works. The generators that wrote them are in the git history (`tools/figs_*.py`).
