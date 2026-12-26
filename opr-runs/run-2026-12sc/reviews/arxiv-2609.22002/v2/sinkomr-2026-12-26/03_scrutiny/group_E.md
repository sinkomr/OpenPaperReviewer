# Phase 3: Group E, Interpretation and mechanism

### E-01: Surface, not bulk

**Claim (verbatim).** "We show that TLS-induced dissipation is predominantly localized on the surface rather than being an intrinsic bulk property" (Abstract)

**Internal evidence.** One cube of each material, one surface condition each. The stated reasons are (i) saturation at a low photon number, which carries no location information (B-09), and (ii) 'the high degree of regularity and purity of the single crystals', an assumption with no bulk defect characterization. XPS and SIMS show that the surfaces are dirty, not that the loss is there. p. 7 also says strongly interacting TLS may be distributed through the bulk, and p. 9 says surface features 'may contribute'.

**Defence.** The LiNbO3 z faces were polished and the AlN cube was not (p. 3), but surface finish is confounded with material, so this is no control. The Discussion's 'consistent with' (p. 13) is weaker than the abstract's 'We show'.

**Literature.** Bulk loss is measurable in nominally excellent crystals: Read et al. separate it from surface loss by varying participation, finding a bulk value for EFG sapphire [C-003]. A LiNbO3 study reports an intrinsic bulk TLS limit in acoustic resonators (strain, not electric, participation) [C-006].

**Alternatives.** Order of magnitude, for a layer of thickness t on a cube of side a: p_surf ≈ 6t/a times a field factor. For t = 3-10 nm and a = 6 mm, p_surf = 3e-6 to 1e-5. The fitted TLS loss 1/QTLS,0 = 1.2-2.8e-6 then needs a layer tan δ of 0.1-0.9 at unit field factor, or 0.01-0.09 even with a generous factor of 10. A cleaned sapphire surface measures about 1.5e-3 [C-003]. A nanometre oxide or contaminant film therefore looks too thin unless it is extraordinarily lossy. A damaged layer of about 1 µm (cutting, no polishing) would need only about 1-3e-3 and remains possible, as does bulk TLS. These are estimates; contaminated surfaces of these materials were not measured.

**Standard practice.** Two or more surface-to-volume ratios, or the same crystal before and after etching or annealing (P-13).

**Strongest reading.** A saturable loss exists (B-02); its location is undetermined.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: pp. 7, 13; C-003; C-006
- **Would settle it:** Measure the same crystals before and after surface etching or polishing, and cubes or plates of different surface-to-volume ratio.
- **Summary:** No measurement varies the surface or separates surface from bulk; the argument rests on saturation photon number and assumed purity.

### E-02: Piezoelectric loss excluded

**Claim (verbatim).** "while piezoelectric-related losses are excluded." (Abstract; Discussion, p. 13)

**Internal evidence.** No measurement, simulation or control addresses piezoelectric conversion. Linear electromechanical loss does not saturate and depends weakly on temperature below 1 K, so it would appear in 1/Qother, which carries 77-90 % of the single-photon loss (B-03). The paper's own text says the high-power behaviour may originate from 'piezoelectricity or ferroelectricity' and that Q of TM010 modes increases 'as the piezoelectric contribution becomes non-negligible' (p. 7). The LiNbO3 frequency shift is unexplained (C-09).

**Literature.** The group's earlier LiNbO3 paper states that 'a temperature-independent piezoelectric loss and other types of unknown losses may exist' [C-002]. Piezoelectric substrates add mechanical loss in planar resonators [C-007]. TLS-like behaviour and piezoelectric loss are not exclusive.

**Alternatives.** For both crystals, radiation into bulk acoustic modes and out through the mount; nothing bounds it.

**Standard practice.** Compare with a non-piezoelectric reference of similar permittivity, change the acoustic boundary condition (clamped against free), or compute the electromechanical loss (P-5).

**Strongest reading.** Any piezoelectric loss is no larger than the total measured loss, about 2e-5. The data do not show that it is absent. The introduction's 'no evidence' is weaker, but no search for evidence is described.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Tables 1, 2, p. 7; C-002; C-007
- **Would settle it:** A finite-element piezo-acoustic loss estimate for both modes, and a measurement with altered clamping or against a non-piezoelectric cube.
- **Summary:** No test for piezoelectric loss is made, and most of the loss is a power-independent residual that such a loss would produce.

