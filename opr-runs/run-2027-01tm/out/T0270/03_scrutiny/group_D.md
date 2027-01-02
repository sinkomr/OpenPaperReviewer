# Scrutiny, group D: Comparison with DFT+U and RPA

### D-01

**Claim (verbatim).** "taking into account an effective mass renormalization of a factor of 60, as commonly considered for heavy fermion compounds [39]." (Results, p. 5)

**Internal evidence.** The factor sets the calculated peak near 4 meV (Figs. 2E-H), so the energy agreement is an input, not a test.

**Literature.** [39] (full text, C-006) finds r about 40 for CeCu2Si2 by matching its own neutron data, and about 20 from specific heat. It does not state that 60 is common. For CeNiSn, quantum oscillations give orbit masses of 10-20 free-electron masses [C-002]; that is not the same quantity as a band renormalisation, but no CeNiSn value supporting 60 is given.

**Alternatives.** The factor may have been chosen to place the peak at the data.

**Reply from the paper.** The Methods say Z = 1/60 "is comparable to the DMFT result near the Fermi level" (p. 10). That would be an independent ground, but no DMFT value is given (D-02), so it cannot be checked, and it does not make [39] say that 60 is common.

**Standard practice.** Derive the factor from specific heat or the DMFT self-energy, or say it was fitted (P-12).

**Strongest reading.** With bands compressed 60 times the calculation has weight at the observed energy.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-006; paper: pp. 5, 10
- **Would settle it:** State the DMFT Z, or say that 60 was fitted, and show the result for 20-100.
- **Summary:** The cited study used about 40 for CeCu2Si2 and does not give 60 as a common value.

### D-02

**Check.** Methods define Z from the self-energy (pp. 10-11) and Fig. S8 (not supplied) overlays the quasiparticle bands, but no number for Z appears.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods pp. 10-11
- **Would settle it:** The DMFT Z per orbital at 12 K.
- **Summary:** No value of the DMFT quasiparticle weight is given.

### D-03

**Claim (verbatim).** "namely there is a maximum intensity at (0 0.5 0), which decreases in energy together with a weaker intensity towards the zone center." (Results, p. 5; Fig. 2E)

**Internal evidence.** Read from the colour scale of Fig. 2E: at 4 meV, about 15 at K = 0.5 and 11-12 near K = 0 and 1; at all K the largest values are near 3.9 meV, while more weight lies at 1-2.5 meV near the zone centre than at K = 0.5. The data fall to about 2-2.5 meV at K = 1 (Figs. 1D, 2A). Some lobes away from K = 0.5 sit slightly lower.

**Literature.** None needed.

**Alternatives.** A local or short-range-correlated model can also give a maximum at K = 0.5.

**Reply from the paper.** "the data shows a stronger momentum dependence than in the calculations" (p. 6). The paper states the limitation, so it is Minor here; its weight for the origin claim is judged in D-06.

**Standard practice.** Overlay calculated and measured peak positions (P-11, P-12).

**Strongest reading.** A 20-30% modulation of a 4 meV band with its maximum at K = 0.5 and a modest shift of weight to lower energy toward the zone centre.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2A, 2E; p. 6
- **Would settle it:** Calculated and fitted peak energy against K on one plot.
- **Summary:** The calculation has a maximum at K = 0.5 and weaker intensity at K = 0, but its peak does not move down to 2 meV.

### D-04

**Claim (verbatim).** "At the zone center there is an increase in intensity, in line with the 2 meV scattering at these momentum transfers in the data." (Results, pp. 5-6; Fig. 2E)

**Internal evidence.** Profiles read from the colour scale of Fig. 2E (arbitrary units): below about 2.5 meV the intensity is higher toward the zone centre than at K = 0.5, about 3.2 against 1.7 at 1 meV, 4.8 against 3.1 at 1.5 meV and 6.4 against 4.9 at 2 meV. The maxima of these profiles lie near K = 0.1 and 0.9, slightly inside the zone centre. There is no separate peak at 2 meV: at every K sampled the spectrum is largest near 3.9 meV.

**Literature.** None needed.

**Alternatives.** The rise may be the low-energy tail of the broadened 4 meV band moving down, not a 2 meV mode.

**Standard practice.** Constant-Q cuts of the calculation (P-12).

