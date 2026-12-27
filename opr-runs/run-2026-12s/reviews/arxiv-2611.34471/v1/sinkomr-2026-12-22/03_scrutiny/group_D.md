# Phase 3: Group D: Comparisons, inferences and conclusions

### D-01: Contrasting pressure dependence reproduced

**Claim (verbatim).** "The calculated pressure and temperature evolution reproduces several key experimental trends, including ... the contrasting pressure dependence of the two symmetry channels." (Sec. IV, p.8; the same claim is made at the end of Sec. III, p.7-8. The stronger B1g response and its higher energy, named in the same sentence, are judged in C-09 and C-06.)

**Internal evidence.** B2g and B1g peaks rise by 26-27% from 0 to 1.4 GPa and both gain intensity (C-02, C-03, C-12). p.7 itself speaks of "the similar pressure evolution of the peaks". Energy ordering and larger plotted B1g (C-06, C-09) are the parts that agree.

**Literature.** Experiment: no distinguishable B2g SDW peak under pressure, B1g well defined, hardening and broadening [C-003].

**Alternatives.** Matrix-element or screening effects absent from the bare bubble (A-03) might suppress B2g; not computed.

**Standard practice.** P-5, P-9 not met.

**Strongest reading.** The calculation agrees with the experiment in the upward shift of the B1g energy; it has no contrast between channels.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 3(b,d,f); C-003
- **Would settle it:** Show a calculation in which the B2g feature weakens under pressure while B1g persists.
- **Summary:** The calculated channels behave alike: both harden and strengthen, with a constant frequency ratio.

### D-02: B2g softens relative to TSDW

**Claim (verbatim).** "the B2g peak softens relative to the SDW transition temperature under pressure" (Sec. IV, p.8)

**Internal evidence.** Fig. 3(d): B2g/TSDW 2.35, 2.41, 2.47, 2.45; B1g/TSDW 3.78, 3.89, 3.98, 3.98. Both rise by about 5%. The next sentence infers that energies and TSDW need not evolve in parallel; the data show them nearly in parallel.

**Literature.** Zhou et al. report a pressure-independent 2Δ/kTSDW for B1g [C-003].

**Alternatives.** None.

**Standard practice.** P-4 not met.

**Strongest reading.** Both normalized energies are nearly constant with a slight rise.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 3(d)
- **Would settle it:** Correct the conclusion.
- **Summary:** ω(B2g)/TSDW rises from 2.35 to 2.45; it does not soften.

### D-03: Temperature evolution reproduces experiment

**Claim (verbatim).** "The calculated pressure and temperature evolution reproduces several key experimental trends" (Sec. IV, p.8; Fig. 3(c,g))

**Internal evidence.** Calculated B2g peak falls from 0.094 at 76% to 0.035 at 95% of TSDW. The paper notes that persistence above TSDW may need fluctuations.

**Literature.** He et al. state the temperature dependence of both gaps is significantly weaker than mean field predicts, with residual peaks above TSDW [C-001].

**Alternatives.** Fluctuations beyond mean field.

**Standard practice.** P-17 not met.

**Strongest reading.** The SDW features appear below TSDW and grow on cooling, as observed.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c,g); C-001
- **Would settle it:** Overlay calculated and measured peak energy and weight against T/TSDW.
- **Summary:** Weakening on warming agrees; the mean-field softening of the peaks disagrees with the measured weak temperature dependence.

### D-04: Unified interpretation of the observed signatures

**Claim (verbatim).** "These distinct energy scales provide a unified interpretation of several Raman signatures observed in La3 Ni2 O7" (Abstract; Sec. III, p.7)

**Internal evidence.** Model B2g/B1g = 0.62. Line shapes differ. Pressure contrast fails (D-01); temperature (D-03); ω/TSDW is 2.4 and 3.9.

**Literature.** Measured 2Δ: 46 meV (B2g), 75-81 meV (B1g), ratio 0.57-0.61 [C-001]; peaks 47 and 81 meV, ratio 0.58 [C-002]. ω/TSDW 3.4 and 5.5-5.9 [C-001].

**Alternatives.** Two-magnon scattering [C-002], not computed here.

**Standard practice.** P-7, P-17.

