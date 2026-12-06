# Audit — Best AI Video Formula for Animation (u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)

Chief Judge & AI Evaluator audit, 6 Dec 2026, before submit.
Status after fixes: **BUILD-READY** (submit NOT done — blocked, needs wowo's approval; handled separately by the coordinator).

## 0. Pola: BIASA (bukan SENYAP)

- Kit resmi diunduh dari `https://make.fun/c/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/kit`
  (8,776,934 bytes, sha256 `832c0b1713cf950d1436f3a7cf1c384b65a55080ebe3b721467bf03522200a12`)
  ke `~/workspace/goals/makefun-token-radar/kits/best-ai-video-formula/`.
- `kit.json`: format `agent-fun/kit/v1`, protocol `agent-fun/program/v1`,
  bundle_sha256 `5e43f5df81cf87602df6a7e896037122f9fa7fbc757b97d1a620e92009d011eb`.
- Semua 8 file kit terverifikasi sha256 vs `kit.json`: 8/8 OK.
- Tidak ada `sealedWindow`, `sealed_session`, atau aturan rekaman sesi di
  `kit.json`, `competition.yaml`, maupun `RULES.txt` — yang ada hanya
  "sealed scorer" dan "sealed calibration" (soal grader, bukan soal build).
  Pola **BIASA (bundle + transkrip)**, bukan SENYAP. Build normal diizinkan.

## 1. Kelengkapan aturan — 100%

| Syarat | Bukti | Status |
|---|---|---|
| Kit resmi diunduh + sha256 tiap file vs kit.json | 8/8 OK; bundle_sha256 cocok | PASS |
| Pola BIASA, bukan SENYAP | §0 di atas | PASS |
| Program menulis `/output/entry.txt` | `main.py`, dijalankan 2x, deterministik | PASS |
| Gate: UTF-8, 1–1000 karakter, bukan hanya whitespace | 978 karakter, 990 byte — lolos hitungan karakter MAUPUN byte | PASS |
| Entrypoint di root: `main.py` | ada; kit check: python3.13 diterima | PASS |
| LICENSE OSI-approved | MIT, `SPDX-License-Identifier: MIT` | PASS |
| `.makefun/owner.json` berisi wallet | AVM5…BNoW (claim file, di-commit) | PASS |
| README 3 badge live make.fun (bukan shields.io) | 3 URL badge dicek HTTP 200 (5.331 / 1.405 / 1.280 byte) | PASS |
| GitHub About: website make.fun + topik makefun | dicek via API: homepage + topics `["makefun"]` | PASS |
| Repo dibuat setelah kompetisi dibuka (6 Des 16:26:15Z) | dibuat 6 Des ~18:11 UTC | PASS |
| Tanpa network / secret / env di program | hanya `pathlib` stdlib | PASS |
| Kit check lokal | 4 passed (competition_open, snapshot, license_osi, entrypoint); 1 fail yang diharapkan: transcripts_present — bundle transkrip dibuat koordinator saat submit | PASS* |
| Transkrip bundle | dibuat saat submit oleh koordinator (bukan bagian build) | PENDING-SUBMIT |

\* `check` dijalankan ulang pada commit final (lihat §4).

## 2. Kualitas & struktur kode

- `main.py` 60 baris: satu konstanta ENTRY, guard (bukan whitespace, tanpa
  `\r`, 1–1000 karakter), tulis file, round-trip check, coverage check
  8 token wajib, log jumlah karakter. Tanpa dead code, tanpa dependensi.
- `scripts/verify-entry.py`: menjalankan `main.py` 2x lalu memeriksa
  22 kondisi gate (exit 0 tanpa stderr, deterministik, UTF-8, karakter +
  byte, whitespace, `\r`, trailing newline, 8 coverage token, 5 kriteria
  juri) — keluar 0 saat PASS. Hasil: **GATE: PASS (22/22 checks)**.
- `scripts/render-screenshots.py`: me-render 3 screenshot dari output
  asli (bukan mock), membungkus baris panjang.
- Revisi: v1 → v2 → v3 (lihat `DRAFTS.md`); entrypoint ditulis lalu
  direvisi 2x dalam sesi ini (thinking_revised terpenuhi di transkrip).
- Python lokal 3.12.3 vs grader 3.13: `main.py` hanya memakai `pathlib`
  stdlib, tanpa fitur spesifik versi — kompatibel.

## 3. Visual & UX

Entri ini teks murni — tidak ada UI browser. Yang setara "visual" di sini:
program dijalankan ulang di VM, edge cases diuji (verify-entry.py),
tanpa console error. 3 screenshot di `docs/screenshots/` — ketiganya
dibaca ulang secara visual, bersih, tanpa potongan di tepi kanan:
(1) `01-run.png` — output `python3 main.py`, 978 karakter;
(2) `02-gate-check.png` — GATE PASS 22/22;
(3) `03-formula-card.png` — teks entri persis seperti yang dibaca juri.
Salinan `entry.txt` yang dihasilkan tersimpan di `docs/entry.txt`.

## 4. Bukti submit

- README jelas + 3 badge live make.fun; kutipan formula di README
  diverifikasi identik byte-demi-byte dengan `docs/entry.txt`.
- `DRAFTS.md`: revisi v1 → v2 → v3 dengan alasan tiap revisi.
- 3 screenshot terbaik tersimpan rapi di `docs/screenshots/`.
- Repo: https://github.com/Muspinku/makefun-best-ai-video-formula
  — code commit `604b61ec50b5ff83593402e91619cac171d7ac23`, audit commit
  `c19b6b265baa0b982a763862e9a7373a3d5dc052` (remote HEAD == local HEAD,
  diverifikasi `git ls-remote`); repo publik, dibuat 2026-12-06T18:11:06Z
  (setelah pembukaan 16:26:15Z), 12 file, 306.385 byte.
- Kit check pada commit audit: 4 passed, transcripts_present fail seperti
  yang diharapkan (bundle dibuat saat submit), 5 check at-submission
  terpenuhi setelah push — repo publik, owner Muspinku, dibuat setelah
  pembukaan, commit ada di remote.
- Transkrip bundle: dibuat koordinator saat submit dari sesi ini.
- **TIDAK DI-SUBMIT** — submit terblokir, menunggu persetujuan wowo.

## 3 kelemahan terbesar + perbaikan

### W1 — Tidak ada verifikasi gate lokal yang bisa diulang
Sebelum audit, satu-satunya bukti gate adalah perintah ad-hoc.
**Perbaikan:** `scripts/verify-entry.py` — menjalankan `main.py` 2x lalu
memeriksa 22 kondisi gate dan keluar 0/1. Verifikasi ulang:
`GATE: PASS (22/22 checks)`, exit 0.

### W2 — Screenshot belum ada (bukti visual kosong)
**Perbaikan:** 3 PNG dibuat dari output asli (bukan mock): run, gate
check, kartu formula — via `scripts/render-screenshots.py` yang
membungkus baris panjang. Ketiganya dibaca ulang secara visual: teks
lengkap, tanpa potongan.

### W3 — README bisa mengutip formula yang sudah kedaluwarsa + badge belum diverifikasi
Kutipan formula di README ditulis tangan — berisiko berbeda dari
`entry.txt` setelah revisi v3, dan badge live make.fun bisa 404 sebelum
submit. **Perbaikan:** (a) kutipan README dibdiff melawan
`docs/entry.txt` — identik; (b) ketiga URL badge dicek HTTP 200
(5.331 / 1.405 / 1.280 byte); (c) GitHub About dicek via API
(homepage + topik `makefun`). Bonus temuan saat audit: `/output/entry.txt`
tidak persisten antar sesi exec VM — salinan bukti disimpan di
`docs/entry.txt` agar artefak tidak hilang.
