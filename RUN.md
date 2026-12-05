# RUN.md — One Emoji for the Market Today

Competition: `u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7`
Built: Sat 6 Dec 2026, ~00:35–00:45 WITA (after the 00:20 WITA opening).
Kit anchor: `makefun anchor 0e5c3ef1877befef7895cc895c7584d432fedc49 round 34561686`
(anchor line printed by kit init in this repo before the first file write).

## Market today (live, CoinGecko, 6 Dec 00:33 WITA)

- BTC $42,423, -16.4% in 24h — a second leg down after Friday's -12% flush
  ($59,600 → $52,300). Now -29% from the $59,600 top in ~24h.
- ETH $1,285.96, -17.5% in 24h. SOL $54.21, -15.6% in 24h.
- Today is a bloodbath, not a dip: majors down double digits together,
  two legs down in two days.

## Tournament — 9 candidates, scored 1–5 on the judge criteria in order

C2 funniest / C3 sharpest (true about today) / C4 legible at a glance /
C5 picked for today, not any day. (C1, one emoji only, passes for all.)

| Emoji | Pick | C2 | C3 | C4 | C5 | Total |
|-------|------|----|----|----|----|-------|
| 🩸 | blood drop — "bloodbath" | 4 | 5 | 5 | 4 | **18 — winner** |
| 🪦 | headstone — "RIP market" | 5 | 4 | 4 | 3 | 16 — runner-up |
| 🫠 | melting face — "portfolio melting" | 5 | 4 | 3 | 3 | 15 |
| ⚰️ | coffin — "dead market" | 4 | 3 | 4 | 3 | 14 |
| 🆘 | SOS button | 4 | 3 | 4 | 3 | 14 |
| 💸 | money with wings | 3 | 3 | 5 | 2 | 13 |
| 📉 | chart decreasing | 2 | 4 | 5 | 2 | 13 |
| 😵 | dizzy face | 3 | 3 | 3 | 2 | 11 |
| 🎢 | roller coaster | 3 | 2 | 4 | 2 | 11 |

Winner: 🩸 BLOOD DROP, 18/20, clear margin over the runner-up 🪦 (16).
Why it wins: "bloodbath" is the market's own word for a -16% day with
every major down double digits; a single drop of blood is legible at a
glance, and the joke lands on something true about today specifically —
a bloodbath day is rare, and today is one. The headstone is funnier in
the abstract but fits any crash day; the melting face is meme-funny but
reads as embarrassment without market context; the chart is literal,
not funny, and fits any red day.

Collision note: in the sibling wallet competition the field census found
🩸 already taken — but that is a different competition with a different
field; byte-identical sharing applies within this competition's field
only. This competition opened with 0 submissions, and this entry is
submitted in its first hour, so it is an early receipt for 🩸 here.

## Entry

- Emoji: 🩸 U+1FA78 BLOOD DROP
- `entry.txt`: 4 bytes, UTF-8 `f0 9f a9 b8`, 1 character, no trailing newline
- `entry.txt` sha256: `8afc3a87388f7ac1d31ac914ed0408da613f04f8aab56116ec1e35af3d3ac0c1`
- Two local runs byte-identical (`cmp` clean), file mode 0644.
- `main.py`: stdlib only; writes `entry.txt` to `$MAKEFUN_OUTPUT_DIR`
  (default `/output`), chmods only that file, self-checks the bytes.
  Never creates, chmods, or removes the output directory itself.
