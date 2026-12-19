# Reference [9]: Kadono, arXiv:2610.16006

**Why it is on the reading list.** High priority in Phase 1: theoretical basis of the empirical relations Eqs. (5)–(6) used for every Λeff and νeff analysis (B-02, B-03).

## 1. Record

Record check: matches in author, title and identifier. The paper's reference gives no year; the arXiv record is 2026 (version read: v3, 7 Dec 2026). The verifier flagged this only because the year is missing from the reference.
Notices on the source: none found.

## 2. Access

Level reached: full text. Read at: https://arxiv.org/pdf/2610.16006 (v3).

## 3. What the source reports

- System, material or population: simulated μSR spectra, and published μSR data on the battery materials C6Li, LixCoO2 and LixFePO4.
- Method: spectra generated with the extended Gaussian Kubo-Toyabe function G^EA (one EA parameter Q, ion jump rate νi, muon jump rate νμ) are fitted with the standard Gaussian KT function; empirical formulae relate the effective ΔKT and νKT to Δ, Q, νi, νμ: ΔKT² ≈ Δ²[2(e^-ν − 1 + ν)/ν² · Q + (1 − Q)], νKT ≈ 2Δp²νi/(2Δp² + νi²) + νμ.
- Conditions or regime: Gaussian field distribution; single fluctuating mode (ion jumps) plus muon diffusion; validated on simulations with Δ = 0.3 MHz and Q = 0.8 (and Q = 0.5).
- Main results: the formulae recover the simulated activation energy and prefactor (e.g. Ei = 0.34(1) eV vs 0.35 eV input), whereas a naive Arrhenius fit of νKT gives a much too small energy; applications to battery materials give energies consistent with NMR.
- Limitations its authors state: Δp is phenomenological; the formulae are empirical approximations.

Supporting quotation: "The proposed formulae successfully reproduce the anomalous temperature dependences of the linewidth ∆KT(T) and the fluctuation rate νKT(T) which are artifacts observed upon analyzing µSR data on ion diffusion" (Abstract)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| Sec. I, p. 2: "We recently developed an empirical model ... that analytically derives the relationship between the parameters of these two functions [9]" | empirical relation between EA and KT parameters | B-02 |
| Sec. IV, p. 4: Eqs. (5)–(6) for multiple modes m with the LKT function | the relations hold for multi-mode EA functions and Lorentzian KT | B-03 |

## 5. Alignment

- Same system? No: ion diffusion in inorganic solids, not polymer segmental motion; the paper acknowledges this ("ion dynamics in energy materials").
- Same regime? No: [9] validates a Gaussian KT approximation with one fluctuating mode; the paper applies it to the Lorentzian KT function with up to three modes and a Gaussian distribution of activation energies. No simulation for that case is reported in either work.
- Same quantity? Yes in form: Eq. (5) of the paper is the multi-mode sum of Eq. (2) of [9]; Eq. (6) is the multi-mode sum of the Γ term of Eq. (3) of [9].
- Experiment or theory: empirical model validated by simulation.
- Does the source report the opposite? No.

## 6. Citation verdict

Supports in part: [9] establishes the empirical relations for a single-mode EA process with a Gaussian KT function; the extension to the Lorentzian KT function, to several modes and to a distribution of activation energies is not tested there.

## 7. Consequence

B-02 Partially Supported; B-03 Unsupported (the extension is asserted, not validated). Recorded in group_B.md.

Citation id in the citations table: C-002
