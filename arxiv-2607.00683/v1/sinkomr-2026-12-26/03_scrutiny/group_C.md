# Group C

### C-01: Al interference patterns

**Check.** Fig. 4a,b show equally spaced lobes (about 0.72 and 0.95 mT) with a slowly falling envelope out to 6 and 4 mT. A uniform junction would give a double-width central lobe and roughly 1/B decay, which is not seen.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Periodic SQUID-like modulation is plain in both maps.

### C-02: flux-quantum periodicity

**Claim (verbatim).** "Superconducting quantum interferometry reveals SQUID-like critical current oscillations with flux-quantum periodicity" (abstract; p. 6)

**Internal evidence.** Periodic, SQUID-like modulation is shown (C-01, C-08). "Flux-quantum" needs the area: junction dimensions are in Table S1 and the analysis in Note 5, neither supplied; no effective length is stated. Reviewer estimate: Phi_0/dB = 2.07e-15 Wb / 0.72 mT = 2.9 µm² (Dev 1), / 0.95 mT = 2.2 µm² (Dev 2). With the flake widths read from Fig. 3 (6.3 and 1.8 µm) one flux quantum per period needs L_eff of about 0.46 and 1.2 µm, although the Dev 2 gap looks no longer than the Dev 1 gap. Dev 3 (5.4 µm, 0.72 mT) gives 0.53 µm. The other usual estimate for thin flakes under wide leads, gap plus one electrode width (flux focusing), reads as about 1.4 µm for Dev 2 (0.3 + 1.1 µm), close to what Dev 2 needs, but about 1.5 µm for Dev 1 (0.4 + 1.1 µm), which would put the Dev 1 paths only about 1.9 µm apart on a 6.3 µm flake. Neither simple rule fits all three devices.

**Literature.** Hui et al. [C-007] show that conclusions drawn by inverting these patterns are sensitive to assumptions.

**Alternatives.** A period set by a different path separation (not the flake edges), or device-specific flux focusing, would give equally regular oscillations.

**Standard practice.** Tying a period to Phi_0 needs the junction area and a stated effective length (P-7, P-9).

**Strongest reading.** The critical current of all three junctions oscillates periodically in B_z.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a-c, Fig. 4a,b, Fig. 5b
- **Would settle it:** Table of L, W, electrode widths, L_eff and period for each device, with one stated rule for L_eff.
- **Summary:** Periodicity is shown; its identification with one flux quantum per junction area is not.

### C-03: Dev 1 current peaks

**Check.** Fig. 4d has peaks near -2.7 and +2.7 µm, just inside the edges of a flake about 6.3 µm wide (Fig. 3a). The x scale depends on an L_eff that is not stated (about 0.53 µm is implied; a gap-plus-electrode-width estimate of about 1.5 µm would move the peaks well inside the flake), the inversion method is in Note 6, and the small sidelobe floor continues past the flake edges. The two-peak shape itself follows from the slowly decaying pattern (C-01), and relative peak heights and widths are not reliable [C-007] (P-9, P-10).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Two maxima near the Dev 1 edges, given the implied effective length.

### C-04: Dev 2 current peaks

**Claim (verbatim).** "The reconstructed profiles show two pronounced peaks near the junction edges" (p. 6, Fig. 4e)

**Internal evidence.** Fig. 4e has peaks at about -0.47 and +0.50 µm, 0.97 µm apart, with 9.5 nA/µm between them (half to two thirds of the peak values), and the profile falls to near zero by about ±1.1 µm. The Dev 2 flake in the Fig. 3b SEM image, against its 2 µm scale bar, is about 1.8 µm wide (edges at about ±0.9 µm); voltage is measured between the first two electrodes, each about 1.1 µm wide with a gap of about 0.3 µm. As plotted, the maxima are about half way from the centre to the edges. The plotted separation corresponds to L_eff = 2.18 µm² / 0.97 µm = 2.2 µm, against about 0.5 µm implied for Dev 1. With L_eff taken as gap plus electrode width (about 1.4 µm), the same 0.95 mT period corresponds to paths about 1.6 µm apart, that is, near the edges.

**Literature.** Position scales in such inversions are fixed by the assumed L_eff [C-007].

**Alternatives.** An x scale drawn with too large an L_eff (the data would then put the paths near the edges); an SEM image of a different junction; or supercurrent paths that really are inside the flake. The main text does not let a reader choose.

**Standard practice.** The conversion length and the measured width should be given and marked on the profile (P-7, P-9).

