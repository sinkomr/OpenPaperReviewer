# Reference [32]: Yarragolla et al., arXiv:2609.10799 (2026)

**Why it is on the reading list.** High priority in Phase 1: basis of the device-level method; main outside support for C-01 to C-07. A Major or Critical verdict on C-01, C-03, C-05, C-06 rests on it.

## 1. Record

Record check: matches (arXiv:2609.10799; v2 dated 25 Sep 2026 was read; authors, title and year agree).
Notices on the source: none found.

## 2. Access

Level reached: full text. Read at: https://arxiv.org/pdf/2609.10799 (v2).

## 3. What the source reports

- System, material or population: TiN/SiOx/Cu/SiOx/TiN devices with pancake-like Cu nanoparticles (the same stack and group).
- Method: effective 1D cloud-in-a-cell model with oxygen-vacancy drift-diffusion, Schottky injection and Poole–Frenkel transport; Cu-rich regions represented by effective superparticles.
- Conditions or regime: parametric study of voltage, sweep rate, oxide thickness; seven "representative" parameter sets, one per switching response (Table 2; Tables S3, S4).
- Main results: the model reproduces the characteristic I–V signatures of the seven responses with "representative, physically motivated parameter sets informed by prior device-level studies". In Table 2, N_dVo takes 3e25, 5e25, 8e25, 3e26, 9e26 (8e26 in Table S3), 3e27, 6e27 m⁻³ and N_dCu takes 8e25, 3e26, 4e26, then 5e26 m⁻³ for the last four regimes; seven other parameters co-vary.
- Limitations its authors state: contributions "may not be uniquely distinguishable from curve fitting alone"; the 1D representation does not resolve 2D/3D field effects; the barrier heights "are chosen within physically reasonable ranges to reproduce the experimentally observed device characteristics" (Sec. 3), and each regime is "one representative simulation obtained using a physically plausible parameter set" (Sec. 8).

Supporting quotations (each within the limit):
- "N_dCu increases from 8 × 10^25 m−3 in the capacitive regime to 5 × 10^26 m−3 in the gradual switching regime and is then kept constant for the subsequent abrupt switching and resistive regimes." (Sec. 8)
- "This represents the assumption that the Cu-PC-related defect landscape is effectively established from the onset of memristive-type switching" (Sec. 8)
- "Accordingly, the values used for the device simulations were chosen to represent capacitive-type devices in the 10^25 m−3 range, memristive behavior in the optimal 10^26 m−3 range" (Sec. 8; preceded by a reference to Gergs et al. [34] there, which is arXiv:2609.30047)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| p. 9: "each switching regime is assigned a corresponding effective internal defect-state representation retrieved from device-level simulations by reconstructing corresponding I−V characteristics" | Per-regime defect states obtained by reconstructing I–V curves | C-01 |
| p. 9, Fig. 6a, Eq. 1: correlation and saturated coupling of n_Cu with n_VO | That n_Cu and n_VO "arise from a shared underlying defect state trajectory" | C-02, C-03, C-04, C-06 |
| p. 17: "consistent with device-level modeling showing that the interplay between deep oxygen-vacancy-related traps and shallower copper trap states governs the resulting electrical behavior [32]" | Mechanism of regime transitions in the model | C-07, E-05 |
| pp. 25–26: details of the CIC model | Method basis | C-01 |

## 5. Alignment

- Same system, material or population? Yes.
- Same regime? Yes, the same seven responses.
- Same quantity? The paper treats the CIC inputs as reconstructed outputs. In the source they are chosen inputs.
- Experiment or theory, and does the paper treat it as the right one? Theory/model. The paper treats chosen parameters as inferred ("retrieved", "reconstructed", "inverse modeling").
- Does the source report the opposite, or a null result? It does not report the opposite. It reports that the n_Cu saturation is an assumption and that the V_O ranges were chosen with the present paper's radial trend in view, so the dependence runs both ways between the two papers.

## 6. Citation verdict

Supports in part: the source supports that a CIC model can reproduce each regime with some parameter set and that V_O density affects the simulated response; it does not support the use of those sets as an inference of coupling between n_Cu and n_VO, which it states as an assumption.

## 7. Consequence

None beyond the Phase 3 verdicts, which were written after reading this source: C-01 Partially Supported (Major), C-03 Unsupported (Major), C-05 Partially Supported (Major), C-06 Unsupported (Critical), C-07 Partially Supported (Major).

Citation id in the citations table: C-001
