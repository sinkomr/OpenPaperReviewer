# Group C

### C-01: APB cell below the 18 configurations

**Check.** Read from Fig. 2f, the APB line (about −29.655 eV) lies below all 18 points; the lowest, #11, is about −29.605 eV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2f
- **Summary:** The plot shows it.

### C-02: 8a vacancies least favourable

**Claim (verbatim).** "with vacancies at the 8a sites being the least energetically favorable (Configurations #12–18)" (§2.3, p. 10)

**Internal evidence.** Read from Fig. 2f (±0.005 eV; #18 about ±0.05): #12 −29.49, #14 −29.48, #15 −29.51, #16 −29.43 are as low as or lower than #1 −29.42, #2 −29.44, #3 −29.45, #6 −29.43, #8 −29.44, #9 −29.42. Mean of #12–18 is about −29.37 eV against −29.48 eV for #1–11. #13, #17 and #18 are the highest.

**Literature.** Not needed.

**Alternatives.** Differences in vacancy clustering, not site type, could set the order.

**Standard practice.** Report the site occupancy of each configuration (P-3).

**Strongest reading.** On average the #12–18 set is about 0.1 eV per Ga₂O₃ higher, and the three highest configurations belong to it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2f
- **Would settle it:** Table of configurations with vacancy sites and energies.
- **Summary:** True of the average, not of each configuration.

### C-03: comparison with ref. 31 energies

**Claim (verbatim).** "almost all their reported energies lie above that of our ordered APB phase, with only their lowest-energy configuration exhibiting comparable energy." (§2.3, p. 10)

**Internal evidence.** No numbers from ref. 31 or a conversion to a common reference are shown.

**Literature.** Ref. 31 (preprint and supporting information) reports only energies relative to its own γ structures, in meV/atom, computed mainly with a different code [C-002]. Total energies from different codes and pseudopotentials have different zeros. The published version was not opened.

**Alternatives.** A comparison of raw totals, or of relative scales against different reference points, would produce an apparent ordering with no physical meaning.

**Standard practice.** Energies must be referenced to a common phase such as β computed identically (P-14).

**Strongest reading.** Nothing about the ordering between the APB cell and ref. 31's structures is established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §2.3, p. 10; C-002
- **Would settle it:** Recompute ref. 31's lowest structures with the present settings, and report all relative to β.
- **Summary:** The source as read gives no energy comparable with the paper's.

### C-04: APB, β and α energies

**Check.** Values are given in the text (APB −29.65, β −29.82, α −29.69 eV per Ga₂O₃), so APB is 0.17 eV above β and 0.04 eV above α. PBE, fixed settings; α and κ cells are not shown. Taken as calculation results.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: §2.3, p. 10
- **Summary:** Stated DFT results, used within their scope.

### C-05: stable with anisotropic distortion

**Claim (verbatim).** "the vacancy-ordered APB configuration is stable showing an anisotropic lattice distortion" (§3, p. 12–13)

**Internal evidence.** No figure, table or number gives a distortion; the sentence is followed by a broken cross-reference. Methods describe relaxation of atomic positions in rectangular cells with stated lattice constants and no cell relaxation. Convergence of a relaxation shows a stationary configuration, not dynamical stability.

**Literature.** None cited.

**Alternatives.** A distortion, if seen, may be an artefact of the chosen fixed cell.

**Standard practice.** Cell-shape relaxation with lattice parameters reported, and phonons or molecular dynamics for stability (P-15).

**Authors' likely reply.** §2.3, p. 9 reports that structural relaxations confirm the stability of the ordered arrangement. That supports a locally stable relaxed structure, not the distortion. No abstract claim or conclusion is derived from the distortion: the strain comparison in §3, p. 13 is argued from the boundary planes.

**Strongest reading.** The arrangement relaxes without reconstructing; a distortion is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §3, p. 12–13; §4
- **Would settle it:** Relaxed lattice parameters of the APB cell against the cubic reference.
- **Summary:** Relaxation supports a locally stable arrangement; no data or cell relaxation support the stated distortion.

### C-06: measured 4.4 eV edge

**Check.** Fig. 2i gives direct-Tauc intercepts of 4.38 eV (as-implanted) and 4.44 eV (300 °C); no uncertainty or fit range. The value for the implanted bilayer agrees with 4.38 ± 0.02 eV in ref. 37 [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2i; C-001
- **Summary:** An apparent direct edge near 4.4 eV is measured.

### C-07: calculated gap matches measured

**Claim (verbatim).** "the calculated electronic bandgap associated with APBs closely matches the measured optical bandgap." (Abstract)

**Internal evidence.** HSE06 with 32 % exact exchange gives 4.5 eV (Fig. 2h); measured 4.38–4.44 eV. The numbers agree within about 0.1 eV. The model is a periodic array of ordered boundaries without Ni; the as-implanted sample, by the paper's account, has random ones. From Fig. 2h the valence maximum lies slightly away from Γ, so 4.5 eV is the Γ value. The mixing fraction is taken from studies that reproduce the β gap.

**Literature.** Calculations for disordered γ cells without this boundary arrangement also lie below β. Ref. 40, using HSE with the same 32 % exchange on PBE-optimised structures, gives 4.13 eV for γ against 4.38 eV for β (−0.25 eV); it quotes 4.67 against 4.82 eV for HSE-optimised structures from a work listed as in preparation [C-009]. Ref. 37 gets 4.55 against 4.69 eV from simulated spectra [C-001]. The APB model's offset from β is −0.3 eV. Absolute values differ between studies, so the offsets are what compare.

**Alternatives.** Any disordered γ arrangement gives a similar calculated gap, so agreement does not select the APB model. The measured β bulk edge by the same method is 4.50 eV against 4.8 eV calculated [C-001], an offset of −0.3 eV which, if it applied here, would move the expected APB edge to about 4.2 eV (estimate).

**Standard practice.** Gaps of the random-vacancy cells computed identically, and uncertainties (P-5, P-11).

**Authors' likely reply.** The abstract sentence states only a numerical match, which holds. The match is offered as support for an APB origin (§3, p. 13), and for that it does not select the model.

**Strongest reading.** The APB model's calculated Γ gap and the measured edge are numerically close.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2h,i; C-001; C-009
- **Would settle it:** HSE gaps of the random-vacancy configurations with the same settings.
- **Summary:** Numbers agree, but the agreement does not single out APBs.

### C-08: optical fingerprint and distinct origin

**Claim (verbatim).** "This distinct bandgap provides a potential optical fingerprint of the APB-containing phase, distinguishing it not only from the β phase, but also from the α, κ and γ phases" (§2.3, p. 10); "ordered APBs provide a distinct structural origin" (§3)

**Internal evidence.** The β comparison in Fig. 2i is with a thin film (printed 4.85 eV; ref. 37 v2 tabulates 4.83) while the samples are implanted layers on bulk (010) β. The text also cites 4.8–5.0 eV for β [32–35]; by their titles these works are on films (records checked only). The text says the measurements are on samples containing ordered APBs, but the as-implanted sample, described as having random APBs, gives 4.38 eV against 4.44 eV at 300 °C, where ordering is reported only in 1–2 nm regions. No sample without APBs is measured.

**Literature.** Ref. 37 [C-001] reports by the same method: bulk (010) β 4.50 ± 0.02 eV, β film 4.83 eV, γ film 4.60 eV, γ/β bilayer 4.38 eV, and states that bulk samples read lower than films. So the separation from bulk β of the same orientation is 0.06–0.12 eV, not about 0.4 eV. That exceeds the quoted ±0.02 eV, but it is no larger than the 0.10 eV the same table shows between (010) and (001) bulk β, and the bilayer is not the same sample form as a bulk crystal. Ref. 36 [C-006] reports no γ.

**Alternatives.** Lower apparent edge from sample thickness or bulk substrate; disorder tail (ref. 37 gives a larger Urbach energy for implanted layers); Ni-related absorption; γ-Ga₂O₃ itself whatever its boundaries. None is excluded.

**Standard practice.** Reference phases in matched sample form and method, an APB-free γ control, and a varied APB density (P-5, P-16).

**Authors' likely reply.** The claim says "potential" fingerprint, the edge lies below the film values for β, α, κ and γ, and the APB model gives a matching gap. The hedge does not supply the missing control: the lower value may belong to the implanted bilayer whatever its boundaries, and calculations for disordered γ without this arrangement also lie below β (C-07).

**Strongest reading.** The implanted and 300 °C layers show an apparent edge near 4.4 eV; nothing shows it is caused by ordered APBs or identifies them.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 2i; §2.3; C-001
- **Would settle it:** Diffuse reflectance on γ films with different APB density and on the bare (010) β substrate, same instrument and analysis.
- **Summary:** The edge is not shown to be specific to APBs: no APB-free control, and bulk (010) β reads within 0.12 eV.

## Group C summary

- Verdicts: 3 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims other groups depend on: C-01, C-05, C-06. Registry changes: none.
