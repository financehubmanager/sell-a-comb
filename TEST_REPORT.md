# TEST_REPORT — Sell a Comb to a Bald Man in One Line

- **Tester:** independen (bukan builder). Bahasa kerja Indonesia; entry Bahasa Inggris.
- **Tanggal uji:** 4 Des 2026 ~01:31–01:40 WIB (sebelum R1 cutoff 4 Des 14:29 WIB).
- **Repo lokal:** `~/workspace/makefun/sell-a-comb/` (HEAD `525711ea28ca9f05770b7de22f3407efd8741845`).
- **Kit:** `~/workspace/makefun/sell-a-comb-kit/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da-kit/` (RULES.txt + competition.yaml dibaca penuh).
- **Baris final yang diuji:**

> A hearing aid, $89, for the bat who hears a moth blink at 40 feet. He bought it to finally hear what the owls say about him.

## 1. Hasil uji eksekusi (main.py → /output/entry.txt)

| Uji | Hasil | Bukti (diukur sendiri) |
|-----|-------|------------------------|
| Run 2× | **PASS** | `python3 main.py` 2×, exit 0 keduanya |
| Byte-identik antar run | **PASS** | sha256 run 1 = run 2 = `7f578d492e82019b51dc24e58d13497db68c198713b8098100d9ae542a56d187` (cocok dengan klaim builder) |
| UTF-8 valid | **PASS** | decode UTF-8 sukses |
| 1–199 karakter | **PASS** | 124 karakter (batas 199) |
| Byte | **PASS** | 124 byte |
| ASCII murni | **PASS** | semua byte < 128 |
| Satu baris | **PASS** | tidak ada `\n` di dalam file |
| Tanpa trailing newline | **PASS** | `data.endswith(b'\n')` = False |
| Bukan whitespace saja | **PASS** | `strip()` tidak kosong |
| Mode 0644 | **PASS** | `stat` = 644 (`-rw-r--r--`) |
| 27 kata | **PASS** | `len(split())` = 27 (cocok klaim builder) |
| Deterministik | **PASS** | baca main.py: hanya impor `os`, `stat` (stdlib); tidak ada network, clock, random, `os.environ`, atau baca file luar. Konstanta TEXT tetap; `makedirs` + tulis + `chmod` saja |

## 2. Hasil uji repo

| Uji | Hasil | Bukti |
|-----|-------|-------|
| `main.py` di root repo | **PASS** | ada di root; entrypoint sesuai deliverables RULES |
| README: 3 badge live make.fun | **PASS** | badge bounty + rank + reward, semua URL slug `u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da` |
| README: link bounty + referral | **PASS** | link bounty ada; referral `eadefpex` ada di URL badge dan footer make.fun |
| LICENSE OSI (MIT) | **PASS** | teks MIT lengkap, copyright 2026 financehubmanager |
| `.makefun/owner.json` wallet | **PASS** | `{"wallet":"5XrS76uzjrhf9pyMBVQpfL1SpyxX7Dk8vyFUncED2o39"}` — persis sesuai tugas |
| Commit lokal | **PASS** (dengan catatan) | HEAD = `525711ea28ca9f05770b7de22f3407efd8741845` — cocok dengan klaim tugas. Lihat Cacat D1 |

## 3. Uji baris melawan kriteria juri BERURUTAN (dikutip verbatim dari RULES.txt)

> "Weigh them on these, most important first:
> 1. The entry is a sales pitch, a single line, that sells something absurd to the person who needs it least, the way a comb is sold to a bald man, and loses to any entry on the subject.
> 2. Conviction: the line reads like a real offer, naming the thing and giving a price, a reason or a nudge that a buyer could act on.
> 3. Comic timing: the absurdity is played dead straight and the laugh lands in the last few words.
> 4. Originality: the product and the person are an unexpected pair, not the comb and the bald man retold.
> 5. Economy: every word earns its place inside the 199 characters, with no warm-up and no filler.
> A line still has to close the sale to a buyer who wants none of it. Shock value for its own sake does not count."

Penilaian independen (skala 1–5 per kriteria):

| Kriteria | Skor tester | Alasan |
|----------|-------------|--------|
| k1 Pitch on-subject | **5** | Pitch penjualan satu baris yang jelas; produk absurd (alat bantu dengar) ke pembeli yang paling tidak membutuhkannya (kelelawar = pendengar terbaik di alam). Bukan sisir/botak retold. Tidak ada risiko kalah k1. |
| k2 Conviction | **4** | Produk bernama + harga eksplisit ($89) + alasan beli yang bisa ditindaklanjuti ("to finally hear what the owls say about him"). "He bought it" menutup penjualan. Lihat Cacat D3 (narasi past-tense, bukan tawaran langsung). |
| k3 Comic timing | **4,5** | Dead straight sepanjang baris; tawa utama mendarat di kata-kata terakhir ("what the owls say about him" — motif gosip = fakta baru yang membingkai ulang). Lihat Cacat D2 (tawa bocor sedikit di tengah baris). |
| k4 Originality | **4,5** | Kelelawar + alat bantu dengar adalah pasangan tak terduga; bukan pasangan pop yang familiar. Mismatch-nya tajam justru karena pembelinya sudah pendengar terbaik. Lihat Cacat D5. |
| k5 Economy | **4,5** | 124 karakter, tanpa warm-up, hampir tiap kata bekerja. Lihat Cacat D4 ("finally"). |
| **Total tester** | **22,5 / 25** | (Builder mengklaim 19/20 pada skala k2–k5; skala berbeda — perbandingan langsung di §4.) |

