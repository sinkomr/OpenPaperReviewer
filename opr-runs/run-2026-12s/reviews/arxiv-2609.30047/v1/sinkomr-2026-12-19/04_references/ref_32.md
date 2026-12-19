# Reference [32]: Yarragolla et al., On the physical origins of switching diversity in Cu-embedded SiOx memristive devices, arXiv:2609.10799 (2026)

**Why it is on the reading list.** High priority in Phase 1; The Critical verdict on C-07 and the Major verdicts on C-02, C-03 and C-05 rest on it.

## 1. Record

Record check: matches (arXiv record; first author, year and title agree with the reference list entry; the list prints the title with a typesetting slip, "SiO$ x$").
Notices on the source: none found. (The arXiv listing shows v2 dated 25 Sep 2026. In Phase 7 v1 (9 Sep 2026) was also opened: the passages used here are identical in both versions, except that v1 lists the present paper as "Manuscript in preparation" and v2 gives its arXiv identifier.)

## 2. Access

Level reached: full text (PDF, 29 pages, main text and supplementary section). Read at: https://arxiv.org/abs/2609.10799 and https://arxiv.org/pdf/2609.10799.

## 3. What the source reports

- System, material or population: TiN/SiOx/Cu/SiOx/TiN devices with sub-stoichiometric SiOx and pancake-like Cu nanoparticles; "more than 50,000 … devices fabricated across approximately 50 wafers" (Section 1), with the seven switching responses "[34]" (the present paper).
- Method: a one-dimensional cloud-in-a-cell model of oxygen-vacancy drift-diffusion, Schottky-limited injection and Poole–Frenkel transport, with Cu treated "effectively". The seven responses are reproduced with seven hand-assigned parameter sets (Table 2; Tables S3 and S4). Each set varies nine or more quantities together: oxygen-vacancy density, Cu defect density, Cu layer thickness, distance to the top electrode, two Schottky barrier heights, SiOx conductivity, relative permittivity and the Poole–Frenkel prefactor. Several of these are "calibrated effective values".
- Conditions or regime: sweep rate 0.025 Hz, oxide thickness 9.2 nm in the reference case; SiOx layers "∼2–6.5 nm thick" in the stack.
- Main results: the simulations "accurately reproduce the characteristic I-V signatures of seven different experimentally observed switching responses" (abstract). Table 2 gives N_dVo = 3×10²⁵, 5×10²⁵, 8×10²⁵, 3×10²⁶, 9×10²⁶, 3×10²⁷ and 6×10²⁷ m⁻³ and N_dCu = 8×10²⁵, 3×10²⁶, 4×10²⁶, then 5×10²⁶ m⁻³ for the four most conductive responses. Table S3 gives 8×10²⁶ for the abrupt response where Table 2 gives 9×10²⁶.
- Limitations its authors state: the Cu state and the possible TiOxNy interlayer "cannot be conclusively determined"; the permittivity is "an effective device-level quantity"; the parameter sets are "physically plausible" and "representative".

Supporting quotations:
- On how the vacancy densities were set: "the values used for the device simulations were chosen to represent capacitive-type devices in the 10²⁵ m⁻³ range, memristive behavior in the optimal 10²⁶ m⁻³ range, and more resistive-type switching at higher densities approaching 10²⁷ m⁻³." (Section 8, p. 18, which cites the present paper for the wafer-centre-to-edge trend)
- On the Cu plateau: "This represents the assumption that the Cu-PC-related defect landscape is effectively established from the onset of memristive-type switching, after which the transition across regimes is mainly governed by the increasing oxygen-vacancy density." (Section 8, p. 17)
- On the capacitive response: "non-zero crossing points in the I–V curves are predominantly associated with capacitive (displacement-current) effects" (Section 8, p. 17)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| p. 9, Fig. 6a: "n_Cu … as a function of the effective oxygen vacancy density n_VO required by CIC device-level simulations" | n_VO and n_Cu are values "required" by the device simulations and were "reconstructed" by inverse modelling | C-02, C-03, C-04, C-05, C-07 |
| p. 17: "consistent with device-level modeling showing that the interplay between deep oxygen-vacancy-related traps and shallower copper trap states governs the resulting electrical behavior [32]" | the model shows that vacancy and Cu traps govern the response | E-06, C-05 |
| p. 25: "Further details regarding the model formulation … are provided in [32]" | model details | C-02 |

## 5. Alignment

- Same system? Yes, the same devices and the same seven classes; the two papers share authors.
- Same regime? The model uses its own sweep rate and a 9.2 nm oxide; the present paper's data cover a range of thicknesses (32–145 s deposition per layer) and step times of 0.1–1 s.
- Same quantity? In [32] n_VO and n_Cu are input parameters that were chosen for each response, not outputs of an inversion. The present paper calls them "reconstructed" and "required". There is no fitting algorithm, no search of the nine-parameter space and no uncertainty in [32].
- Experiment or theory, and does the paper treat it as the right one? A model with many co-varied parameters. The paper treats one of the parameters as an identified quantity.
- Does the source report the opposite or a null result? Not the opposite. The source does state that the Cu plateau is an assumption, and that the vacancy-density scale was chosen with reference to the present paper's trend, so the two papers cite each other for the same numbers.

## 6. Citation verdict

Supports in part. [32] supports that a one-dimensional model with suitable parameter sets can reproduce the seven curve shapes. It does not support that n_VO or n_Cu was identified from the data, or that the Cu–vacancy relation is a finding.

## 7. Consequence

A Critical verdict on C-07 and Major verdicts on C-02, C-03 and C-05 (see 03_scrutiny/group_C.md; C-05 was Critical until the Phase 7 defence pass). Also bears on A-05 and D-08.

Citation id in the citations table: C-001