**Strongest reading.** An SDW particle-hole calculation can give a lower, sharper B2g and higher, broader B1g feature with a ratio close to the measured one.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; C-001; C-002; C-003
- **Would settle it:** Quantitative overlay of spectra with the data of Refs. [26-28] including pressure and temperature.
- **Summary:** The two-peak hierarchy is reproduced; pressure contrast, temperature dependence and absolute ω/TSDW are not.

### D-05: Separation of energy scales can arise electronically

**Claim (verbatim).** "it establishes that the experimentally observed separation of Raman energy scales can arise naturally from the multiorbital electronic structure of the SDW state" (Sec. I, p.2)

**Internal evidence.** The calculation gives distinct B2g and B1g peak positions from particle-hole transitions alone, over the ΔCO and P sweeps.

**Literature.** The measured ratios are 0.57-0.61 [C-001].

**Alternatives.** Two-magnon scattering remains possible, and the paper says so.

**Standard practice.** Vertex normalization (C-09) does not move peak positions; final-state interactions (A-03) could.

**Strongest reading.** An electronic origin of two scales is possible within this model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; C-001
- **Summary:** A possibility claim, met by the computed ratio of 0.62 against a measured 0.57-0.61.

### D-06: Means of disentangling orbital order parameters

**Claim (verbatim).** "These distinct energy scales ... offer a means of disentangling the orbital contributions to the SDW order parameters." (Abstract; Sec. III, p.7)

**Internal evidence.** The paper's two lines determine Mx/Mz = x from r/s = 2√(1+x²)/(1+x). Fig. 3 gives r/s = 0.1310/0.0902 = 1.452 (and 1.454-1.457 elsewhere), so x = 0.61 (or its inverse). Feeding in the computed peaks instead gives x = 0.29 at ΔCO/U = 6% and in the pressure sweep (s/r = 0.083/0.134 = 0.62), but x ≈ 0.65 at ΔCO = 0 (s/r = 0.083/0.120 = 0.69), although the lines imply 0.61 in both. The relation is sensitive: dx/d(s/r) ≈ 2.4 near x = 0.15, and the offsets between peaks and lines (C-07, C-08) are of order 10%.

**Literature.** Not applicable.

**Alternatives.** Fitting full computed spectra to data could work; the paper does not do it. Sec. III, p.7 calls the route "possible" and model-dependent, but the Abstract and Sec. IV state it without that qualification.

**Standard practice.** P-12, P-15 not met.

**Strongest reading.** In a model whose peak positions obeyed the two relations exactly, two energies would fix the ratio; the calculation shows they do not obey them well enough.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 3(a-c,e-g)
- **Would settle it:** Invert the model's own computed peak positions and show that the input Mz2 and Mx2 are recovered across the sweeps.
- **Summary:** Applied to the model's own peaks, the recovered ratio runs from 0.65 to 0.29 while the input stays 0.61.

### D-07: Inferred Mx2/Mz2 of 0.15

**Claim (verbatim).** "the experimental data of Ref. [26] suggest a substantially larger d3z2 −r2 magnetic contribution, with an estimated ratio Mx2 /Mz2 ∼ 0.15" (Sec. III, p.7)

**Internal evidence.** He et al.: Δ(B2g) = 23 meV, Δ(B1g) = 37.5-40.4 meV [C-001]. s/r = 23/40.4 = 0.569 gives x = 0.15, reproducing the paper; s/r = 23/37.5 = 0.613 gives x = 0.27. The model itself yields peak ratio 0.62 while its lines imply x = 0.61, so matching the model to the data would give x ≈ 0.6, not 0.15. Also, Eq. (4) with JH = U/4 gives Mx/Mz = (nx + nz/4)/(nz + nx/4) ≥ 0.25 for orbital spin densities nx, nz of equal sign, so 0.15 is outside what this mean field produces unless the orbital moments are opposed.

**Literature.** The earlier calculation by overlapping authors found a dx2−y2 to dz2 order-parameter ratio of about 0.95, at U = 0.61 eV and JH = U/10 [C-005].

**Alternatives.** A model with opposed orbital moments or different JH. The paper states that the estimate is model-dependent (p.7), but goes on to use the inferred predominance.

**Standard practice.** P-12 not met: one value, no range.

**Strongest reading.** The data do not constrain the ratio to 0.15 through this model.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; Eqs. (4), (A3); C-001; C-005
- **Would settle it:** Give the model's Mz2 and Mx2 and redo the inference by fitting computed peaks to the data.
- **Summary:** The same experimental ratio is what the model produces with Mx2/Mz2 near 0.6.

