# CLAUDE.md — bench-lab repo

## What this repo is
- Repair and test bench documentation: SOPs, case studies of broken things I fix (or fail to), helper scripts, bench PC notes.
- Owner is a software engineer learning board-level repair: explain the electrical reasoning, not just the steps.
- Home IoT lives in `iot-lab`; car work in `garage-lab`.

## Layout
- `case-studies/YYYY-MM-DD-<kebab-name>.md` — one device/fault each, from `templates/case-study-template.md`; indexed in `README.md`
- `sop/<kebab-name>.md` — repeatable procedures, from `templates/sop-template.md`; indexed in `sop/README.md`
- `docs/img/<doc-name>-<n>.jpg` — photos referenced from docs (cropped, no serials)
- `<doc>.pdf` next to a finished case study or SOP — the copy for sharing, listed beside the `.md` in the index. Regenerate with `scripts/md2pdf.py`
- `docs/pdf-src/<case-study>.md` — finalized-report source for a closed case study's PDF (each step with its result). The case study `.md` stays the working log; when a case closes, write the report here and build the PDF from it. SOP PDFs are built straight from the SOP `.md`
- `private/` — gitignored: serial stickers, receipts, raw photos before cropping
- `scripts/` — helper scripts (SMART checks, GPU burn-in, serial logging)
- `bench-pc/` — the bench workstation build and config
- `tools.md` — bench tool inventory (models, ranges, notes)
- `SAFETY.md` — rules that apply to every procedure

## Rules
- Safety notes on every SOP or case study that involves mains, heat (iron/hot air), batteries or a bench supply.
- No seller names, order numbers, serial numbers, emails or addresses in files or photos. Originals go in `private/`.
- Record measurements with units and probe orientation (red/black); measure before changing anything.
- "Normal" values or specs that aren't confirmed are marked UNVERIFIED, with the source if any.
- Never power a device under test before its unpowered checks are logged in the case study.

## Before finishing a task
- Update the case study's measurement log and status; link new docs in `README.md` / `sop/README.md`
- Effortful debugging → case study; repeatable procedure → SOP
- Summarize what changed and what to measure or test next
