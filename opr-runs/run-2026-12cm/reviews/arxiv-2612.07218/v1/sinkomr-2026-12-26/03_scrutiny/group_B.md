# Phase 3: Group B, Single-domain contrast (MFM and NV)

### B-01: Remanent parallel states

**Check.** Shape anisotropy of a 110 nm wire much longer than wide makes axial remanence the ordinary expectation; Donnelly et al. imaged single-domain helices directly in thinner double helices [C-001]. The contrast reversing with the initialising field (Fig. 2g) is consistent with it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; C-001
- **Summary:** Expected for shape anisotropy; consistent with images that reverse with the field.

### B-02: Tip-differential isolation of the magnetic signal

**Check.** Subtracting images taken with opposite tip moments cancels electrostatic terms [C-003]. The method requires that the sample be unaffected by the field that reverses the tip; that field and the sample's exposure to it are not given (SI 3 missing). The tip switches at 20 mT, above the 4.5–12 mT at which wall states change, so the main text should say how the parallel state was kept.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 5; C-003
- **Summary:** Established subtraction method; details are in the missing supplement.

### B-03: Alternating contrast that reverses with state

**Claim (verbatim).** "the MFM images of the double helix (Figure 2b) show a clear non-zero alternating magnetic contrast that reverses when switching between the up and down parallel states" (p. 5–6)

**Internal evidence.** In Fig. 2g the up and down profiles are of opposite sign over most of the 2.05 µm, with extrema near ±0.2° to ±0.34° and scatter of roughly 0.05°. The alternation has a period near half the 1.82 µm pitch, as a double helix allows.

**Literature.** Not dependent on a citation.

**Alternatives.** Topographic or electrostatic contrast would not change sign with the state. The two profiles are not exact mirror images (about +0.34° against −0.18° near 1.25 µm), so a residual non-magnetic or state-dependent part of order 0.1° cannot be excluded.

**Standard practice.** Reversal between states is the appropriate internal control (P-4). One structure, one profile; repeats are not stated (P-12).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c,d,g
- **Summary:** Sign of the profile inverts between the two states.

### B-04: Contrast attributed to 3D geometry

**Claim (verbatim).** "This contrast observed along the double helix therefore suggests that the contrast observed here arises from the three-dimensional geometry of the nanowire." (p. 6)

**Internal evidence.** No straight wire was measured. Fig. 2i–k shows that simulated surface charge is near zero along straight wires and spirals along helices.

**Literature.** Berganza et al. see end contrast only on a homogeneous cylindrical wire, and periodic contrast where the diameter is modulated [C-002]. Gartside et al. [46] study flat 10 nm thick lithographic wires, not cylindrical ones [C-004].

**Alternatives.** Periodic diameter or composition variation of a FEBID strand would also give reversing periodic contrast [C-002]; the topography does not exclude it. Its period would not be tied to the helical pitch, whereas the observed period is close to half the pitch.

**Standard practice.** A measured straight FEBID wire would be the direct control (P-4); it is optional given the word 'suggests'.

**Strongest reading.** A geometric origin is the most economical reading of the data, as the paper words it.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2i–k; C-002; C-004
- **Summary:** Simulation and literature support a geometric origin; wording is tentative.

### B-05: Surface charges identify single-domain states

**Claim (verbatim).** "we observe helical surface charges that allow for the identification of the single domain states" (Abstract)

**Internal evidence.** The probes measure stray field (NV) and a force gradient (MFM); surface charge is inferred from them with Fig. 2i–k. The up/down identification rests on the MFM sign reversal; NV was done for the down state only.

**Literature.** Not dependent on a citation.

**Alternatives.** See B-04.

**Standard practice.** A computed stray field or MFM image of the simulated charges would make the link quantitative (P-13); it is not needed to tell the two states apart.

**Strongest reading.** An alternating stray-field signal along the helix, reversing between the two states and consistent with simulated surface charge.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2
- **Summary:** Stray-field pattern reverses with state; charges are inferred through simulation.

