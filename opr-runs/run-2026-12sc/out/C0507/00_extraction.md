# Extraction

## 1. Bibliographic header
- Title: Superconducting Spiral Inductors for RF Reflectometry: Operation at Elevated Temperatures and Magnetic Fields
- Authors as printed: Euan Parry, Murat Cubukcu, Patrick Reuvekamp, Manoj Stanley, Jonathan D. Fletcher, Alessandro Rossi
- Server: arXiv:2607.00172v3 (quant-ph), 10 Dec 2026; v1 30 Jun 2026. Public: yes. 14 pages.
- Journal reference on the arXiv listing: Physical Review Applied 26(6), 064013 (2026), doi:10.1103/yykc-b3j8.
- Notices: the arXiv listing shows none; the Crossref record of the journal version shows no update or relation (https://api.crossref.org/works/10.1103/yykc-b3j8, read in this run). The publisher's page returned HTTP 403, so any notice shown only there was not seen. The published version was not compared with v3.

## 2. Abstract (verbatim, PDF)
"Superconducting spiral inductors are emerging as key components for radio-frequency (RF) reflectometry, a widely used readout technique for semiconductor spin qubits. Future scalable quantum-computing architectures are expected to operate at elevated temperatures and magnetic fields, placing new demands on the performance and stability of superconducting circuit elements. Here, we present a systematic study of NbTiN spiral inductors under temperatures of several kelvin and magnetic fields approaching 1 T. By combining weakly coupled resonator measurements with independent two-port inductance extraction, we separate inductive and capacitive contributions to device behaviour and directly identify the origin of resonance shifts and reductions in quality factor. Furthermore, we establish practical design metrics linking geometry, temperature sensitivity, and magnetic-field robustness. These results provide a general framework for benchmarking superconducting inductors and guiding the design of future RF-reflectometry circuits for practical quantum technologies."
The listing abstract is the same text.

## 3. Figures, tables, equations
Values marked "digitised" were read from the PDF's vector paths, calibrated on the axis ticks (reading uncertainty of about one marker size or less).
- Table I (p. 2): D1–D6: dout 330–560 µm, w = g = 3–6 µm, Lcalc 50–176 nH, Lmeas(2 K) for D2 113±2, D4 50±2, D6 110±2 nH; α 0.051–0.085; f0 1.73–3.24 GHz; Cself 31±1 to 52±1 fF; Qi 3.17–4.20 ×10^4.
- Eq. 1 (p. 1): ΔΓ ∝ QL|ΔCd|/CT. Eq. 2 (p. 3): f0 = 1/(2π√(L Cself)). Eqs. 3–5 (p. 5): L(T), Lk,□(T), Δ(T). Eq. 6 (p. 6): Qi⁻¹ = Qother⁻¹ + A√T exp(−Δ/kBT). Eq. 7 (p. 7): Δf0/f0 ≃ −(α/2)ΔLk/Lk. Eq. A1 (p. 8): Lg formula. Eq. G1 (p. 11): BQ ∝ (Bv + C)/sin θj.
- Fig. 1 (p. 2): tank circuit and simulated reflection.
- Fig. 2 (p. 3): set-up 1 (notch) and set-up 2 (bonded two-port); D3 notch at 2 K; D2 two-port fit at 4 K.
- Fig. 3a (p. 4): D2 L(T) (set-up 2) and f0(T) (set-up 1, another device). Digitised: L 113.3 nH at 2 K, 115.1 at 8 K, 173 at 12.8 K; f0 2.2536 GHz at 2 K, 2.2377 at 8 K, 2.2197 at 9.4 K.
- Fig. 3b: D2 L(B) and f0(B) at 2 K. Digitised: L 113.42 → 116.52 nH (0–750 mT); f0 2.2492 → 2.2304 GHz.
- Fig. 4a (p. 6): Qi(B) for D5, D6; BQ = 391 and 300 mT. Fig. 4b: Qi(T) for D1, 29 points, 2.2–7.8 K (digitised 3.50×10^4 → 5.5×10^3) with Eq. 6 fit, Qother = 2.8×10^4.
- Fig. 5a (p. 8): |Δf0(8 K)|/f0 vs α: D1 0.63, D2 0.70, D3 0.61, D4 0.75, D5 0.89, D6 0.59 %. Fig. 5b: BQ vs w: D1 319, D2 380, D3 391, D4 304, D5 391, D6 300, D2† 353 mT; two fit curves of the form a/w + b (digitised: a = 638, b = 222; a = 584, b = 203 mT, w in µm). Fig. 5c: sketch of chip and field.
- Fig. 6 (p. 10): commercial 100 nH inductor, two-port fit. Fig. 7 (p. 11): D4 R(T), Tc ≈ 13.4 K, about 34 kΩ normal state.
- Fig. 8 (p. 12): f0, Qi, Ql, Qc vs T (D1–D3 only, 2.0/2.2–7.6 K) and vs B (D1–D6).

## 4. Methods
- Samples (p. 3): "The inductors consisted of 80 nm-thick NbTiN reactively sputtered and patterned on a high-resistivity silicon substrate"; designs D1–D6, "nominally identical physical realisations of a given design were used where required". Results name D2 (two devices; Fig. 3), D5, D6, D1 (Fig. 4), D2† (Fig. 5b); conclusion names none. Data shown: all six vs B; D1–D3 vs T in set-up 1.
- Set-ups: Quantum Design PPMS with RF probe, from 2 K, to 750 mT; VNA; room-temperature UOSM calibration; −50 dBm at device.
- Set-up 1: chip glued over a CPW, notch circle fit (App. B). Set-up 2: bonded two-port, lumped admittance fit up to 200 MHz with a complex affine background correction fitted from the first cryogenic data set; bond-wire subtraction 4±1 nH (Apps. C, D).
- DC two-point R(T) on D4: R□ ≈ 18 Ω/□ (App. F).
- Unstated: number of devices per design and per data set; the affine-correction coefficients; uncertainties on Lg, Lk,□, Δ0, Tc, Qother, A, BQ; how D4–D6 temperature shifts were measured (curves not shown); how D2† differs from D2 in mounting; repeatability on re-cooling; power dependence.

## 5. Supplementary material
None referred to; appendices A–H are part of the PDF. The arXiv listing shows no ancillary files.

## 6. Data and code availability
Data "openly available in the University of Strathclyde's Pure repository [42]" (doi:10.15129/e3d5ce3f-6a5c-4992-954c-e9671f791232). The repository host was refused by this session's network settings, so the dataset was not opened. No code statement.

## 7. Headline claims
1. Set-ups 1 and 2 together separate inductive and capacitive contributions and identify the origin of resonance shifts (abstract) — tier 2.
2. The measured T and B shifts are predominantly inductive and can be reconstructed from measured changes in L (Sec. VI) — tier 2.
3. The reductions in quality factor have an identified origin (abstract; Sec. IV) — tier 2.
4. Cself from 2 K reproduces f0(T) (Sec. III) — tier 2.
5. Practical design metrics link geometry, temperature sensitivity and field robustness (abstract; Sec. V) — tier 2.
6. Field robustness can be engineered through track width (Sec. V) — tier 2.

## 8. Open questions
- Q-1 (p. 4): Does the field reconstruction in Fig. 3b agree with f0 within any stated uncertainty?
- Q-2 (p. 6): Five or so points in Fig. 4b lie above Qother = 2.8×10^4; can Eq. 6 produce that?
- Q-3 (p. 7, 11): Can absolute misalignment angles be obtained from a fit of Eq. G1?
- Q-4 (p. 7): Does BQ scale as 1/w in Fig. 5b?
- Q-5 (p. 11): C is said to lower BQ; what sign does the fit give?
- Q-6 (p. 2, 5): Table I Cself for D2 is 45 fF, the text uses 44 fF; which L enters Table I?
- Q-7 (p. 8): Where are the temperature data of D4–D6 used in Fig. 5a?
- Q-8 (p. 8): Is Eq. A1 the "modified Wheeler expression"?
- Q-9 (abstract): Fields "approaching 1 T" against a maximum of 750 mT.
- No text addressed to a reviewer or AI system was found.