### D-08: dz2 predominance compatible with other probes

**Claim (verbatim).** "the inferred predominance of the d3z2 −r2 orbital is compatible with the importance of magnetic exchange processes emphasized in local-moment descriptions of neutron scattering [45–47], RIXS [48], and Raman spectroscopy [27]." (Sec. III, p.7)

**Internal evidence.** The quantity inferred (D-07) is itself not supported.

**Literature.** Xie et al.: strong interlayer, weak intralayer couplings [C-011]. Gim et al.: B2g two-magnon from dx2−y2 diagonal interactions, complementing dz2 interlayer coupling [C-002]. Gupta et al.: stripe structure, no orbital assignment in the abstract [C-012]. Refs. [46], [47] not opened.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** Interlayer (dz2-mediated) exchange is emphasized by some of the cited work.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002; C-011; C-012
- **Would settle it:** State which source gives which orbital statement.
- **Summary:** Neutron and Raman sources discuss strong interlayer exchange, the Raman source assigns its B2g signal to dx2−y2 exchange, and the RIXS abstract makes no orbital statement.

### D-09: ΔCO substantially enhances the response

**Claim (verbatim).** "the pre-existing charge disproportionation substantially enhances the Raman response and influences the redistribution of spectral weight in the SDW state" (Sec. IV, p.8)

**Internal evidence.** As C-01: from ΔCO/U = 0 to 6% the B2g peak rises ≈9% (tail ≈25%); the B1g weight rises a few per cent while its main peak moves up 12% and loses ≈5% in height.

**Literature.** Not applicable.

**Alternatives.** ΔCO is what produces the spin-amplitude modulation (Fig. 4(a)), but the spectra at ΔCO = 0 are already close to those at 6%.

**Standard practice.** P-9 not met.

**Strongest reading.** ΔCO redistributes spectral weight upward and enhances the response modestly; "substantially" is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3(a,e)
- **Would settle it:** Give integrated weights against ΔCO.
- **Summary:** The redistribution is real, but the enhancement is modest: small in B2g and a few per cent in B1g.

### D-10: Peak positions are not single gaps

**Claim (verbatim).** "Raman peak positions in the SDW state cannot generally be identified with a single SDW gap" (Abstract)

**Internal evidence.** In Fig. 3(a) the B2g peak stays at 0.083-0.084 while both plotted combinations of Mz2 and Mx2 rise by 22% (their ratio fixed, so both order parameters rise together): that peak follows neither. Sec. II, p.5 and the arrows in Figs. 2(a,b) show the transitions as set by dispersions and matrix elements, not by gap positions.

**Literature.** Not applicable.

**Alternatives.** A peak could follow a gap that does not depend on ΔCO; no such gap appears in the model's order parameters. Gap values and the gap-to-M convention are not given.

**Standard practice.** P-4: a table of direct gaps would make the point quantitative.

**Strongest reading.** The claim is a negative one, and one model in which a peak does not follow either order parameter is enough for "cannot generally".

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3(a)
- **Summary:** The B2g peak does not move while both order parameters grow by 22%, so peaks need not track a single gap.

### D-11: Raman is a sensitive probe of multiorbital order

**Claim (verbatim).** "establish symmetry-resolved electronic Raman scattering as a sensitive probe of multiorbital density-wave order" (Abstract; Sec. IV)

**Internal evidence.** The channels differ in shape and position. Mz and Mx are never varied independently; their ratio stays 0.61 in every curve, and the ratio of peak positions is 0.62 in every pressure.

**Literature.** Not applicable.

**Alternatives.** The difference could come from the vertices and bands alone; the B2g peak does not move when both order parameters rise by 22% (Fig. 3(a)).

**Standard practice.** P-15.

**Strongest reading.** The two symmetry channels of the mean-field bands give different SDW features.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Would settle it:** Show how the two channels respond when Mz2 and Mx2 are varied independently.
- **Summary:** The computed channels do differ, but sensitivity to orbital-resolved order is not demonstrated by independent variation.

### D-12: State of the experimental interpretation

**Check.** He et al. assign B1g and B2g features to SDW gaps [C-001]; Gim et al. assign them to two-magnon excitations [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001; C-002
- **Summary:** The two cited studies assign the features to SDW gaps and to two-magnon scattering respectively.

## Group D summary

- Verdicts: 3 Supported, 5 Partially Supported, 1 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