### B-06: NV map of the stray field

**Claim (verbatim).** "The resulting magnetic field map (Figure 2f) reveals an alternating stray field signal along the nanostructure, consistent with the MFM observations. The measured field ranges between −3 and +3 mT" (p. 6)

**Internal evidence.** The map and profile alternate. The profile runs from about −0.4 to +2.0 mT, not ±3 mT; the colour scale spans ±3 mT, and inverting the map through it gives about 4% of pixels below −1 mT (1st percentile about −1.6 mT).

**Literature.** An NV spin reports the field projection on its own axis [C-007].

**Alternatives.** With two resonances near D ± γ|B∥|, a bias of 1 mT and a stray projection of −2 mT give the same splitting as a total of −1 mT: the sign is lost and a value below minus the bias cannot be obtained by subtracting the bias. The map therefore implies a larger bias, a different extraction, or processing not described.

**Standard practice.** Bias projection on the NV axis, its sign and the extraction formula (P-3, P-15). None is given.

**Defence.** The conclusions use the alternation and period (p. 6; Conclusions p. 13), not the values; the plotted profile (−0.4 to +2.0 mT) stays above −1 mT.

**Strongest reading.** A spatially modulated NV signal with the helix periodicity, with positive maxima near 2 mT; the negative values and the quoted range are not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f,h; Methods p. 14; C-007
- **Would settle it:** Publish the two resonance frequencies per pixel, the bias vector, the NV axis and the field-extraction code.
- **Summary:** Alternation is visible; negative values conflict with the stated 1 mT bias.

### B-07: Comparable NV and MFM resolution

**Claim (verbatim).** "scanning NV magnetometry can resolve the magnetic texture of the double helix with a spatial resolution comparable to that achieved by MFM using the Co nanotip" (p. 6)

**Internal evidence.** The argument is that both profiles show modulations of similar extent. A period of roughly 900 nm would be reproduced by any probe with resolution much finer than that. The NV topography is about three times broader (690 against 235 nm, p. 5), and the NV profile is smoother than the MFM one.

**Literature.** None.

**Alternatives.** Magnetic resolution is set by stand-off distance and may differ from topographic resolution; no measurement here fixes it.

**Standard practice.** A resolution comparison needs a feature near the resolution limit (P-7).

**Strongest reading.** Both techniques resolve the helical modulation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5 apparent radii; Fig. 2g,h
- **Would settle it:** Image a common sharp feature with both probes, or give the width of the response to it.
- **Summary:** Both resolve a ~900 nm period, which does not compare resolutions.

### B-08: Stray field smaller than the NV bias

**Claim (verbatim).** "The lift height reduced the stray-field strength to smaller than that of the applied bias field to ensure no overlap of the ODMR resonances" (Methods p. 14)

**Internal evidence.** The Methods give a bias of about 1 mT. Fig. 2h peaks at about 2.0 mT and Fig. 2f is scaled to ±3 mT, with values near +3 mT in the map. Both exceed the bias.

**Literature.** NV reports the projection on its axis [C-007], so the bias projection is smaller still unless the bias is along that axis.

**Alternatives.** The bias may have been larger than stated, or the plotted values may include it or another offset; neither is said.

**Standard practice.** Extraction from a frequency separation needs this inequality to hold (P-15).

**Defence.** Nothing in the paper explains the excess. Overlap of resonances arises for opposing fields, and the profile's negative side (−0.4 mT) is inside the bias. The NV conclusion on p. 6 ("similar spatial modulation and periodicity") rests on the pattern, so a corrected bias or processing statement leaves every conclusion standing.

**Strongest reading.** A bias was applied; the stated inequality is not met by the plotted data.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2h; Methods p. 14
- **Would settle it:** State the bias magnitude and direction actually used and show raw ODMR splittings.
- **Summary:** The paper shows 2 mT stray values against a ~1 mT bias.

## Group B summary

- Verdicts: 5 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03
- Registry changes made in this phase: none
