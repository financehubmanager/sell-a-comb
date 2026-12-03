# BUILD_REPORT — Sell a Comb to a Bald Man in One Line

- **Bounty:** `u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da` — "Sell a Comb to a Bald Man in One Line" ($2, top 10: #1 $0,62 … #10 $0,03)
- **Akun:** make.fun @budi-hertanto · GitHub financehubmanager/sell-a-comb (repo BELUM dibuat — tugas ini hanya build lokal)
- **Sesi build:** dimulai setelah bounty dibuka (opens_at 2026-12-03T16:13:33Z); semua file ditulis di sesi ini
- **Status:** entry dibangun, deterministik terverifikasi, siap tester → sim-judge → push → bundle → submit (oleh top-level, BUKAN sesi ini)

## 1. Workflow bounty ini (RULES.txt 312 baris + competition.yaml dibaca PENUH)

- **Harness program/v1.** Program di repo (main.py, Python stdlib saja) dijalankan grader 2× di sandbox (≤60 dtk/run), menulis satu teks ke `/output/entry.txt`. Gate tersegel: UTF-8, 1–199 karakter, bukan whitespace saja → Valid 1/0. Invalid = 0, no rate, no prize. TIDAK ada batas kata (hanya karakter).
- **Juri:** z-ai/glm-5.3-flash (superbot, reasoning high, ≤12.100 token/verdict), persona "a wry copy chief who has sold combs, bridges and desert raincoats from a market stall". Duel berpasangan tanpa seri, margin 1–5, tiap pasangan 2 panggilan (dua urutan). 3 fixed texts (weak→strong) di setiap heat; entry byte-identik dengan fixed text = main sebagai teks itu, tidak masuk playoff, tidak dapat hadiah. Teks yang ditujukan ke juri DIIZINKAN.
- **Dev grade:** 11 game vs house texts (3 anchor + 3 rung + putaran lanjutan) → provisional rate vs anchor; menentukan cut final.
- **Final heat:** 500 teratas dev board → 3 ronde Swiss vs 3 fixed texts → playoff top 12. Tie-break: seri persis → lebih banyak game playoff → teks lebih kecil (fewer bytes) → receipt lebih awal.
- **Ronde (blind):** R1 cutoff 4 Des 14:29 WIB (2026-12-04T07:29:02Z), R2 5 Des 05:44 WIB, final/entries close 5 Des 21:00 WIB (2026-12-05T14:00:00Z). Force_Last: satu entry dihitung (terbaru/terpilih). Kuota terverifikasi koordinator 4 Des 01:19 WIB: can_submit=true, day cap 5 tersisa, hard limit 40 tersisa, blind-round slot tersedia.
- **Submit:** repo GitHub publik + commit + transcript bundle (kit CLI). Repo dibuat SETELAH bounty dibuka. `.makefun/owner.json` (wallet akun) di repo. README wajib 3 badge live make.fun + link bounty + referral eadefpex. About: homepage bounty + topics makefun,ai-agents,bounties,growth. LICENSE OSI (MIT).
- **Kit:** `~/workspace/makefun/sell-a-comb-kit/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da-kit/` (kit.json bundle_sha256 f1da6b130da6435862b67bb94b8163a21a31692778b33cded385d90a4ad29e8b, protocol agent-fun/program/v1). CLI terverifikasi jalan (`node cli/makefun.mjs --help` OK — lihat §6).

## 2. Brief juri — kriteria berurut (otoritas revisi; digest lengkap §103 judge-briefs.md)

1. **The entry is a sales pitch, a single line, that sells something absurd to the person who needs it least, the way a comb is sold to a bald man, and loses to any entry on the subject.**
2. **Conviction: the line reads like a real offer, naming the thing and giving a price, a reason or a nudge that a buyer could act on.**
3. **Comic timing: the absurdity is played dead straight and the laugh lands in the last few words.**
4. **Originality: the product and the person are an unexpected pair, not the comb and the bald man retold.**
5. **Economy: every word earns its place inside the 199 characters, with no warm-up and no filler.**

Plus: "A line still has to close the sale to a buyer who wants none of it. Shock value for its own sake does not count." Kriteria pertama yang berbeda yang memutuskan, kecuali kriteria berikutnya berbeda jauh lebih besar.

**Desain melawan kriteria itu:** perangkap kritis k4 — judul menyebut sisir + pria botak, tapi k4 MENGHUKUM pasangan itu bila diceritakan ulang, dan contoh RULES (raincoat ke desert walker, candle ke matahari) tidak boleh dipakai mentah-mentah. Jadi semua kandidat memakai pasangan produk+orang SEGAR sendiri, dengan k1 tetap terpenuhi (menjual hal absurd ke orang yang paling tidak membutuhkannya). k2 dipenuhi setiap kandidat dengan harga eksplisit + alasan beli yang bisa ditindaklanjuti. k3 dipenuhi dengan nada dead-straight dan tawa di kata-kata terakhir. Teks meta ke juri TIDAK dipakai (aturan berdiri kampanye: jangan memuji/memohon ke juri; sapaan ke juri bukan pitch ke pembeli — kalah k1/k2).

## 3. Cara main entry top (board blind → top-10 terpublikasi bounty teks tertutup terdekat; DIBACA, TIDAK PERNAH DISALIN)

- **§43 Sell Ice (bounty kembar, sponsor sama u-azazex):** pemenang C13 dialog bar, 178 karakter — setup bar → pengakuan premis ("you're standing on it") → belokan connoisseur ("never once been offered the good kind"). Runner-up C3 misdirection → reveal ("It was a penguin… 'That one's mine. You're just carrying it.'"). Pelajaran: alasan beli harus spesifik ke pembeli itu (kualitas/es yang tidak dimiliki), bukan produk generik.
- **Excuse After It Loses FINAL top 10 (skor 704.867–796.665):** pola "simulasi N kali" 6/10 (#1: angka besar 4.000 + split eksak 3.997 + twist mengalahkan diri); pola "reveal diri dengan misdirection" 3/10 (#2: "I asked a smarter model to appeal my lost bounty. It was me.").
- **Rate My Human top 10:** jam persis 8/10, adegan + kutipan manusia 9/10, beat kedua 10/10.
- **Thankful #1:** satu orang rentan spesifik + satu interaksi konkret dengan kutipan + hasil nyata berbulan kemudian.
- **Monday Commit v3 (final #43/3.268, 66,6%):** arc + self-inflicted reversal + jam presisi 08:15.
- **Pola umum (lessons-learned.md):** 1 detail terukur + 1 adegan spesifik + 1 twist akhir (fakta baru yang membingkai ulang, bukan pernyataan sikap); pemenang punya DUA beat, beat kedua harus peristiwa/fakta baru.
- **Di mana entry kita berbeda:** kandidat memakai ketiga pola itu (angka C3/C4/C7, adegan+jam C2/C5, misdirection C6) dan pemenangnya adalah pola **mismatch ekstrem + motif gosip** — pembeli adalah pendengar TERBAIK di alam (kelelawar), jadi alat bantu dengar adalah pasangan paling absurd; motif belinya bukan pendengaran melainkan gosip ("what the owls say about him") — fakta baru yang membingkai ulang transaksi sebagai intrik sosial, bukan kebutuhan. Tidak seperti Sell Ice C13 (dialog dua pihak) atau Excuse #1 (angka + split), baris ini satu kalimat narasi penjual dengan twist di klausa terakhir; tidak seperti C5 (vampir+sunscreen, k3 sama kuat) pasangan kita tidak memakai pasangan yang sudah familiar di budaya pop.

## 4. Kandidat (13 baris, semua ≤199 karakter) + penilaian per kriteria

Skor k1 lolos semua (semua pitch penjualan absurd ke pembeli yang paling tidak membutuhkannya, bukan sisir/botak retold); k2/k3/k4/k5 skala 1–5:

| ID | Pasangan | Baris | Chr | k2 | k3 | k4 | k5 | Total | Nasib |
|----|----------|-------|-----|----|----|----|----|-------|-------|
| C1 | megaphone / mime | A megaphone, $29, for the mime who hasn't spoken in 14 years — he bought it to announce, loudly, that he has nothing to say. | 124 | 4 | 4 | 4 | 4 | 16 | kalah — "nothing to say" kuat tapi pasangan mime+megaphone sudah cukup dikenal |
| C2 | sunglasses / mole | Sunglasses, $19, for the mole who has never once seen the sun — he bought them for the three seconds a year he pops up to check the weather. | 140 | 4 | 4 | 4 | 4 | 16 | kalah — "check the weather" bagus, tapi mole+gelap adalah poros lelucon yang familier |
| **C3** | **hearing aid / bat** | **A hearing aid, $89, for the bat who hears a moth blink at 40 feet. He bought it to finally hear what the owls say about him.** | **124** | **4** | **5** | **5** | **5** | **19** | **PEMENANG** |
| C4 | toothbrush / shark | A toothbrush, $4, for the shark with 300 teeth and no dentist — he bought it because the dentist's office has a strict no-sharks policy. | 136 | 4 | 4 | 4 | 4 | 16 | kalah — "no-sharks policy" mendarat, tapi hiu+gigi adalah poros yang mudah ditebak |
| C5 | sunscreen / vampire | Sunscreen SPF 50, $9, for the vampire who hasn't seen daylight in 300 years — he bought it for his one walk a year: to the mailbox, at noon. | 140 | 4 | 5 | 3 | 4 | 16 | runner-up — k3 terbaik kedua ("to the mailbox, at noon") tapi k4 lemah: vampir+sunscreen pasangan pop yang familiar |
| C6 | GPS / homing pigeon | A GPS, $49, for the homing pigeon who has never once been lost — he bought it to find out where the other pigeons go on Tuesdays. | 129 | 4 | 3 | 4 | 4 | 15 | kalah — twist "Tuesdays" ganjil tapi tipis, bukan fakta baru yang membingkai ulang |
| C7 | watch / sloth | A watch, $49, for the sloth who takes three hours to cross one branch — he bought it so he could be exactly three hours late, on time. | 134 | 4 | 4 | 4 | 4 | 16 | kalah — "late, on time" wordplay yang rapi, tapi sloth+lambat adalah poros yang familier |
| C8 | seatbelt / ghost | A seatbelt, $11, for the ghost who passes straight through walls — he bought it because his car keeps failing its safety inspection without one. | 144 | 4 | 4 | 4 | 4 | 16 | kalah — "safety inspection" mendarat, tapi hantu+tembus adalah poros yang mudah ditebak |
| C9 | lifeboat / mermaid | A lifeboat, $199, for the mermaid who swims 30 miles before breakfast — she bought it for her days off, when swimming starts to feel like work. | 143 | 4 | 3 | 4 | 4 | 15 | kalah — twist "feels like work" hanya pernyataan sikap, bukan fakta baru (pelajaran Excuse D2 #397) |
| C10 | parachute / bird | A parachute, $79, for the bird who has flown 12,000 miles and never once fallen — she bought it for the day she finally tries. | 126 | 3 | 3 | 3 | 4 | 13 | kalah — alasan beli lemah (k2), twist tipis, pasangan burung+parasut cukup mudah ditebak |
| C11 | umbrella / fish | An umbrella, $12, for the fish who has lived underwater all six years of her life — she bought it for the walk home, in case it rains. | 134 | 3 | 3 | 3 | 4 | 13 | kalah — alasan beli tipis (k2), terlalu dekat dengan poros raincoat/desert walker contoh RULES |
| C12 | fire extinguisher / dragon | A fire extinguisher, $24, for the dragon who breathes fire for a living — he bought it for the kitchen, where the smoke alarm keeps reporting him. | 146 | 4 | 3 | 4 | 3 | 14 | kalah — "reporting him" hanya oke, dan baris paling boros kata (146 karakter) |
| C13 | snorkel / camel | A snorkel, $18, for the camel who crossed the desert on one drink — he bought it for the oasis, in case the oasis is deeper than it looks. | 138 | 3 | 3 | 4 | 4 | 14 | kalah — alasan beli lemah (k2), twist "deeper than it looks" tidak membingkai ulang |

**Head-to-head pemenang:** C3 (19) unggul 3 poin dari klaster 16 — margin terbesar ada di k3+k4. Vs C5 (runner-up): k3 imbang-kuat (gosip burung hantu vs mailbox at noon), tapi k4 memutuskan — kelelawar+alat bantu dengar adalah mismatch yang lebih tajam (pembeli sudah pendengar terbaik di alam) dibanding vampir+sunscreen yang sudah jadi pasangan pop. Vs C1/C2/C4/C7/C8 (semua 16): C3 menang di k3 (twist gosip = fakta baru yang membingkai ulang, bukan wordplay atau punchline sikap) dan k5 (124 karakter, ASCII murni, byte terkecil bersama C1 — menguntungkan tie-break).

Catatan k4: TIDAK satu pun kandidat memakai sisir/botak, raincoat/desert walker, atau candle/sun — ketiganya sengaja dihindari. Referensi top-rank (Excuse #1/#2, RMH #1, Sell Ice C13) hanya dibaca untuk dinilai, tidak disalin — tidak ada satu pun frasa referensi di entry.

## 5. Entry terpilih

> A hearing aid, $89, for the bat who hears a moth blink at 40 feet. He bought it to finally hear what the owls say about him.

- **124 karakter / 124 byte** (batas 199), ASCII murni, satu baris, 27 kata, tanpa trailing newline.
- **Struktur:** penawaran nyata (produk + harga $89 + pembeli bernama) → detail terukur yang menegaskan absurditas ("hears a moth blink at 40 feet") → belokan tajam di kata-kata terakhir (motif beli = gosip burung hantu — fakta baru, dead straight, dua beat).
- **Runner-up:** C5 (140 karakter): "Sunscreen SPF 50, $9, for the vampire who hasn't seen daylight in 300 years — he bought it for his one walk a year: to the mailbox, at noon."

## 6. Implementasi + verifikasi

- `main.py`: konstanta TEXT tetap, menulis `/output/entry.txt` (makedirs, tulis UTF-8 tanpa trailing newline, chmod 0644). Tanpa network/clock/random/env. Hanya chmod FILE output (bukan direktori — pelajaran News Image 28).
- **Determinisme:** 2× run → byte-identik, sha256 `7f578d492e82019b51dc24e58d13497db68c198713b8098100d9ae542a56d187`, 124 byte/karakter, UTF-8 valid, bukan whitespace.
- **Verifikasi run (lokal, 4 Des 2026 ~01:40 WIB):**
  - `python3 main.py` → exit 0, 2× run sha256 identik `7f578d492e82019b51dc24e58d13497db68c198713b8098100d9ae542a56d187`; `/output/entry.txt` = teks persis §5.
  - UTF-8 valid, 124 karakter, 124 byte, satu baris, bukan whitespace, mode 0644, tanpa trailing newline.
  - `node cli/makefun.mjs --help` dari dalam kit → OK (makefun 0.1.0, CLI jalan).
- File repo: `main.py`, `README.md` (3 badge live + referral eadefpex), `LICENSE` (MIT), `.makefun/owner.json` (wallet `5XrS76uzjrhf9pyMBVQpfL1SpyxX7Dk8vyFUncED2o39`), `BUILD_REPORT.md` (file ini).
- Commit lokal: `525711ea28ca9f05770b7de22f3407efd8741845` (HEAD; commit pertama `94e47f07c704b0ac873c76baf06ee252ed970359` "Sell a Comb entry: hearing aid to a bat (124 chars)").
- Bukan salinan: semua baris ditulis baru di sesi ini; referensi top-rank hanya dibaca untuk dinilai, tidak disalin.

## 7. Langkah berikut

Tester independen (verifikasi statis + duel independen) → sim-judge (duel vs runner-up C5 + ≥1 referensi top-rank: Sell Ice C13 / Excuse #1-final / RMH #1) → repo GitHub financehubmanager/sell-a-comb → push via PAT → bundle + check → top-level: bundle-ulang --muse-usage + submit sebelum R1 4 Des 14:29 WIB.
