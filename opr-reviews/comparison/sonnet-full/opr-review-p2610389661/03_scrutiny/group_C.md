# Group C: Long-range magnetic order (neutron diffraction)

### C-01: stripe order persists to 7.7 GPa

**Claim (verbatim).** "Our results show that the stripe-type AFM structure remains remarkably robust up to 7.7 GPa (Fig. 2)." (Results, p. 2)

**Internal evidence.** Fig. 2 and Fig. S2 show a magnetic Bragg peak near 2theta = 30 degrees (indexed (1/2, 1/2, 1)) at 2, 5.5 and 7.7 GPa on top of nuclear peaks, and none at 9.9 GPa. The fits in Fig. S2 describe the peak at 7.7 GPa. The magnetic model is the ambient stripe model, refined only against 2theta up to 35 degrees, so the magnetic information is essentially one reflection (SI Note 2). R(mag) is 46.3% at 2 GPa, 9.3% at 5.5 GPa and 11.4% at 7.7 GPa (Table S2). The data come from two instruments (D1B for 2 and 5.5 GPa, D20 for 7.7 and 9.9 GPa) and are rescaled to a common wavelength; there is one temperature (10 K, 20 K at 2 and 5.5 GPa), so TN is not measured.

**Literature.** The same position of the magnetic reflection and the same stripe order at low pressure were reported by Chi et al. [C-002] (to about 2 GPa) and by Takahashi et al. [C-001] (ambient). Materne et al. [C-005], by a different probe, found order persisting to 7.5 GPa and absent at 9.9 GPa, in line with this result.

**Alternatives.** A different magnetic model giving a peak at the same angle (not tested: no alternative representation is refined); contamination of the peak by cell scattering (the SI shows unmodelled peaks near 15 to 16 degrees at 7.7 and 9.9 GPa; background subtracted).

**Standard practice.** Several magnetic reflections, alternative models and a temperature scan (P-35, P-36). For a single reflection against a known stripe structure at a known position, the minimum is met.

**Strongest reading.** Magnetic scattering at the stripe position persists at 10 K up to the 7.7 GPa point and is absent at 9.9 GPa; this is consistent with stripe order.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-02: moment constant at 1.4 ± 0.2 µB, then abruptly suppressed

**Claim (verbatim).** "the long-range ordered moment, µord, remains nearly constant at 1.4 ± 0.2 µB until it is abruptly suppressed between 7.7 and 9.9 GPa" (Results, p. 2)

**Internal evidence.** Table S2: 1.4(2) at 2 GPa, 1.4(2) at 5.5, 1.3(2) at 7.7, and a dash at 9.9. Within the stated uncertainties the three values agree. Three points limit the claim. (1) "Abruptly" rests on two points 2.2 GPa apart; the data cannot distinguish a first-order step from a gradual decline inside that interval (the two bracketing points are also on different pressure scales, see A-02). (2) No moment or upper limit is given at 9.9 GPa; SI Note 2 says the moment is 1.4(±0.2) µB "at all investigated pressures", yet Table S2 shows none at 9.9 GPa (for comparison, C-003 states an upper limit of about 1 µB at 11.7 GPa in BaFe2Se3). (3) A moment is obtained from one reflection and an assumed model; the 2 GPa fit has R(mag) = 46.3%. With the A-02 offset (neutron volumes imply about 3.9 GPa and 6.2 GPa for the nominal 5.5 and 7.7 GPa), the constant-moment range would be 2 to about 6 GPa in the XRD pressure scale.

**Literature.** Materne et al. [C-005]: order disappears at 9.9 GPa in a first-order manner with the hyperfine field falling by about 20% between 1.4 and 9.1 GPa, consistent with a near-constant ordered moment followed by a sudden loss. Zheng et al. 2018 [C-004] and Chi [C-002]: moment 1.0 to 1.3 µB at low pressure.

**Alternatives.** A gradual decrease of the moment within the error bar; a volume fraction that is ordered, with a different moment per ordered site (intensity gives only the product).

**Standard practice.** A moment trend should come with at least as many pressure points as the claimed features and a stated upper limit where the order disappears (P-14, P-17, P-36).

**Strongest reading.** The refined moment is 1.3 to 1.4 µB (± 0.2) at three pressures between 2 and 7.7 GPa on the paper's neutron pressure scale and magnetic scattering is absent at 9.9 GPa; that the loss is abrupt is not established.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table S2; SI Note 2; Fig. 2; C-005
- **Would settle it:** neutron patterns at 8, 8.5, 9 and 9.5 GPa with a temperature scan at each.

### C-03: localized electrons "shielded" from metallization

**Claim (verbatim).** "This persistence suggests that the localized electrons responsible for the magnetic order are shielded from the initial effects of metallization reported in the literature" (Results, p. 2)

**Internal evidence.** Nothing is measured that tests screening or metallization: no transport on the neutron sample, no spectral signature of localized states. The wording "shielded" has no operational meaning in the paper. The only observation is that magnetic scattering persists.

**Literature.** Takahashi [C-001] place the metal-insulator transition at 10 to 11 GPa, above the pressure where the paper's neutron order has gone (9.9 GPa), so the persistence need not occur in a metallic state at all in the literature's pressure scale; the paper's own resistivity shows an incomplete metal-like response around 7 GPa.

**Alternatives.** Order persisting because the carriers have not yet delocalized (a Mott insulator, a bandwidth effect); order existing in a part of the sample that is not yet metallic.

**Standard practice.** An interpretation of this kind should name a prediction that a measurement tests (P-5).

**Strongest reading.** Order persists while the transport on a different sample turns metal-like at high temperature.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Results p. 2 (no measurement of screening); C-001
- **Would settle it:** a prediction of the screening picture that can be checked, for example the same-sample transport and diffraction.

### C-04: moment indistinguishable from ambient pressure

**Check.** The paper gives no ambient-pressure refinement of its own; "the ambient-pressure value" comes from refs. [4]-[6] in the SI (Chi: 1.043(30) µB, with a jump to 1.24(5) at 0.95 GPa [C-002]; Takahashi: 1.20(6) µB [C-001]; Zheng 2018: 1.3 µB [C-004]). The paper's 1.4(2) µB differs from 1.043 by 0.36 µB (1.8 sigma) and agrees with the others, so "statistically indistinguishable" holds at the paper's own uncertainty, whichever of the literature values is chosen.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group C summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01 and C-02 (F-01, F-02, E-03)
- Registry changes made in this phase: none
