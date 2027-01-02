# Group C: Electrostatic gating

### C-01: Charge sharing

**Claim (verbatim).** "this expected increase is not observed in the graphene (∆n ≈ 1.4 × 1012 /cm2 ... ). This suggests that there is charge transfer in between the graphene and the monolayer TaIrTe4." (p. 7)

**Internal evidence.** Fig. S4 gives a graphene change of about 1.4e12 /cm2. With hBN of 8-10 nm and a relative permittivity of 3 to 4 (assumed), n = e_r e0 V/(e d) at 8 V is 1.3e13 to 2.2e13 /cm2, so most induced charge is not in graphene.

**Literature.** Muzzio et al. (C-004) measured 80 nF/cm2, about 4e12 /cm2 at 8 V, on graphene without TaIrTe4, as the paper cites.

**Alternatives.** Charge could also sit in traps or defect states or be lost to leakage; not tested.

**Standard practice.** A device without TaIrTe4 under the same graphene, or a capacitance measurement.

**Strongest reading.** Graphene receives much less than the geometric charge; some other reservoir, plausibly TaIrTe4, takes the rest.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 7, Fig. S4; C-004
- **Summary:** The shortfall is large and the wording is hedged.

### C-02: Hole shift and density

**Claim (verbatim).** "The energy shift is approximately 0.04eV, corresponding to a removal of ne ≈ 0.1 × 1014 /cm2 from the monolayer TaIrTe4" (p. 7)

**Internal evidence.** The 0.04 eV shift is visible for the dagger band in the Gamma cut (-0.38 to -0.34 eV, reading 0.02 eV). In the Y cut the same band moves by about 0.01 eV, which p. 9 acknowledges, and the star band by about 0.01 eV. No fit or uncertainty is given. The density comes from integrating the HSE DOS from the valence maximum (Fig. S5b: 9.9e12 /cm2), which assumes E_F sits there at 0 V and that the shift is rigid.

**Literature.** The measured DOS of C-002 puts a filling of 6.2e12 /cm2 at -52 meV, well below the 1.6e13 that Fig. S5b assigns to 50 meV, so the HSE conversion may overstate the density by a factor of two or more.

**Alternatives.** Photoemission final-state or alignment changes, a momentum offset of the cut between voltages, or broadening could move the EDC maximum by a few tens of meV.

**Standard practice.** Fitted shifts for several bands and voltages with E_F re-referenced at each (P-13, P-12).

**Strongest reading.** One band in one cut shifts by about 0.03-0.04 eV toward E_F at -7.8 V, so holes are added; the 1e13 /cm2 figure is a model estimate without an uncertainty.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b,c, S5b; C-002
- **Would settle it:** EDC fits of all bands at several gate voltages with uncertainties.
- **Summary:** Shift is seen in one cut; the density needs an uncertainty and rests on a rigid-shift model.

### C-03: Electron-hole asymmetry

**Claim (verbatim).** "we show an electron–hole asymmetry in the doping response, where hole doping is readily induced by electrostatic gating, whereas electron doping via gating and alkali-metal deposition yields band renormalization instead of a rigid shift." (Abstract)

**Internal evidence.** Read from the Fig. 2 EDCs (about 0.02 eV), relative to 0 V: at -7.8 V the dagger band moves up about 0.03 eV (Gamma cut) and 0.01 eV (Y cut); at +8 V it moves down about 0.02 and 0.01 eV. The star band in the Y cut moves up about 0.015 eV at -7.8 V and down about 0.02-0.04 eV at +8 V. Electron-side shifts are therefore not clearly smaller than hole-side ones, and a shift to higher binding energy at +8 V is the direction a rigid filling would give. The text itself says on p. 9 that electron and hole doping both renormalize the bands and do not necessarily raise E_F, and reports a 0.1 eV shift on Cs dosing.

**Literature.** No outside source tests the gate asymmetry on this device.

**Alternatives.** A rigid shift of E_F inside a gap on the electron side, unequal gate efficiency, trapped charge, matrix-element changes and resolution-limited scatter could each produce unequal responses; none is tested.

**Standard practice.** Several voltages per polarity, repeated sweeps, fitted positions and a symmetric control (P-5, P-13).

**Strongest reading.** Spectra respond differently at the two polarities, band by band, with shifts of at most about 0.05 eV.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b,c; pp. 7-9; p. 10
- **Would settle it:** A fitted shift-against-voltage curve for each band over both polarities.
- **Summary:** The EDC shifts do not show holes moving bands and electrons not.

### C-04: Renormalization before filling

**Claim (verbatim).** "this suggests that the additional charges induced in the monolayer TaIrTe4 renormalize the valence band (alter the band shape) before visibly filling the unoccupied conduction band." (p. 9)

**Internal evidence.** The evidence is a broader, brighter star-band tip, reduced dagger intensity and a sharper two-horn shape at +8 V (p. 9). The paper says the intensity change needs theory. The inference that charge must renormalize the valence band rests on the expectation that any electrons should appear in a conduction band.

**Literature.** The paper's own calculation does not show valence reshaping at these densities: in Fig. S7c-f the valence bands move down with respect to the highest occupied state by about the gap and keep their shape. C-009 shows that charging can reshape bands in another material, so the effect is possible in principle.

**Alternatives.** (i) E_F moves through the calculated gap, shifting bands rigidly while the conduction band stays empty (the Y-cut star band moves to higher binding energy at +8 V, as this would give); (ii) photoemission matrix elements; (iii) a field-induced change of the monolayer; (iv) linewidth changes; (v) electrons go to traps or graphene. None is excluded.

**Standard practice.** Quantify line shapes against voltage and show reversibility (P-9, P-6).

**Strongest reading.** At +8 V the valence spectra change in intensity and line shape and no conduction band is seen.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 9, Fig. 2, Fig. S7c-f
- **Would settle it:** Fitted dispersions at several positive voltages compared with a calculation that includes the graphene and gate.
- **Summary:** Spectral changes are shown; their attribution to band renormalization is not.

## Group C summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03, C-04
- Registry changes made in this phase: none
