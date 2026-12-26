# Phase 3: Group B, WSe2 transient response

### B-01: Photoinduced absorption at the trion energy at 0 V

**Claim (verbatim).** "In the neutral regime (VG = 0 V), we find that a negative PA signal emerges at the trion energy" (Results, p. 8; Fig. 2a, d, g)

**Internal evidence.** Fig. 2a, d, g show negative ΔR/R near 1.686 eV while the equilibrium spectrum has no feature there. A second negative lobe near 1.712 eV belongs to the exciton line shape. The extracted trace reaches -5.5 % near 100 fs and recovers to -2.6 % at 2 ps.

**Literature.** Not a citation claim.

**Alternatives.** A coherent artefact would not last picoseconds. A shift or broadening of the exciton line cannot by itself make a separate narrow dip 29 meV below the exciton, separated from the main lobe by a local minimum of the signal magnitude.

**Standard practice.** One device, one fluence (P-9, P-10).

**Strongest reading.** A long-lived negative feature appears at about 1.686 eV in the gate condition without a static trion peak.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a, d, g
- **Summary:** The negative feature is visible in map, spectrum and trace.

### B-02: Photoinduced absorption read as optical trion formation

**Claim (verbatim).** "We therefore interpret the pure PA signal obtained at VG = 0 V as a direct signature of the all-optical formation of trions." (Results, p. 9; Abstract)

**Internal evidence.** The feature sits 29 meV below the exciton absorption peak, near the energy where positive signal appears on gating (Fig. 2e, f, about 1.684-1.690 eV).

**Literature.** The paper cites refs. 31 and 53 for similar trion absorption in WSe2; neither was read [C-004, C-005].

**Alternatives.** Exciton-biexciton absorption would be expected nearer the exciton (binding about 20 meV, from recollection, not verified). Probe-induced creation of a trion next to a pump-generated carrier is the same physics stated differently: the signal shows that photocarriers are present and can bind the probed exciton. Neither a fluence series nor hole-side gating is shown.

**Standard practice.** A fluence dependence (P-10) would help separate carrier-assisted from two-exciton absorption; it is not essential.

**Strongest reading.** A photoinduced absorption at the trion resonance indicates that the pump makes trion transitions available in a nominally neutral sample.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d, g
- **Summary:** The energy and the gate dependence fit a trion-related induced absorption; a fluence series is absent.

### B-03: No direct charge generation expected for the WSe2 pump

**Claim (verbatim).** "direct charge photogeneration is not expected to be significant for our pump photon energy slightly above the neutral A exciton resonance. 55" (Results, p. 9)

**Internal evidence.** The pump is 1.88 eV and the exciton 1.715 eV, an excess of about 165 meV.

**Literature.** Kozawa et al. [C-006] study photoluminescence excitation and relaxation under band-nesting excitation; the copy read reports nothing on free-carrier yield near the A exciton. For hBN-encapsulated WSe2 the free-particle gap is about 1.890 eV [C-007], so the pump photon is at the gap, not well below it.

**Alternatives.** Direct generation of unbound pairs near the gap edge, within the pump bandwidth (not stated), is possible.

**Standard practice.** The excess energy should be compared with the exciton binding energy (about 170 meV [C-007]), not only with the exciton line.

**Strongest reading.** The pump is nominally 10 meV below the gap, so direct generation is probably small but is not excluded, and the cited source does not show it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006; C-007
- **Would settle it:** A measurement with the pump well below the gap (for example resonant with the exciton) at 0 V.
- **Summary:** The cited work does not address the point and 1.88 eV lies at the quasiparticle gap.

### B-04: Excitons dissociate and the carriers form trions

**Claim (verbatim).** "a fraction of the exciton population dissociates into free carriers, 56 which then bind to the ground state excitons to form trions." (Results, p. 9)

**Internal evidence.** No measurement in the paper follows free carriers or their origin.

