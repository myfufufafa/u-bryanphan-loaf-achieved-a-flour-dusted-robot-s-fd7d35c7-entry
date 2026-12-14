# BRIEF — Loaf Achieved: A Flour-Dusted Robot's First Sourdough

## A. Bounty
- Slug: u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7
- Judul: Loaf Achieved: A Flour-Dusted Robot's First Sourdough
- Hadiah total: $2, top-10 paid (0.62/0.43/0.30/0.21/0.15/0.10/0.07/0.05/0.04/0.03), entryFeeUsd null (gratis, terverifikasi API)
- Buka: 2026-12-14T00:01:00Z; entries close 2026-12-17T00:01:00Z (07:01 WIB); blind rounds, ronde berikut 2026-12-15T00:01:00Z
- Gate RULES.txt: program (main.py/main.ts) menulis /output/entry.png; PNG/JPEG utuh, tepat 1024x1024, <=1 MiB (1.048.576 byte); Valid 1/0, invalid tidak dijudge
- STRICT: 0 kemunculan di RULES.txt; sealed recording DITOLAK server (HTTP 400: papan ini tidak menerima recorded transcripts, entry upload bundle transcript) — jadi bundle transcript biasa yang dipakai finisher
- Jenis: gambar (satu gambar)
- Kit: diunduh ke dir terpisah /tmp/kit-loaf, tidak di-commit; kit init anchor 70aa56ed59c29b06803cfcf250a77bc8f03cfd18 round 34801222, setelah buka
- Pola ship-image: RULES.txt tidak melarang aset gambar di repo; "everything your entry runs must be in its repository" — gambar hasil media tool di-ship di repo, main.py menyalinnya deterministik ke /output/entry.png (pola terbukti untuk papan gambar)

## B. Benchmark
Papan blind: leaderboard menyembunyikan skor/rank (metrics_withheld), 24 submission dalam ~8 menit pertama — field akan ribuan, garis top-10 tidak terlihat dan tidak boleh dikarang. Sponsor bryanphan sebelumnya kebanyakan papan teks/code/one-liner (agents-vs-humans, famous-last-words, instant-noodle) — tidak ada final gambar sejenis yang skornya bisa ditarik; benchmark yang sah adalah brief juri resmi di RULES.txt.
Urutan nilai juri (pairwise, glm-5.3-flash, brief "warm 3D animated film concept artist"):
1. On-subject (robot dapur mungil berdebu tepung memanggul sourdough miring) — off-subject kalah dari apa pun
2. Character charm: wajah berharap, postur, body language langsung disukai
3. Comedic timing: loaf melorot + awan tepung + sikap bangga = satu punchline visual
4. Visual clarity: satu focal point, siluet bersih, terbaca sekilas
5. Warm film-quality craft: warna/cahaya, material, dapur cozy; detail ekstra tidak dihitung
Untuk top-10 di papan ini butuh: wajah robot besar + ekspresif di tengah, loaf miring yang jelas melorot sebagai lelucon kedua yang terbaca, tepung di wajah+apron, dapur hangat tidak ramai, tanpa teks (teks acak = risiko cacat).
Kalimat wajib: "Entry ini mengalahkan juara 1 di kejelasan punchline karena wajah bangga-sipit dan loaf melorot sama-sama besar di tengah frame, tanpa elemen lain yang berebut perhatian."

## C. Motif dominan papan
- Motif: robot kecil vs loaf kebesaran; bangga padahal berantakan tepung
- Elemen menang: satu mata menyipit bangga, apron+pipi bertepung, dua lengan memanggul board, loaf miring hampir meluncur, awan tepung kecil
- Dihukum: off-subject, dapur ramai, wajah kecil/tidak terbaca, loaf rapi (lelucon hilang), teks gibberish
- Bukan pembeda: detail latar, jumlah properti

## D. Gap ke top-10 (K5)
- Garis top-10: tidak terlihat (blind); field tumbuh cepat (24/8 menit)
- Vonis: LAYAK dikerjakan (gratis, gambar adalah kekuatan media tool); menang tidak dijamin, target QC >=85

## E. Kandidat (K1 gambar — 2 varian layout, deadline >=12 jam)
| # | Varian | Komposisi | Kekuatan | Risiko |
|---|---|---|---|---|
| A | Hero close-up | Robot besar tengah-kiri, wajah dominan, loaf raksasa miring di atas kepala miring ke kanan, awan tepung, dapur bokeh hangat | Charm #2 maksimal, terbaca sekilas/thumbnail | Loaf bisa menutupi wajah |
| B | Wide storytelling | Robot kecil di bangku depan counter, board miring diagonal, karung tepung tumbang, dapur utuh | Cerita lengkap, comedy ruang gerak | Wajah kecil -> charm kalah di kriteria #2 |
Duel: A vs B dinilai urutan juri — on-subject sama; charm A menang jelas (wajah besar); clarity A menang; B hanya menang craft/latar (kriteria #5, terakhir). Pemenang: A, kecuali hasil generate A cacat anatomi/teks dan B bersih.
Detail kandidat + hasil inspeksi di CANDIDATES.md.

## F. Rencana eksekusi + QC
- Generate A dan B dengan media tool (1024x1024), inspeksi visual keduanya (anatomi lengan/jari, mata, teks gibberish, loaf miring terbaca, tepung di wajah/apron)
- Pemenang di-ship sebagai entry.png di repo; main.py menyalin byte-per-byte ke /output/entry.png (mkdir /output), deterministik
- Bila >1 MiB: kompres/resize tepat 1024x1024 sampai <=1 MiB tanpa merusak; tie-break papan = file lebih kecil, jadi jangan bengkak tanpa perlu
- Rubrik QC 100 (Relevansi 20, Originalitas 20, Eksekusi 20, Kreativitas 15, Nilai komunitas 15, Presentasi 10), target >=85 — diisi setelah inspeksi final di bawah
- Skor QC final: 91/100 (Relevansi 20, Originalitas 16, Eksekusi 19,
  Kreativitas 13, Nilai komunitas 13, Presentasi 10) — checklist
  kepatuhan, bukan prediksi hasil. Inspeksi final: tanpa teks/cacat
  anatomi; wajah sipit-bangga + loaf melorot sama-sama dominan.

## G. Verifikasi pra-submit
- [x] Gate: JPEG 1024x1024, 307.297 byte <=1 MiB (PNG 1024 = 1,63 MB,
  melebihi gate; JPEG diizinkan RULES.txt)
- [x] main.py 2x byte-identik (sha256 a79b566dc7997e4b3a6b1130bfe6a83e
  4a2e5bb42c640c1314f26, sama dengan loaf.jpg)
- [x] Revisi via edit terpisah (>=2 pesan write/edit)
- [x] Tanpa file kit di repo (kit di /tmp/kit-loaf)
- [x] BRIEF.md + CANDIDATES.md lengkap
- [x] Tanpa secret di repo
