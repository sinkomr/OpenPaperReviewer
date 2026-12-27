# Group H: Statements taken from the literature

Passages re-read before judging: Introduction (pp. 1-2); Results, p. 2; Discussion, pp. 5-6. The sources compared are in `04_references/`; access levels are stated in each file.

### H-01: Ambient TN of about 120 K and ordered moment of 1.3-1.5 muB, citing [16]

**Claim (verbatim).** "At ambient pressure, it is a Mott insulator displaying stripe-type antiferromagnetic order below TN ≈ 120 K, with an ordered moment of about 1.3–1.5 µB per Fe" (Introduction, p. 1)

**Check.** Ref. [16] as cited ("Magnetic order in the iron-based spin-ladder compound BaFe2S3", PRB 85, 180405(R)) resolves at that volume and page to a paper on Ba1-xKxFe2Se3 whose abstract gives 2.80(8) muB for BaFe2Se3 and 2.1(1) muB for KFe2Se3 [C-009]; it is not a BaFe2S3 paper (record mismatch; see `04_references/ref_16.md`). In the BaFe2S3 papers opened, TN is 119 K [C-001] and about 100-120 K [C-003], and the ordered moment is 1.043(30) [C-002], 1.20(6) [C-001] and 1.29(3) muB [C-003]; 1.40 muB belongs to BaFe2S2.5Se0.5 [C-007]. The authors' own sample in ref. [23] orders at 95 K [C-021]. So TN of about 120 K is supported by other sources, and "1.3-1.5" lies at or above the top of the opened values.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-009; C-001; C-002; C-003
- **Would settle it:** cite the BaFe2S3 neutron studies and the range of moments they report.

### H-02: Tc of about 24 K, citing [9]

**Claim (verbatim).** "Applying pressure drives BaFe2S3 through an insulator-to-metal transition and into a superconducting state with Tc ≈ 24 K" (Introduction, p. 1)

**Check.** Ref. [9] reports Tc = 14 K, with a dome maximum of 17 K at 13.5 GPa [C-001]; the optimum Tc of 24 K above 10 GPa is in Yamauchi et al. (ref. [11]) [C-005]. The insulator-metal transition and the superconducting state are in both. The number is attached to the wrong reference; the later text uses onsets of 10 and 22 K without relating them to 24 K or stating the pressure of that optimum.

- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** C-001; C-005
- **Would settle it:** cite [11] for the 24 K value.

### H-03: First iron-based superconductors lacking a two-dimensional square lattice

**Check.** The discovery paper states that iron-based superconductors without a square-lattice motif had not been found before BaFe2S3 [C-001]; Yamauchi et al. and Ying et al. add BaFe2S3 and BaFe2Se3 [C-005, C-020]. The statement is a priority claim consistent with the cited work.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### H-04: Hubbard and DMRG calculations for stripe magnetism with itinerant carriers, citing [20]

**Claim (verbatim).** "Multiorbital Hubbard and density-matrix renormalization group calculations show that Hund's coupling and anisotropic hopping can stabilize a state where stripe magnetism coexists with partially itinerant carriers" (Introduction, p. 2)

**Check.** Ref. [20] is cited alone. Its abstract describes a microscopic multiorbital description of the pressure-induced insulator-metal transition and "orbital-selective metallic normal states" of BaFe2S3, in agreement with spectroscopy and resistivity, and mentions neither density-matrix renormalization group calculations nor stripe magnetism coexisting with itinerant carriers [C-018]. DMRG studies of block states in an orbital-selective Mott phase are other works [C-019, ref. 15]. The abstract does not settle the point and the full text was not reached, so the citation verdict is "Could not access" (see `04_references/ref_20.md`).

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Introduction, p. 2; C-018
- **Would settle it:** the full text of ref. [20], and the DMRG studies for the DMRG statement.

### H-05: BaFe2Se3, "resonant inelastic x-ray scattering and neutron experiments", citing [22]

