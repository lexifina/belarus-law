# How this repository was made (Belarus)

Source: ETALON-ONLINE (https://etalonline.by/), National Centre of Legislation and Legal Research of the Republic of
Belarus. For each act, `https://etalonline.by/document/?regnum=<regnum>` gives the text in force and the list of
editions (`#versionList`: the day each edition applies from and the register number of the amending act). Each edition
is `?regnum=<regnum>&q_id=&date=<YYYY-MM-DD>&rnList=<amending regnum>&history=0` (`date=original` for the original
text). Only pages shown without registration are read. Fetching follows the site's robots.txt (Crawl-delay: 5): one
request at a time, 5 seconds apart, backing off on 429/5xx and stopping on 403.

`tools/build_etalon.py` fetches every edition, keeps the article text (headings, table of contents, editorial notes and
the signature are dropped), and appends one commit per edition with `git fast-import`. No model writes or alters legal
text; the code is deterministic. The scripts were written by Claude Code under Lexifina's direction.

Held back: future editions (not yet in force). No OCR: every text is HTML.

An earlier first build (30 October 2026, current texts from pravo.by only, no dated history) was never published; this
build replaces it and the placeholder.

## Decrees and edicts of the President; laws ETALON shows in demo mode only (from December 2026)

ETALON-ONLINE shows most decrees and edicts, and some laws, in demo mode (text for subscribers only), so their
editions are not freely available. They are taken from the National Legal Internet Portal (pravo.by), one request at a
time:

- register card `https://pravo.by/document/?guid=3961&p0=<REGNUM>`: kind, date, number, Дата вступления в силу and the
  amending acts;
- text `https://pravo.by/document/?guid=3871&p0=<REGNUM>` (current control state). Never amended: one commit,
  `Kind: original`, dated by the card's in-force day. Amended: one commit, `Kind: consolidation`, the current text,
  dated by the in-force day of the latest amending act (its own card; where the card gives none, its official
  publication day, and `In-force-basis` says so). Laws are split into articles as above; decrees and edicts without
  articles are one file, `tekst.md`, annexes (approved regulations) included;
- no HTML text: the official publication, as PDF with the publisher's text layer (no OCR): the per-act file
  `/upload/docs/op/<REGNUM>_*.pdf`, or the act's block (its heading to the next act's heading) in the printed
  Национальный реестр section file `/pdf/<year-issue>/<file>.pdf`; `Kind: original`, `Text-source: publisher PDF text layer`;
- a few texts come from Internet Archive copies of the old pravo.by pages (`Source-copy: web.archive.org (pravo.by)`),
  dated as above by the latest amending act the copy lists.

Unamended laws with a pravo.by text are taken from pravo.by too (identical to ETALON's single edition). Acts with no
free text anywhere (for example decrees of the Supreme State Council of the Union State) are not included.