### E-03: Surface analyses corroborate

**Claim (verbatim).** "Complementary XPS and ToF-SIMS analyses corroborated the interpretation that losses are dominated by near-surface defects." (Discussion, p. 13; Abstract)

**Internal evidence.** XPS probes 5-10 nm; SIMS was done on separate pieces. Neither is correlated with any change in loss. Contaminated surfaces are expected on almost any handled crystal, whatever limits its Q. The paper's own wording on p. 9 is 'may contribute' and 'potentially'.

**Alternatives.** The same spectra would be obtained if the loss were bulk.

**Standard practice.** Correlate the analysis with a treatment that changes both composition and loss (P-13).

**Strongest reading.** Candidate defect hosts exist at the surfaces.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-01
- **Basis:** paper: Methods p. 13, p. 9
- **Would settle it:** Surface analysis and microwave loss on the same pieces before and after treatment.
- **Summary:** Room-temperature composition of other pieces shows contamination, not where the microwave loss arises.

### E-04: TLS sit on outer surfaces

**Check.** The premise 'Given the high degree of regularity and purity' is not characterized (no diffraction, dopant or point-defect data; AlN bulk crystals commonly contain impurities, reviewer's recollection, not checked). Same estimate and literature as E-01.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 7; C-003
- **Would settle it:** Bulk impurity and defect characterization, and the participation test of E-01.
- **Summary:** Follows from an assumption of bulk perfection that is not tested.

### E-05: Strongly interacting TLS

**Claim (verbatim).** "The unusual logarithmic behavior is consistent with the presence of strongly interacting TLS, excited by the transverse magnetic resonant mode" (Results, p. 7; Discussion)

**Internal evidence.** In the paper's decomposition 1/Q0 = 1/QTLS + 1/Qother, both terms positive, so Q0 cannot exceed Qother. It does (1.094 against 1.082e5; 1.293 against 1.267e5).

**Literature.** Faoro and Ioffe predict a slow logarithmic power dependence of TLS absorption from interaction-driven energy drift [C-005]. That changes how the TLS term decreases, not the floor. [37] was not read.

**Alternatives.** See B-06.

**Defence.** The paper says only 'consistent with', calls the regime 'elusive' and asks for further analysis (p. 7). No headline claim rests on this mechanism, so adding that caveat where p. 13 repeats it leaves the conclusions standing.

**Strongest reading.** A speculation; a refit with an interacting-TLS law and a smaller power-independent loss might be consistent, and has not been done.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a,b; C-005
- **Would settle it:** Fit all powers with one interacting-TLS model and a single floor, including its predicted temperature dependence.
- **Summary:** The data exceed the fitted non-TLS limit, which a logarithmically weakened TLS absorption cannot do, and no model is fitted.

### E-06: Phononic trap

**Check.** No acoustic simulation or clamping variation is shown, and for AlN the contrast itself is not established (B-07). The paper states further analysis is needed, so it is read as a suggestion.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 7
- **Would settle it:** Repeat with a different clamp.
- **Summary:** Asserted without simulation or a change of clamping; the text itself asks for further analysis.

### E-07: Microscopic origin

**Check.** No quantity links any detected species to the TLS strength; p. 9 says 'may contribute'. Oxygen-vacancy TLS in Nb2O5 [C-010] is a different material.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: pp. 9, 13
- **Would settle it:** A treatment series relating one species' concentration to QTLS,0.
- **Summary:** Presence of impurities is shown; their role in the loss is not.

### E-08: Surface treatment path

**Check.** The suggestion may well be right, but rests on E-01. Even removing all TLS loss would raise Q0 by only 11-30 % (1/(1-share) with the shares of B-03).

**Defence.** The sentence is a hedged proposal ('suggest ... could be a viable path', p. 13). It needs the caveat that the location is untested and the TLS share small; no result rests on it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: p. 13, Tables 1, 2
- **Would settle it:** One before/after surface-treatment measurement.
- **Summary:** No surface treatment was tested, and the larger part of the loss is of unknown location.

## Group E summary

- Verdicts: 0 Supported, 0 Partially Supported, 8 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02
- Registry changes made in this phase: none