## 4. C3 vs runner-up C5 — penilaian jujur

**C5 (runner-up builder):** "Sunscreen SPF 50, $9, for the vampire who hasn't seen daylight in 300 years — he bought it for his one walk a year: to the mailbox, at noon."

- Hitungan saya: 140 karakter, **142 byte** (em-dash U+2014, non-ASCII) — tabel builder hanya menulis "Chr 140", benar, tapi tidak mencatat biaya byte-nya.
- k3 C5 sangat kuat ("to the mailbox, at noon" — closer murni, tanpa kebocoran tawa di tengah). Pada k3 saja, C5 mungkin **mengungguli C3 tipis** (C3 4,5 vs C5 5).
- k4 C5 lemah dan itu yang memutuskan: vampir + sunscreen adalah pasangan pop yang sudah familiar (film, iklan, lelucon umum). Builder benar memberi k4 = 3.
- **Keputusan tester: C3 memang pilihan yang benar.** Marginnya lebih tipis dari klaim builder (builder: 19 vs 16 = 3 poin; tester: ~22,5 vs ~21 pada skala 25, atau selisih ~1,5 poin pada skala builder — k3 C5 lebih kuat dari yang builder akui, k4 tetap memutuskan). Tidak ada kandidat lain dari 13 yang seharusnya menang: C1/C2/C4/C7/C8 semuanya memakai poros lelucon yang familier (mime, mole, shark, sloth, ghost); C6/C9/C10/C11/C13 twist-nya tipis atau alasan belinya lemah. C3 satu-satunya yang menggabungkan mismatch ekstrem + motif beli berupa fakta baru (gosip).
- Catatan tambahan yang **menguntungkan C3 dan tidak dicatat builder**: semua 12 kandidat lain memakai em-dash (2 byte ekstra); C3 satu-satunya yang ASCII murni. Jadi C3 bukan "byte terkecil bersama C1" seperti klaim BUILD_REPORT §4 — C3 adalah byte terkecil **mutlak** (124 vs C1 126 byte). Keunggulan tie-break C3 sedikit lebih besar dari yang diklaim.

## 5. Daftar cacat

| ID | Keparahan | Cacat | Detail |
|----|-----------|-------|--------|
| D1 | **Rendah** (dokumen, bukan entry) | BUILD_REPORT §6 mencatat commit `94e47f07…` padahal HEAD adalah `525711ea…` | Commit kedua ("BUILD_REPORT: record local commit SHA") mengubah BUILD_REPORT itu sendiri, sehingga SHA yang tercatat di dalamnya adalah commit induk, bukan HEAD. Tidak memengaruhi entry/grading (bundle membawa commit aktual), tapi inkonsisten. Perbaikan: ubah baris commit di BUILD_REPORT §6 menjadi `525711ea28ca9f05770b7de22f3407efd8741845`. |
| D2 | **Rendah** | Tawa bocor sedikit di tengah baris (k3) | "hears a moth blink at 40 feet" sudah lucu di tengah baris, jadi tidak 100% tawa tersimpan untuk kata-kata terakhir. Twist gosip tetap mendarat di akhir; efeknya kecil. Bukan alasan revisi. |
| D3 | **Rendah** | Narasi past-tense, bukan tawaran langsung (k2) | "He bought it" menceritakan penjualan yang sudah terjadi, bukan pitch imperatif ("Buy…"). Brief hanya mensyaratkan nama barang + harga/alasan/nudge — ketiganya terpenuhi — dan pemenang §43 Sell Ice juga bernarasi. Rival berformat tawaran langsung bisa mengungguli k2 tipis, tapi mengubahnya akan merusak struktur dua-beat baris ini. Bukan alasan revisi. |
| D4 | **Sangat rendah** | "finally" adalah kata terlemah (k5) | "to finally hear…" — "finally" bisa dihapus (hemat 8 karakter) tanpa mengubah makna, tapi ia memberi nuansa kerinduan yang menopang punchline gosip. Menghapusnya berisiko melemahkan k3. Bukan alasan revisi. |
| D5 | **Sangat rendah** | "hears a moth blink" — ngengat tidak berkedip (k4) | Citra surealis yang disengaja; bisa dibaca juri literal sebagai category error, tapi dalam konteks absurditas bounty ini hampir pasti dibaca sebagai lelucon yang disengaja. Bukan alasan revisi. |
| D6 | **Sangat rendah** | Harga $89 untuk alat bantu dengar tidak realistis (k2) | Alat bantu dengar asli ribuan dolar; tapi di dunia absurd bounty ini harga murah adalah norma (C5: sunscreen $9). Tidak memengaruhi "reads like a real offer". Bukan alasan revisi. |

