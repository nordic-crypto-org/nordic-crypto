# Nordic Crypto – source search, December 2026

Status: candidate list for editor review. Nothing has been written to D1, nothing added to `sources.json`, nothing committed or pushed, and nobody has been contacted.

Checked 2026-12-02 from the box. The live catalogue was read (read-only) from the public endpoint https://nordiccrypto.no/api/v1/sources.json (1,043 news sources and 44 event sources), together with the committed `sources.json` snapshot (1,042 + 43), `data/podcasts.json` and `data/talks.json`. Candidates were compared by domain and feed URL against all of these, and against `research/source-proposals-2026-11.md`. Feeds were parsed with Python `xml.etree`. robots.txt was checked with `urllib.robotparser` for `NordicCryptoBot` and `*`. Event pages were dry-parsed with this repo's own `events.jsonld_events()` / `events.ics_events()` (read only, nothing written).

Rows go into D1 per `docs/sources-d1.md` (`tools/d1_review.py add-source …`) once the editor approves. That step has not been taken.

## Summary

| # | Candidate | Feed / URL | Kind | Verdict |
|---|---|---|---|---|
| 1 | Nkom – Norwegian Communications Authority (NO) | https://nkom.no/aktuelt/rss.xml | news `rss` (Regulator) | Recommend |
| 2 | AMLA – EU Anti-Money Laundering Authority (EU) | https://www.amla.europa.eu/node/19/rss_en | news `rss` (Regulator) | Recommend |
| 3 | Bitcoin Beyond 66, Bodø (NO) | https://bitcoinbeyond66.com/ | event `jsonld` | Recommend |
| 4 | BTCHEL 2027 event page / iCal (FI) | https://btchel.com/event/btchel-2027/ (iCal: https://btchel.com/events/list/?ical=1) | event `jsonld` | Recommend (replaces the manual step on `btchel`) |
| 5 | Svenska Bitcoinföreningen (SE) | https://www.bitcoinforeningen.se/feed/ | event `rss` (keyword-filtered) | Recommend |

---

## 1. Nkom – Nasjonal kommunikasjonsmyndighet