**Headline flag.** Not headline on its own: the abstract's localisation statement is judged in C-07, and Dev 1 and Dev 3 carry it without Dev 2.

**Strongest reading.** Dev 2 has a two-maximum current profile; that the maxima are at the flake edges is not shown by the figure as plotted.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b (SEM, scale bar) against Fig. 4e; Fig. 4b
- **Would settle it:** State W and L_eff for Dev 2 and redo Fig. 4e with the flake edges marked.
- **Summary:** Two peaks are shown; as plotted they sit well inside the flake, and the length scale that fixes this is not given.

### C-05: Gaussian widths

**Claim (verbatim).** "with Gaussian half-widths of 0.7-1.5 µm (Fig. 4d,e)" (p. 6-7)

**Internal evidence.** Read from Fig. 4d,e: full widths at half maximum about 1.3 µm (Dev 1) and 0.7 µm (Dev 2), so half-widths of about 0.65 and 0.35 µm. The quoted 0.7-1.5 µm matches full widths. No fit parameters or uncertainties are given (P-2, P-7).

**Literature.** No outside source is needed.

**Alternatives.** A different width definition (for example 2 sigma) would explain the numbers; none is stated.

**Standard practice.** State the definition and the fitted values with errors.

**Strongest reading.** The peaks have widths of order 1 µm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d,e
- **Would settle it:** Table of fitted Gaussian parameters.
- **Summary:** Quoted half-widths look like full widths.

### C-06: widths as upper bounds

**Claim (verbatim).** "the extracted widths are upper bounds on the intrinsic width of the localized channels [43], because the Fourier-based reconstruction is limited by the finite magnetic-field range" (p. 7)

**Internal evidence.** Finite field range limits resolution: Phi_0/(2 B_max L_eff) is about 0.35 µm for Dev 1 (6 mT, 0.5 µm). Fig. S7, offered as the demonstration, was not supplied.

**Literature.** Hui et al. [C-007], the cited work, conclude that widths and topological character cannot be reliably extracted, and that the Dynes-Fulton procedure fails when the profile lacks the assumed reflection symmetry. That supports caution, not a strict upper bound.

**Alternatives.** The profiles here are asymmetric (16 against 11.5 nA/µm), outside the symmetric assumption.

**Standard practice.** Show the reconstruction on synthetic asymmetric profiles (P-10).

**Strongest reading.** The widths are resolution- and method-limited and should not be read as intrinsic.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-007
- **Would settle it:** Forward simulation of candidate profiles against the measured I_c(B).
- **Summary:** Caution is right; a strict bound is not shown.

### C-07: confinement to topological facets

**Claim (verbatim).** "establishing that the supercurrent is spatially concentrated on specific crystallographic facets that host gapless topological surface states" (abstract; p. 2)

**Internal evidence.** Figs. 4a,b and 5b show current that is not uniform across the width, with two maxima (C-01, C-03). That places current near lateral edges in projection for Dev 1; for Dev 2 the plotted maxima are well inside the flake with much current between them, on a length scale that is not stated (C-04). Nothing measured identifies the carriers as surface states of the side facets, and no junction tests a case in which they should be absent (P-3).

**Literature.** de Vries et al. [C-006] observed SQUID patterns from trivial edge accumulation in non-topological InAs junctions. The topological class of ZrTe5 is disputed (A-07).

**Alternatives.** Band bending or doping at exfoliated, ion-milled edges; damage or thickness variation at edges; current crowding where the leads cross the flake edge; side-surface states of a weak TI. The three arguments against trivial edges do not separate these (E-01, E-02, D-04).

**Standard practice.** A careful facet assignment would vary something that changes topology but not edge processing: gate, strain or temperature across the phase transition, cleaved against milled edges, or a trivial-material control (P-4, P-11).

**Strongest reading.** In at least two devices the supercurrent is enhanced near the lateral edges of the flake, consistent with side-facet states.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 3, 4, 5; C-006
- **Would settle it:** Gate or strain dependence of the interference pattern, and a control with as-exfoliated against etched edges.
- **Summary:** Edge-enhanced current is shown in part; attribution to topological facets is not.

### C-08: Dev 3 interference

**Check.** Fig. 5b shows many periodic lobes with a slowly falling envelope to 8 mT and period about 0.72 mT.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** SQUID-like modulation is plain.

## Group C summary

- Verdicts: 3 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03, C-04, C-07
- Registry changes made in this phase: none