**Literature.** Borzda et al. [C-008] report charge photogeneration in few-layer MoS2, a different material and thickness. Handa et al. [C-009] report about 10 % dissociation (above-gap excitation, 293 K) in monolayer WS2 exfoliated from vapour-transport crystals, so dissociation can occur; they also report that it is suppressed in low-defect monolayers from flux-grown crystals, the growth method this paper names for its TMDs (p. 5). Neither source establishes the pathway for these samples.

**Alternatives.** Carriers may come from direct generation at the gap edge (B-03), from defect-assisted processes, or from resident carriers below the absorption detection limit. The wording "bind to the ground state excitons" is not meaningful for a ground state with no excitons; Fig. 2j shows binding to photoexcited excitons.

**Standard practice.** A pump-energy or fluence dependence would be needed to choose a pathway.

**Strongest reading.** Photogenerated carriers are the likely source of the induced absorption; which process makes them is not determined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2j; C-008
- **Would settle it:** Pump-photon-energy dependence of the 0 V induced absorption across the gap.
- **Summary:** The dissociation pathway is assumed, not measured.

### B-05: Formation within 150 fs

**Check.** The 0 V trace has a 10-90 % rise of about 160 fs, equal to the response of the instrument, so the data set an upper limit (P-3). The paper says "suggests", which matches.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2g
- **Summary:** The induced absorption rises as fast as the instrument can resolve.

### B-06: Slow rise at 1 V in WSe2

**Claim (verbatim).** "In the intermediate doping regime, however, where there is an overall positive PB associated with trions, the rise time appears much slower, with the signal continuing to increase up to ∼ 1 ps." (Results, p. 10; Fig. 2h)

**Internal evidence.** Points extracted from the vector graphics of Fig. 2h: 1.67 % at 100 fs, 2.71 % at 200 fs, 3.31 % at 300 fs, 3.64 % at 500 fs, 3.79 % at 800 fs, 3.47 % at 2000 fs. The signal reaches 90 % of its maximum by about 350 fs; the 10-90 % rise is about 340 fs, against about 170 fs at 2 V and 160 fs at 0 V. The fit curve gives the same (10 to 347 fs).

**Literature.** Not a citation claim.

**Alternatives.** The literal statement, that the signal keeps rising to about 0.8 ps, is true and the rise is slower than at 0 and 2 V, but the last 10 % of a flat top sets the "1 ps". The conclusion restates it as a slow rise time "of the order of ∼ 1 ps" (p. 15), about three times the time to 90 % of the maximum.

**Standard practice.** A stated definition of rise time and the fitted τR with uncertainty are missing (P-2).

**Strongest reading.** At 1 V the trion signal rises about twice as slowly as at 0 or 2 V, over a few hundred femtoseconds, and creeps to a flat maximum near 0.8 ps.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2h
- **Would settle it:** A table of rise times by one stated definition for 0, 1 and 2 V.
- **Summary:** The rise is slower but is mostly complete by 0.35 ps; "up to 1 ps" describes a flat top.

### B-07: Fast rise at 2 V

**Check.** Extracted points: 10-90 % rise about 170 fs, 90 % reached near 100 fs after time zero. This is at the instrument limit.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2i
- **Summary:** The strong-doping rise is instrument limited.

### B-08: Opposite-sign signals at one energy

**Check.** The 0 V dip and the 1 V and 2 V positive peaks lie at 1.684-1.690 eV (Fig. 2d-f), and their decays differ (Fig. 2g, i). The positive peak has a negative partner near 1.665 eV, so it includes a shift of the trion line as well as loss of strength (P-11), which the paper acknowledges as "bleach/shift" (Fig. 2k).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d-f
- **Summary:** Both features lie within a few meV of each other with opposite sign.

### B-09: Fit follows the data

**Check.** The fit curves overlay the points in Fig. 2g-i within the symbol size. Agreement of a model with about ten free parameters does not by itself select the decomposition (see C-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2g-i
- **Summary:** The curves follow the plotted points.

## Group B summary

- Verdicts: 6 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-03
- Registry changes made in this phase: none
