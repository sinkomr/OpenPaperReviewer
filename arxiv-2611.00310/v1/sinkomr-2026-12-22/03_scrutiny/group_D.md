# Group D: Calculations and topology

### D-01: calculations underestimate the flat band

**Check.** Fig. 3e shows no flat feature at E_F near the black arrows, only diffuse weight; the discrepancy is stated, but "qualitatively capture" plus "underestimate the extent" understates that the feature is absent (P-24).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3e
- **Would settle it:** an overlay of calculated and measured dispersions.
- **Summary:** The calculation shows essentially no flat band at E_F.

### D-02: upward dispersion explains the intensity pattern

**Claim (verbatim).** "suggesting that portions of the experimentally observed flat band lie above the Fermi level. This dispersion combined with matrix element effects likely leads to the observed intensity distribution." (p. 4)

**Internal evidence.** The computed band of Fig. 3a lies wholly above E_F, so it cannot predict which momenta are occupied. No matrix-element calculation or photon-energy or polarization test is shown.

**Literature.** Matrix elements do modulate ARPES intensity [C-012].

**Alternatives.** Several distinct bands or surface states giving separate patches.

**Standard practice.** Polarization and hν dependence (P-22).

**Strongest reading.** The explanation is a possibility.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a,e; C-012
- **Would settle it:** polarization-dependent data and a one-step or matrix-element calculation.
- **Summary:** An untested explanation resting on a band that does not cross E_F.

### D-03: large Chern numbers on kz planes

**Claim (verbatim).** "Theoretical analysis [24] of the Chern number reveals that kz -planes away from the Weyl nodes exhibit enhanced topological character with large Chern numbers (C = −6 and C = −9) [24]." (p. 4)

**Internal evidence.** Citation only.

**Literature.** Only the abstract of ref. [24] could be read [C-010]. It reports a high-Chern-number phase that is triggered by applying tension, with the Weyl nodes moved and annihilated. It does not state -6 or -9 for the unstrained crystal.

**Alternatives.** The values may belong to strained structures.

**Standard practice.** Check against the Hall conductivity (P-12). One Chern unit per layer spacing d = c/3 = 4.39 Å gives σ = (e²/h)/d = 3.874e-5 S / 4.39e-10 m = 882 S/cm. The measured anomalous Hall conductivity is 1130 S/cm [C-011], an average |C| near 1.3 over kz. Planes with -6 or -9 over a large kz range would need strong cancellation. This estimate is a consistency flag, not a disproof.

**Strongest reading.** Ref. [24] finds high Chern numbers under some conditions.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Low
- **Basis:** C-010; C-011
- **Would settle it:** the full text of ref. [24]: the structure (strained or not) and kz range for C = -6, -9.
- **Summary:** Source not accessible beyond an abstract that ties high Chern numbers to tension.

### D-04: the observed flat band is topological

**Claim (verbatim).** "The flat band observed in our data is located within these topologically non-trivial regions of momentum space, placing it within the strongly topological low energy electronic structure of Co3 Sn2 S2 ." (p. 4)

**Internal evidence.** The data are taken at one photon energy (130 eV, stated as near L) with no kz determination shown in the main text; the paper also calls the feature kz-persistent. No Berry curvature, Chern number, Z2 index, edge state or band-inversion test is made for the band. The calculated band it is matched to is not at the measured energy (C-08). A Chern number of a kz plane is a property of all occupied bands on that plane, not of one band that happens to cross it.

**Literature.** Co3Sn2S2 is a magnetic Weyl semimetal [C-009], so it has topological bands; that does not label each band. Kagome models and CoSn show SOC-gapped flat bands with non-zero Z2 [C-017], for a different material.

**Alternatives.** A trivial surface or disorder-derived state; ref. [27] attributes its E_F flat band to a surface state [C-001].

**Standard practice.** An independent determination of the band's topology from a calculation that reproduces it (P-10).

**Strongest reading.** A flat feature is seen in a material that hosts topological bands.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p. 4, Fig. 3a,d
- **Would settle it:** a calculation that reproduces the measured band at E_F and computes its Berry curvature or invariant.
- **Summary:** Nothing determines the topological character of the observed feature.

### D-05: DMFT renormalises the flat band

**Check.** The evidence is Fig. S7, not supplied. The method is FLEX-DMFT at U = 3 eV, J = 0.9 eV; no renormalization factor is quoted in the text. The conclusion leans on it.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 5
- **Would settle it:** Fig. S7 and a mass-enhancement value.
- **Summary:** Evidence only in missing supplement.

### D-06: spin-polarised Co-d states at E_F

**Check.** The evidence is Fig. S8, not supplied. Expected for this half-metal, but not shown.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5
- **Would settle it:** Fig. S8.
- **Summary:** Evidence only in missing supplement.

### D-07: calculated Co moment

**Check.** 0.34 µB per Co against a saturated moment of 0.3 µB per Co quoted from experiment [C-001]; Fig. 4h's 0.94 µB per f.u. is 0.31 per Co.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4h; C-001
- **Summary:** Agrees with experiment to about 10%.

## Group D summary

- Verdicts: 1 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: D-04
- Registry changes made in this phase: none
