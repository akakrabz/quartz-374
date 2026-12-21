# CS/ECE 374 notes site (archived)

Course notes for **CS/ECE 374 A — Algorithms and Models of Computation** (University of Illinois, **Fall 2026**), built with [Quartz 5](https://quartz.jzhao.xyz). The semester is over: the site is **archived** and no longer updated.

The notes follow Jeff Erickson's *Models of Computation* and *Algorithms* chapter by chapter, with a concept glossary, proof templates, reviews, worked problems, a practice bank, the course's practice exams, labs and homework worked out, summaries of Erickson's other lecture notes, and a lecture-by-lecture log.

## Layout

```
content/                      the notes (Markdown; also opens as an Obsidian vault)
  index.md                    home page
  0-toolkit/                  notation, proof templates, the big picture, reviews, rubrics, errata
  1-models-of-computation/    Part 1: one page per chapter of Models of Computation
  2-algorithms/               Part 2: one page per chapter of Algorithms, plus solved exercises
  3-homework-and-exams/       practice exams, labs and homework, worked out
  4-lecture-notes/            Part 3: Erickson's lecture notes outside the two books
  5-lecture-log/              what each lecture covered (Fall 2026, plus Fall 2025 recordings)
  concepts/  problems/  practice/
quartz/                       Quartz itself (custom styles in quartz/styles/custom.scss)
quartz.config.yaml            site configuration (quartz.config.default.yaml is Quartz's default, read by the loader)
quartz.ts                     Explorer ordering by file name
Dockerfile, docker-compose.yml   self-hosting
HOWTO-cs374.md                build, preview and hosting details
```

## Build

Requirements: Node ≥ 22, npm ≥ 10.9.

```bash
npm ci
npx quartz plugin install --from-config   # first time on a fresh clone
npx quartz build --serve                  # http://localhost:8080
```

`npx quartz build` alone writes the static site to `public/`. Hosting (Docker/Portainer or any static web server): see [HOWTO-cs374.md](HOWTO-cs374.md).

## License

Quartz is MIT-licensed (`LICENSE.txt`). The notes summarize Jeff Erickson's books and lecture notes (CC BY 4.0 / CC BY-NC-SA 4.0) in our own words.