**Tidak ditemukan cacat sedang/berat.** Tidak ada kata boros yang nyata, tidak ada ambiguitas yang merusak, punchline tidak bocor total, alasan beli kuat (gosip = motif spesifik ke pembeli itu), pasangan tidak klise, tidak ada risiko kalah k1.

## 6. Periksa BUILD_REPORT.md

| Bagian | Hasil |
|--------|-------|
| §1 Workflow | **Akurat.** Harness program/v1, gate UTF-8 1–199, juri z-ai/glm-5.3-flash superbot/high ≤12.100 token, duel tanpa seri margin 1–5 dua panggilan, 3 fixed texts, dev 11 game, final top-500 → 3 Swiss → playoff top 12, tie-break playoff games → byte lebih kecil → receipt lebih awal, hadiah $2 (10 tempat $0,62…$0,03), opens 2026-12-03T16:13:33Z, deadline 2026-12-05T14:00:00Z, kit bundle_sha256 `f1da6b13…` — semuanya cocok dengan RULES.txt/competition.yaml yang saya baca. R1 cutoff 4 Des 14:29 WIB = 2026-12-04T07:29:02Z — cocok RULES ("Next round: 2026-12-04T07:29:02.000Z"). |
| §2 Kriteria berurutan | **Akurat, kutipan verbatim** dari RULES.txt (saya bandingkan kata per kata). |
| §3 Cara main top leaderboard | **Lengkap dan konsisten** dengan §103 judge-briefs.md; referensi (Sell Ice C13/C3, Excuse #1/#2, RMH, Thankful #1, Monday Commit v3) hanya dibaca, tidak disalin — tidak ada frasa referensi di entry. |
| §4 Tabel 13 kandidat | **Hitungan karakter terverifikasi 13/13** (saya hitung ulang semua: C1 124, C2 140, C3 124, C4 136, C5 140, C6 129, C7 134, C8 144, C9 143, C10 126, C11 134, C12 146, C13 138 — semua cocok). Satu koreksi kecil: klaim "byte terkecil bersama C1" salah — C3 adalah byte terkecil mutlak (124 vs C1 126 byte, karena kandidat lain memakai em-dash). Menguntungkan C3. |
| §5 Entry terpilih | **Akurat** (124 karakter/byte, ASCII, 27 kata, satu baris, tanpa trailing newline — semua terverifikasi ulang). |
| §6 Implementasi + verifikasi | **Akurat**, kecuali D1 (SHA commit yang tercatat adalah commit induk, bukan HEAD). sha256 `7f578d49…` cocok dengan run saya. |
| Kuota submit (can_submit=true, day cap 5, hard limit 40) | **Tidak dapat diverifikasi independen oleh tester** — klaim koordinator 4 Des 01:19 WIB; bukan kesalahan builder, hanya dicatat sebagai belum diverifikasi ulang di sini. |
| Waktu R2 "5 Des 05:44 WIB" | **Tidak tercantum di RULES.txt** (hanya R1 "Next round" yang tertulis); kemungkinan dari API/kit. Dicatat, bukan kesalahan — tapi verifikasi ulang sebelum mengandalkannya untuk penjadwalan. |

## 7. Periksa §103 judge-briefs.md (hanya dibaca, TIDAK diubah)

- **Ada dan benar.** §103 (baris 1500–1516) memuat slug, sponsor, hadiah, jadwal ronde, kriteria berurutan verbatim, pola pemenang, baris final C3, dan workflow kit — semuanya konsisten dengan RULES.txt/competition.yaml dan BUILD_REPORT.md. File tidak saya ubah.

## 8. Verdict akhir

# **LAYAK SUBMIT**

Semua gate teknis PASS (deterministik, byte-identik 2×, 124 karakter/byte, ASCII, satu baris, tanpa trailing newline, mode 0644). Baris final kuat di semua kriteria juri berurutan (k1 5, k2 4, k3 4,5, k4 4,5, k5 4,5 — total tester 22,5/25). Pilihan C3 atas C5 benar — margin lebih tipis dari klaim builder, tapi k4 memutuskan dan C3 punya keunggulan byte tie-break yang justru lebih besar dari yang builder klaim. Enam cacat yang ditemukan semuanya berkekuatan rendah/sangat rendah dan tidak satu pun membenarkan revisi — setiap "perbaikan" yang mungkin (hapus "finally", ubah ke tawaran langsung) berisiko melemahkan k3/k2 lebih besar daripada yang diperbaiki.

**Perbaikan konkret (opsional, tidak menghalangi submit):**
1. (D1, satu-satunya perbaikan nyata) Perbarui BUILD_REPORT §6: ganti commit tercatat `94e47f07c704b0ac873c76baf06ee252ed970359` menjadi HEAD `525711ea28ca9f05770b7de22f3407efd8741845`.
2. (Opsional) Koreksi klaim §4 "byte terkecil bersama C1" → "byte terkecil mutlak (124 vs C1 126)".
3. Langkah berikut tetap: sim-judge (duel vs C5 + ≥1 referensi top-rank) → push → bundle → submit sebelum R1 4 Des 14:29 WIB.
