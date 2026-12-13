# Group E: Interpretation

Re-read: pp. 4–5 (Discussion), Fig. 2(a) profile, Fig. 2(f), Fig. 3.

### E-01: Identical gaps suggest superconducting coherence extends across the layers

**Claim (verbatim).** "The almost identical superconducting gaps observed on the SnS and NbS2 terminations suggest that superconducting coherence extends across the constituent layers of the misfit structure." (pp. 4–5)

**Internal evidence.** D-01 establishes that the spectra on the two terminations are alike. The inference that the SnS layer itself carries the pairing needs the tunnelling signal on the SnS termination to come from SnS states.

**Literature.** [18] describes the superconductivity of this compound as two-dimensional, with angular Hc2 fitted by the 2D Tinkham model [C-002]; this suggests weak interlayer coupling, which the paper does not discuss.

**Alternatives.** The ordinary alternative is that the tip on the SnS termination tunnels through a single ≈0.3 nm SnS bilayer into the NbS2 layer beneath, so the measured gap is that of NbS2 seen through a thin barrier; identical gaps then follow without any pairing in SnS. Nothing in the paper distinguishes this: no comparison of coherence-peak weight, of decay constant, or of the normal-state LDOS on the two terminations that would show which layer's states dominate the tunnelling.

**Standard practice.** A claim of induced superconductivity in a top layer is normally supported by layer-resolved spectroscopy (e.g. bias-dependent LDOS showing SnS-derived states gapped at EF), or by thickness dependence.

**Strongest reading.** A gap of the same size is measured on both terminations; whether it resides in the SnS layer or is the NbS2 gap seen through it is not determined.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3(b,c), p. 5; C-002
- **Would settle it:** spectra over a wider bias range on both terminations showing that SnS-derived states at EF exist and are gapped, e.g. via tip-height dependence of the gap feature.

### E-02: Proximity effect from NbS2 (ξc ≈ 2 nm ≫ 0.6 nm) explains the same gap on both layers

**Claim (verbatim).** "As the c-axis coherence length of NbS2 is ~ 2 nm [25] and far exceeds the interlayer distance (~0.6 nm) in (SnS)1.17NbS2, Cooper pairs from NbS2 layers diffuse into the neighboring SnS layers and retain high phase coherence…" (p. 5)

**Internal evidence.** The interlayer distance ≈0.6 nm agrees with the step height in Fig. 2(a) and with c/2 ≈ 0.59 nm [C-001]. The paper introduces the mechanism as "one possible scenario" but then states it as fact.

**Literature.** The abstract of [25] [C-005] concerns critical currents and pinning in thin NbS2 flakes; it does not state a c-axis coherence length, and the full text could not be reached, so the ≈2 nm value is unverified. Even if it is right for bulk 2H-NbS2, the cited value is for 2H-NbS2, whereas here NbS2 is a monolayer-like 1H layer between SnS layers, and [18] finds 2D superconductivity in this compound [C-002]. The c-axis coherence length of the misfit compound itself (obtainable from out-of-plane and in-plane Hc2) is the relevant quantity and is not used. The Guillamón et al. STM work [22] confirms bulk 2H-NbS2 superconducts [C-007]; SnS is a semiconductor in bulk ([23], [24] [C-013, C-014], not opened; nothing here turns on them).

**Alternatives.** Tunnelling through SnS into NbS2 (E-01). Intrinsic metallicity of SnS in the misfit due to charge transfer [C-003] could also let the layer carry pairing without proximity from a distant source.

**Standard practice.** Use the compound's own anisotropic coherence lengths; discuss interlayer coupling.

**Strongest reading.** Proximity coupling is a plausible scenario; the paper does not test it, and the number it rests on is taken from a different polytype and could not be verified here.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: p. 5; C-005; C-002
- **Would settle it:** the c-axis coherence length of (SnS)1.17NbS2 from Hc2 anisotropy, plus layer-resolved spectroscopy as in E-01.

### E-03: Bulk 2H-NbS2 has no static long-range CDW

**Check.** [27], read in full (arXiv:1801.08617) [C-006], describes NbS2 as "often considered as the archetypal compound that does not have a charge density wave" and finds only "extremely weak" diffuse satellites attributed to local 1T-like environments. [22], read in full (arXiv:0807.1809) [C-007], finds no CDW in STM on 2H-NbS2. [26] [C-012] was not opened. Supported as worded ("static long-range").

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-04: Hence no CDW complication in the misfit compound; any modulation would stem from the misfit

**Claim (verbatim).** "Consequently, no complication of intertwined long-range order due to CDW [28] would exist in the misfit compound (SnS)1.17NbS2; any existing spatial modulation of the superconducting order parameter may stem from the intrinsic structural mismatch." (p. 5)

**Internal evidence.** The inference runs from bulk 2H-NbS2 (E-03) to a monolayer-like 1H NbS2 layer under strong charge transfer from SnS [C-003], a different electronic situation, without discussion. The paper's own FFT of the NbS2 termination (Fig. 2(f)) shows no superlattice peaks beyond the Bragg peaks, which is direct evidence against a CDW at this surface over the imaged field, but the paper does not use it. "Any existing modulation may stem from the mismatch" also omits other sources of gap inhomogeneity (disorder, vacancies, adsorbates, pair-breaking scattering [C-009]).

**Alternatives.** CDW in the 1H layer suppressed or enhanced by doping; not addressed.

**Strongest reading.** No CDW peaks are seen in the NbS2-termination FFT (Fig. 2(f)), and bulk 2H-NbS2 has no static CDW; so a CDW is unlikely to complicate the gap map, though other sources of gap modulation remain.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5, Fig. 2(f); C-006; C-003
- **Would settle it:** a large-area FFT of the NbS2 termination at low bias showing no CDW peaks above a stated level.

### E-05: Josephson STM probes pair density more directly than single-particle spectra

**Check.** [29] (abstract read, C-008) uses Josephson STM to map the superfluid in FeTe0.55Se0.45 and finds it "not correlated with variations in the energy required to break electron pairs"; [30] (arXiv abstract read, C-009) warns that coherence-peak modulations can arise from pair-breaking scattering. Both support the outlook statement.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group E summary

- Verdicts: 2 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
