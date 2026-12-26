# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Approaching Landauer's limit in a single superconducting vortex memory bit
- **Authors (as printed):** Nofar Fridman, Itai Keren, Avia Noah, Yishay Zur, Martin E. Huber, Nadav Katz, Roland Willa, Hadar Steinberg, Yonathan Anahory
- **Server and identifier:** arXiv:2610.37753v1 (cond-mat.stat-mech; cross-list cond-mat.supr-con). Listing gives journal reference "Nature Communications" and DOI 10.1038/s41467-026-77988-x.
- **Version reviewed:** v1 (submitted 27 Oct 2026), 28 pages: main text and supplementary information in one PDF.
- **Publicly available:** yes.
- **Notices:** none on the arXiv listing (https://arxiv.org/abs/2610.37753v1). The publisher's page of the published version was not opened (independence of this review); Crossref-type record checks for that DOI are logged in Phase 7.
- **Text addressed to a reviewer or AI system:** none found.

## 2. Abstract (verbatim, from the PDF)

This work investigates the energy required to manipulate a memory bit using a superconducting vortex
confined in a nanoscale double-well pinning potential. In the experiments, various double-well systems
subjected to sinusoidal forces is explored, and the effects of both driving force and frequency is analyzed.
Results reveal characteristic stochastic resonance behavior for weak drives and adiabatic manipulation at
strong, low-frequency drives. Although, our experimental method requires a steady sinusoidal drive
incompatible with Landauer’s erasure protocol, our numerical analysis demonstrate that the work required
for such bit manipulation (erasure) is within an order of magnitude of Landauer’s limit (𝑘! 𝑇 ln 2) at 4.2 K.
These findings open possibilities for creating highly efficient memory elements that could be integrated with
cryogenic quantum circuits or function as topological quantum computing qubits; thereby contributing to
memory devices with lower energy consumption and mitigating the escalating global energy demand in the
computing industry.

The listing abstract differs only in punctuation and grammar ("Although our ... demonstrates").

## 3. Figures, tables and equations

- **Fig. 1 (p. 2).** Setup: 55 nm Nb film, 10 µm bridge; SOT images of one vortex, DC and first-harmonic ip/oop fields. Fit: x_ip = −7.4 nm, y_ip = −15.4 nm, x_oop = 3.2 nm, y_oop = 6.5 nm at F_Ω = 93 fN, 19 kHz (caption).
- **Fig. 2 (p. 3).** One-dimensional toy model of an overdamped double well (illustration only).
- **Fig. 3 (p. 5).** W and l_Ω against F_Ω for wells #1–#3 at 0.3 and 100 kHz. Read from the 300 dpi crop: #1 plateau W ≈ 30×10⁻²¹ J, l_Ω ≈ 51 nm; #2 0.3 kHz plateau ≈ 7.8×10⁻²¹ J, 100 kHz ≈ 10.2×10⁻²¹ J at 185 fN (still rising); #3 0.3 kHz plateau ≈ 0.08–0.13×10⁻²¹ J, 100 kHz ≈ 1.1×10⁻²¹ J at 170 fN (still rising), l_Ω ≈ 12 nm. Reading uncertainty ±3 % of full scale. Dashed line: 4k_BT ln2 = 1.61×10⁻²² J.
- **Fig. 4 (p. 6).** l_Ω and W against Ω/2π, experiment and simulation, wells #1, #2. Read: well #2 weak-drive l_Ω at high frequency ≈ 0.4 nm (experiment), ≈ 2 nm (simulation).
- **Fig. 5 (p. 7).** Same for wells #3, #4 with Eq. (1), (2) fits (r_k = 5±1 and 3.1±0.4 kHz experiment; 1.0±0.1 and 6.2±0.1 kHz simulation). Values taken from the PDF vector paths, axes calibrated on a 600 dpi render (uncertainty about 5 %), largest drive:

| Quantity | Well | Experiment | Simulation |
|---|---|---|---|
| l_Ω, ~1 kHz | #3 | 17 nm | 4.5 nm |
| l_Ω, ~1 kHz | #4 | 17 nm | 8.4 nm |
| W, 0.3 kHz (#3) / 0.13 kHz (#4) | #3; #4 | 1.2×10⁻²² J; 4.4×10⁻²² J | 5.5×10⁻²² J; 1.1×10⁻²² J |
| W, ~1 kHz | #3; #4 | 4.7×10⁻²² J; 1.15×10⁻²¹ J | 8.5×10⁻²² J; 4.5×10⁻²² J |
| W, 100 kHz (simulations end here) | #3; #4 | 1.55×10⁻²¹ J; 3.0×10⁻²¹ J | 1.96×10⁻²¹ J; 1.56×10⁻²¹ J |

- **Fig. 6 (p. 8).** (a) regime diagram; (b) simulated work against Ω/2π for quarter-, half- and full-cycle (÷4) protocols, well #3 parameters. From vector paths (cyan line = k_BT ln2 = 4.02×10⁻²³ J), quarter cycle in units of k_BT ln2: 1.04 (1 Hz), 2.7 (0.1 kHz), 5.3 (1 kHz), 8.7 (10 kHz), 9.5 (20 kHz), 11.2 (50 kHz), 11.8 (100 kHz, last point).
- **Eqs. (1), (2) (p. 7).** l_Ω = 2F_Ω l₀ r_k / (k_BT √(4r_k²+Ω²)); W = 2πF_Ω² l₀² r_k Ω / (k_BT (4r_k²+Ω²)).
- **Unnumbered (p. 4).** W = π cos θ F_Ω l_Ω^oop.
- **Supp. Figs. 1–10 (pp. 15–20).** 1 phase reference; 2 telegraph noise; 3 weak-drive l_Ω(F) for #1–#3 (#1: 6.47–6.71 nm over 220–243 fN); 4 balanced vs tilted well at 188 fN; 5 wells #5–#10; 6 noise spectra, r_k = 7±2 kHz (#3), 3±1 kHz (#4); 7 R(H), H_c2; 8 three DC tilts; 9 tip force (≈7–9 fN at 300 nm); 10 Pearl-length fit, Λ = 1.7 µm, λ = 220 nm.
- **Supp. Table 1 (p. 21).** Simulation inputs: E_b = 7.5, 2.5, 1.2, 1.1 ×10⁻²¹ J; U₀ = 36, 16, 230, 24 ×10⁻²¹ J; ξ_eff = 36, 24, 12, 12 nm; x₀ = 36, 22, 7.5, 8.8 nm; r₀ = 10¹² Hz (#1–#4).
- **Supp. Table 2 (p. 21).** l₀ (nm): #3 3.9 (l_Ω fit), 2.0 (W fit), 3.45 (simulation input); #4 6.6, 6.336; #5–#10 5.6–7.2.
- **Supp. Notes 1–6 (pp. 22–28).** Note 1: l_Ω = 18 nm (#3, #4), 50 nm (#1) in strong drive. Note 4: single-well W ~ 10⁻²⁵ J. Note 6: shuttling time 4 ns (#3: W = 3×10⁻²¹ J, l_Ω = 10 nm, v = 5 m/s); maximum frequencies 300 MHz (#1), 833 MHz (#2).

## 4. Methods

- **Film (p. 10):** Nb, sputtered, 55 nm, patterned 10 µm bridge; base pressure 3×10⁻⁷ Torr.
- **SOT (p. 10):** Pb, ≈250 nm loop, tip–sample distance 300 nm; 4.2 K.
- **Single-vortex trapping (p. 10):** current pulse above I_c at near-zero field, repeated.
- **Displacement (p. 3–4):** fit of first-harmonic images to gradients of the DC image; lock-in phase set on a vortex-free region (Supp. Note 3).
- **Force:** F = Φ₀J, thin-strip sheet-current formula [26].
- **Simulation (p. 10):** 1D two-Lorentzian potential, Kramers hopping with r₀ = 10¹² Hz, instantaneous relaxation; heat counted at jumps.
- **Sample list:** abstract "various double-well systems"; Fig. 3 "three double-well potentials" (#1–#3); Fig. 4 #1, #2; Fig. 5 #3, #4; Supp. Fig. 5 #5–#10; Supp. Table 1 #1–#4. All on one Nb bridge as far as stated.
- **Not stated:** θ for wells #1–#10 (only Fig. 1's vortex shows one); I_Ω–to–F_Ω position x for each well; uncertainty on F_Ω and on W; drive amplitudes of each curve; how the ten wells were chosen; number of cycles averaged/lock-in time constant; which well Supp. Figs. 2, 4, 8, 9 use; fit procedure for r_k and l₀; time step and cycle number of the continuous simulation; fit method for the simulation parameters.

## 5. Supplementary material

Supplied in the PDF (Supplementary Figures 1–10, Tables 1–2, Notes 1–6). No arXiv ancillary files. Nothing referred to is missing.

## 6. Data and code availability

Data and MATLAB scripts stated as deposited at github.com/QIL123/Approaching_Landauers_Limit, DOI 10.5281/zenodo.21875779 (Zenodo record resolves; one open zip of about 1 GB; not downloaded).

## 7. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| H1 | Stochastic resonance for weak drives | Abstract | 2 |
| H2 | Adiabatic manipulation at strong, low-frequency drives | Abstract | 2 |
| H3 | Erasure work within an order of magnitude of k_BT ln2 at 4.2 K (simulation) | Abstract; Discussion p. 8 | 2 |
| H4 | Method gives average work per cycle without thermometry | Introduction p. 2; Results p. 4 | 2 |
| H5 | Measured dissipation orders of magnitude below previous works, below k_BT ln2 | Introduction p. 2 | 2 |
| H6 | Strong-drive work per cycle as low as 4 k_BT ln2 | Results p. 5 | 2 |
| H7 | Simulations and stochastic-resonance model describe the data | Results p. 7 | 2 |
| H8 | A memory bit needs ∼5 k_BT ln2 at 150 kHz | Discussion p. 9 | 2 |
| H9 | ~250 MHz operation at ≈10 k_BT ln2 | Discussion p. 9 | 3: beyond measured bandwidth by three orders of magnitude |

## 8. Open questions

- Q-1 (p. 9): Is "∼5 times at 150 kHz" consistent with the black curve of Fig. 6b?
- Q-2 (pp. 8–9): Does "within an order of magnitude" hold for wells other than #3?
- Q-3 (p. 7): Do the simulated strong-drive l_Ω and W of Fig. 5 match the measured ones?
- Q-4 (p. 7): Is Eq. (1) dimensionally consistent?
- Q-5 (p. 7, Supp. Table 2): Why does l₀ differ between the l_Ω and W fits for #3, and is θ the reason?
- Q-6 (p. 7, 9): What is the bit retention time at r_k of a few kHz?
- Q-7 (p. 9, Supp. Note 6): Do the Note 6 speeds and times follow from the stated numbers?
- Q-8 (p. 9): Is a 174 fN drive enough to switch the model bit at 250 MHz?
- Q-9 (p. 2, caption Fig. 1): Do the signs of the fitted ip and oop displacements give positive work?
- Q-10 (p. 5, Supp. Fig. 3): Is l_Ω proportional to F_Ω below F_c for well #1?
- Q-11 (Supp. Note 1): l_Ω = 18 nm there, 10 nm in Note 6, ≈12 nm in Fig. 3f: which holds?
- Q-12 (p. 5): What uncertainty applies to the forces and work values?