**Claim (verbatim).** "In the related compound BaFe2Se3, resonant inelastic x-ray scattering and neutron experiments suggest a reduction of the local moment under pressure without a proportional suppression of magnetic order" (Introduction, p. 2)

**Check.** The full text of [22] was read [C-004]. It uses non-resonant Fe Kbeta x-ray emission spectroscopy at 300 K and powder neutron diffraction, not resonant inelastic scattering. Its local moment decreases monotonically from 3-4 GPa to 8 GPa and then stabilizes at a non-zero value, while the ordered moment is 2.1(2) muB at 4.2 GPa and 1.9(3) at 7.7 GPa, no order being detected at 11.7 GPa. The authors of [22] describe the ordered moment in the Cmcm stripe phase as "closer to the local moment", most of the moment taking part in the order, which is a different emphasis from "reduction of the local moment without a proportional suppression of order". The technique label is wrong; the sense is partly consistent.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004
- **Would settle it:** the correct technique name and the pressure values of both moments from [22].

### H-06: Ordered moment in the selenide stabilizes at about 2.8 muB under pressure, citing [22]

**Claim (verbatim).** "In the selenide, the ordered moment under pressure stabilizes at a higher value of about 2.8 µB, which may indicate a larger fraction of localized electrons." (Discussion, p. 6)

**Check.** In [22], 2.8 muB is the ordered moment of the ambient-pressure block order; under pressure the ordered moment in the stripe (Cmcm) phase is 2.1(2) muB at 4.2 GPa and 1.9(3) at 7.7 GPa, and no order is detected at 11.7 GPa within +/-1 muB [C-004]. A pressure-stabilized value of 2.8 muB does not appear. The 'higher value' than the sulphide's 1.4 muB still holds with 1.9-2.1. The sentence that follows ties this to Tc and is called "tentative" by the authors, based on two compounds; it is not separately registered.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-004
- **Would settle it:** the pressure-dependent values of [22], or the ambient value labelled as ambient.

### H-07: Previous studies were limited to low pressure

**Claim (verbatim).** "Previous studies were limited to low pressure" (Results, p. 2; cites [16, 24])

**Check.** For neutron and muon studies this holds: the highest pressure is 2.6 GPa [C-003] (and 1.93 GPa in [C-002]). A synchrotron Moessbauer study followed the magnetic order of BaFe2S3 to 9.9 GPa, with TN rising to 185 K at 7.5 GPa and the order fully suppressed at 9.9 GPa [C-006]; its abstract states that local magnetic probes had been used "only in the low pressure region" before it. It predates this paper by seven years and is not cited. The novelty of "up to the highest possible pressures" therefore applies to long-range order by neutron diffraction, not to magnetic order in general.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006; C-003; C-002
- **Would settle it:** cite and discuss the Moessbauer study.

### H-08: Itinerant electrons in agreement with BaFe2Se3 calculations, citing [32]

**Check.** The abstract of [32] reports an orbital-selective electronic state with Mott-localized and itinerant electrons coexisting in compressed BaFe2Se3, with the insulator-metal transition driven by bandwidth broadening [C-026]. This matches the sentence (theory on the related compound, increasing itinerance with compression). Full text not opened.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### H-09: Orbital-selective Mott phase predicted for BaFe2X3, with spectroscopic support

**Check.** The abstracts of the cited theory describe orbital-selective metallic states in BaFe2S3 [C-018] and a block orbital-selective Mott phase in the DMRG treatment of the Hubbard model [C-019]; the photoemission abstract reports itinerant and localized Fe 3d sites coexisting in BaFe2X3 [C-010]. Ref. [18] (Nambu et al.) could not be found in the records searched [C-022]; refs. [17] and [19] were not read beyond their records. Full texts not opened.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group H summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: H-06 (tentative correlation in the Discussion), H-05 (motivation)
- Registry changes made in this phase: none