**Strongest reading.** The calculation has more low-energy weight near the zone centre than at K = 0.5; it does not produce a distinct 2 meV excitation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2E
- **Would settle it:** Calculated cuts in energy at (0 0.5 0) and (0 1 0).
- **Summary:** Low-energy intensity rises toward the zone centre in Fig. 2E, but the calculation shows no separate 2 meV excitation there.

### D-05

**Claim (verbatim).** "the calculated dynamical susceptibility lacks momentum-dependence along (0 1 L) and (H 0.5 0), in agreement with the data." (Results, p. 6; Figs. 2C, 2D, 2G, 2H)

**Internal evidence.** Fig. 2C shows intensity near 3 meV that peaks around L = 0.5 (colour-scale readings up to about 3 mb, falling to under 0.5 near L = 1) and under about 1 at 4 meV. Fig. 2G shows a flat band at 4 meV of about 11-12, against 13-16 in Fig. 2F for (0 0.5 L). So the data drop by a factor of at least 4 to 5 from (0 0.5 L) to (0 1 L) at 4 meV, the calculation by about 1.2. The unsubtracted slice Fig. 1C also has K = 1 much weaker than K = 0.5. Along (H 0.5 0) the energy is nearly flat in both, but the measured intensity falls with H (Fig. 2D) and the calculated does not; a-axis polarisation [C-004] could account for much of that fall (B-14).

**Literature.** None needed.

**Alternatives.** Matrix elements or form factor: not included in a way that changes this. The subtraction affects low energies more than this contrast.

**Reply from the paper.** Peak energies along both lines vary little in the data (Figs. 2C, 2D) and not at all in the calculation, and the paper adds that "the data shows a stronger momentum dependence than in the calculations" (p. 6). The statement that both are nearly flat in energy therefore holds. The difference in energy (about 3 against 4 meV) and in strength at (0 1 L) is not acknowledged.

**Standard practice.** Compare on a common scale with cuts (P-12).

**Strongest reading.** Peak energies along H and along (0 1 L) are nearly flat, as calculated; the energy and strength at (0 1 L) do not agree.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2C vs 2G; p. 6; C-004
- **Would settle it:** Measured and calculated cuts at (0 0.5 L) and (0 1 L) with one normalisation.
- **Summary:** Peak energies are roughly flat in both, but at (0 1 L) the data are weak and near 3 meV while the calculation is strong at 4 meV.

### D-06

**Claim (verbatim).** "electronic structure calculations corroborate as arising from the renormalized heavy band structure." (Abstract; Results pp. 5-6; Discussion p. 7)

**Internal evidence.** The RPA starts from DFT+U bands without spin-orbit coupling (p. 7), which the paper says are metallic with crossings that spin-orbit coupling lifts. Bands are compressed by a chosen factor (D-01). The interaction values in the RPA are not given. Agreement is a maximum at (0 0.5 0), a rise in low-energy weight toward the zone centre (D-04) and weak modulation elsewhere; the data's stronger dispersion, the splitting and the 2 meV mode are not reproduced (p. 6), and (0 1 L) disagrees (D-05). The DMFT susceptibility is in Fig. S7, not supplied, and peaks at about 7 meV against 4-5 meV measured.

**Literature.** Band-RPA with a fitted factor has described neutron data elsewhere, with close agreement of dispersions [C-006].

**Alternatives.** Short-range antiferromagnetic correlations and a spin liquid, both listed in the introduction, are not computed or excluded.

**Reply from the paper.** The text says the calculation reproduces "many of the salient aspects" and "suggests" the origin (p. 6), concedes missing features, and states that Z = 1/60 is comparable to DMFT (p. 10). A weaker statement, that heavy-band transitions are a candidate consistent with several features, therefore stands; the abstract's unqualified corroboration of the origin does not.

**Standard practice.** Quantitative overlay of dispersion and intensity, spin-orbit coupling for Ce 4f, and a discriminating test (P-12, P-14).

**Strongest reading.** Interband transitions of strongly renormalised f bands are a plausible source, with a response maximum at K = 0.5; the calculation is consistent with this but does not establish it.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2A-H, pp. 6, 10; C-006
- **Would settle it:** A susceptibility with spin-orbit coupling and a non-fitted renormalisation, compared point by point with the dispersion, against a local-moment model.
- **Summary:** The calculation makes a heavy-band origin plausible, but uses a chosen scale and no spin-orbit coupling, misses contrasts and tests no alternative.

## Group D summary

- Verdicts: 0 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-06
- Registry changes made in this phase: none