- URL: https://nkom.no/aktuelt
- Feed: https://nkom.no/aktuelt/rss.xml (valid RSS 2.0, 10 items, newest 1 Dec 2026 08:03 GMT). The feed is advertised in a `<link>` tag on https://nkom.no/aktuelt.
- Type: Regulator. Norway, Norwegian (Bokmål and Nynorsk).
- Why relevant: Nkom regulates Norwegian data centres. On 1 Dec 2026 it published «Straumforbruk til utvinning av kryptovaluta kartlagt» (https://nkom.no/aktuelt/straumforbruk-til-utvinning-av-kryptovaluta-kartlagt): Nkom and NVE estimate that about 44 % of data-centre electricity in Norway in 2025, around 1.5 TWh, went to crypto mining. On 9 Nov 2026 the government announced a licensing scheme for data centres, and says data centres doing crypto activity will not count as socially useful (regjeringen.no press release id3192054). This makes Nkom a primary source on Norwegian crypto mining. Neither Nordic Crypto nor Kryptonytt has an Nkom source.
- robots.txt (https://nkom.no/robots.txt): only `/files/` is disallowed, so the feed is allowed for NordicCryptoBot and `*`.
- Terms: Norwegian public authority. I found no terms restricting the feed. Only headline, link and date are used.
- Note: most Nkom items are about telecom. A keyword filter is needed, and the default crypto keywords plus `match_extra` below should be enough.
- Proposed payload (`--kind news`):
```json
{"id": "nkom", "name": "Nkom (Norwegian Communications Authority)", "country": "NO", "kind": "Regulator", "url": "https://nkom.no/aktuelt", "feed": "https://nkom.no/aktuelt/rss.xml", "type": "rss", "paywall": false, "enabled": true, "status": "ok (10 items, newest 2026-12-01: crypto-mining power use mapped)", "verified": "2026-12-02", "coverage": "national", "language": "Norwegian", "match_extra": ["kryptovaluta", "kryptoutvinning", "utvinning av kryptovaluta", "datasenter"], "method": "rss"}
```
- Verified: 2026-12-02.

## 2. AMLA – Authority for Anti-Money Laundering and Countering the Financing of Terrorism

- URL: https://www.amla.europa.eu/news-media/news-articles_en
- Feed: https://www.amla.europa.eu/node/19/rss_en (valid RSS 2.0, 30 items with pubDate, newest 30 Nov 2026).
- Type: EU regulator (Frankfurt). English.
- Why relevant: AMLA is the new EU AML/CFT authority, which coordinates national AML supervisors and will directly supervise a set of high-risk cross-border financial entities, which may include CASPs. Crypto is one of its stated strategic priorities ("Crypto Action Plan for 2026 and beyond", 15 Sep 2026). On 7 Oct 2026 it published its AML/CFT priorities for the MiCA review (staking/lending, DeFi, unauthorised stablecoins). On 30 Nov 2026 it published standards for a common EU suspicious-transaction reporting format that include crypto-asset service datasets. Norway and Iceland follow through the EEA, and SE/DK/FI directly. This complements the ESMA and EBA feeds added in November.
- robots.txt (https://www.amla.europa.eu/robots.txt): allowed for NordicCryptoBot and `*`.
- Terms (https://www.amla.europa.eu/legal-notice_en): "Reproduction for non-commercial purposes of information and documents from the Authority's website is authorised without prior permission … provided that you acknowledge AMLA as the source". We only show headline, link and date with the source named. Logo use isn't covered, so use no logo or ask first.
- Proposed payload (`--kind news`):
```json
{"id": "amla", "name": "AMLA (EU Anti-Money Laundering Authority)", "country": "EU", "kind": "Regulator", "url": "https://www.amla.europa.eu", "feed": "https://www.amla.europa.eu/node/19/rss_en", "type": "rss", "paywall": false, "enabled": true, "status": "ok (30 items with pubDate, newest 2026-11-30)", "verified": "2026-12-02", "coverage": "national", "language": "English", "match_extra": ["crypto-asset", "crypto", "CASP", "MiCA", "stablecoin", "DeFi", "travel rule"], "method": "rss", "note": "Legal notice allows non-commercial reproduction with source acknowledgement. Logo use not covered."}
```
- Verified: 2026-12-02.

## 3. Bitcoin Beyond 66 (event source)

- URL: https://bitcoinbeyond66.com/
- Type: `jsonld`. The home page has one schema.org `Event`: «Bitcoin Beyond 66», 14 Aug 2027 09:00–18:00 +02:00, Stormen Konserthus, Storgata 1B, 8006 Bodø, organiser «Beyond 66 AS». This repo's `jsonld_events()` returns exactly that event.
- Language/country: English site, Norway.
- Why relevant: a new Norwegian bitcoin-only conference (400–600 attendees expected). Confirmed speakers listed include Torbjørn Bull Jensen (K33), Christopher Bendiksen (CoinShares) and Morten Søberg (Bitcoin Policy Institute Norway). The organiser checks out in the Norwegian business register: BEYOND 66 AS, org.nr. 937 025 211, registered 2026-01-23 in Bodø, NACE "Kongress-, messe- og utstillingsvirksomhet" (data.brreg.no). It isn't in `data/events.json` or the event sources.
- robots.txt (https://bitcoinbeyond66.com/robots.txt): `User-agent: *` / `Allow: /`.
- Terms: no terms page found. We only read public structured event data and link to the organiser.
- Its Meetup group (https://www.meetup.com/bitcoin-beyond-66/, 7 members, no events) adds nothing.
- Proposed payload (`--kind event`):
```json
{"id": "bitcoin-beyond-66", "name": "Bitcoin Beyond 66 (Bodø)", "country": "NO", "city": "Bodø", "url": "https://bitcoinbeyond66.com/", "type": "jsonld", "trusted": true, "organiser": "Beyond 66 AS", "enabled": true, "status": "ok (one Event in JSON-LD on the home page: 2027-08-14, Stormen Konserthus; checked 2026-12-02)"}
```
- Verified: 2026-12-02.

## 4. BTCHEL 2027 – machine-readable event data (event source)

- Current state: source `btchel` points at https://info.btchel.com/index.html with status "no JSON-LD … researcher adds next edition manually". BTCHEL 2027 isn't in `data/events.json`.
- New URL: https://btchel.com/event/btchel-2027/. This WordPress "The Events Calendar" page has a schema.org `Event`: «BTCHEL 2027», 10 Sep 2027 08:00 +03:00 to 11 Sep 2027 17:00 +03:00, Cable Factory (Kaapelitehdas), Helsinki. This repo's `jsonld_events()` returns it with the correct offset.
- Alternative: the site-wide iCal feed https://btchel.com/events/list/?ical=1 (text/calendar, 1 VEVENT, `DTSTART;TZID=Europe/Helsinki:20270910T080000`). It survives across editions, but `ics_events()` ignores `TZID` today and returns 08:00 +02:00, which is one hour off. Use the JSON-LD page unless `ics_events()` learns TZID.
- Type: event. Finland, English.
- Why relevant: BTCHEL is "the Nordic Bitcoin Conference" and the largest bitcoin event in the region. This removes the manual step.
- robots.txt (https://btchel.com/robots.txt): only WooCommerce and admin paths are disallowed.
- Terms (https://btchel.com/terms-and-conditions/): these are attendee terms from 21 Events Oy (content ownership, recording). Nothing in them covers reading public event metadata, and we don't reproduce content.
- Proposed payload (`--kind event`, new id so the existing row stays untouched):
```json
{"id": "btchel-2027", "name": "BTCHEL 2027 (Nordic Bitcoin Conference, Helsinki)", "country": "FI", "city": "Helsinki", "url": "https://btchel.com/event/btchel-2027/", "type": "jsonld", "trusted": true, "organiser": "BTCHEL (21 Events Oy)", "enabled": true, "status": "ok (Event JSON-LD: 2027-09-10/11, Cable Factory; checked 2026-12-02). Per-edition URL; iCal alternative https://btchel.com/events/list/?ical=1 has TZID Europe/Helsinki."}
```
- Verified: 2026-12-02.

## 5. Svenska Bitcoinföreningen (event source, RSS)

- URL: https://www.bitcoinforeningen.se/
- Feed: https://www.bitcoinforeningen.se/feed/ (valid WordPress RSS, 20 items, newest 30 Nov 2026; earlier items are 6 Jul 2026 «Göteborg Bitcoin Meetup, den 9:e juli» and 4 May 2026 «Symposium 2026 i Stockholm»).
- Type: association (events and commentary). Sweden, Swedish.
- Why relevant: Sweden's oldest bitcoin association. The existing Stockholm Meetup group (`swedish-bitcoin-meetups`) says it runs "in collaboration with" it. The feed announces events outside Stockholm that no current source covers: Göteborg meetups, Varberg, Norrköping, Öland, Les Femmes Orange and the yearly Symposium. It also posts policy pieces such as «Bitcoin i Sveriges valutareserv». Volume is low (about 1 post a month).
- robots.txt (https://www.bitcoinforeningen.se/robots.txt): only WooCommerce and admin paths are disallowed. Note that the site returned "Access Forbidden" to a browser-like curl UA but HTTP 200 to the NordicCryptoBot UA.
- Terms: no terms page found.
- Proposed payload (`--kind event`, same pattern as `bien-norge-arrangementer`):
```json
{"id": "bitcoinforeningen-se", "name": "Svenska Bitcoinföreningen (RSS)", "country": "SE", "url": "https://www.bitcoinforeningen.se/feed/", "type": "rss", "trusted": false, "organiser": "Svenska Bitcoinföreningen", "keywords": ["meetup", "symposium", "träff", "evenemang", "konferens"], "enabled": true, "status": "ok (20 items, newest 2026-11-30; event posts e.g. Göteborg Bitcoin Meetup 2026-07-09)", "method": "WordPress RSS; only items with an event keyword and a future date are kept."}
```
- Optional: the same feed could also be a news row (`kind: "Association blog"`, `type: "rss-all"`), like `bpi` for Norway.
- Verified: 2026-12-02.

## Considered and dropped

- Europol newsroom (https://www.europol.europa.eu/rss.xml): valid feed and robots allow it. But the legal notice says material "may be used for private purposes. For use, reproduction or transmission for purposes other than private use, please request permission". Dropped. Ask Europol first if wanted.
- Computer Sweden (https://computersweden.se/feed/): valid feed, but robots.txt disallows it for `*` and NordicCryptoBot. Dropped.
- Sveriges Radio Ekonomiekot (https://public-api.sr.se/rss/ekonomiekot): valid, but every item is just titled "Ekonomiekot" (hourly bulletins), so keyword filtering can't work. SR's text RSS has been discontinued.
- BIS (bis.org RSS, e.g. https://www.bis.org/doclist/all_pressrels.rss): valid and allowed, but there is no feed for the Innovation Hub Nordic Centre. The general BIS feeds are mostly Basel Committee and macro research. Not added.
- arXiv API (export.arxiv.org): robots.txt is `Disallow: /` for all agents. Dropped.
- Kryptouutiset.net: /feed/ returns HTML, and the operator is unclear.
- Nordic Blockchain Conference 2027 (https://www.nordicblockchain.com/conference-2027, 26–27 May 2027, Stockholm): no JSON-LD on the page. The NBA Luma calendar (`luma-nordic-blockchain`) is already a source. Add the conference by hand.
- KTH CHAINS / Academic Nordic Blockchain Workshop (https://chains.proj.kth.se/): no feed, and its events run through Luma.
- NVE, Forbrukertilsynet, Finans Norge: valid feeds and robots allow them, but no crypto items in the current feeds. Nkom covers the crypto-mining angle.
- Carried over from November, still awaiting editor decision: Teknisk Ukeblad (https://www.tu.no/?lab_viewport=rss) is still not in the catalogue.
