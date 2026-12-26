# Review of "Probing Site-Dependent Hybridization in h-BN/Pt(110): Nanoscale Interplay between Corrugation, Electronic States, and Work Function"

| | |
|---|---|
| Paper | arXiv:2612.01831v1 |
| Notices on the paper | none found on the arXiv page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper uses STM, STS, AFM, field-emission resonance spectroscopy (FERS) and DFT to map one moiré of monolayer h-BN on Pt(110). The corrugation (0.106(7) nm) and a moiré-periodic work-function contrast of about 0.1 eV are established by the data shown. The central claim, that an antibonding Pt d–N pz state is resolved and shifted through the Fermi level at valley sites, holds only in a narrower form: conductance features near the Fermi level differ between hill and valley, and computed N-projected densities of states offer an explanation. No substrate reference, spatial map or orbital-resolved calculation in the paper separates that explanation from Pt states seen through the insulating layer, and each measured curve carries a second feature near the position of the other site's peak.

A published version exists (doi:10.1002/admi.70752, Advanced Materials Interfaces). Its page refused automated access, so it was not read; this review covers arXiv v1, without the Supporting Information.

**In plain language.** The authors looked at a one-atom-thick insulating sheet lying slightly rippled on platinum. The ripple and a small variation in how hard it is to pull electrons out of the surface are well shown. The claim that they have directly seen a chemical bond forming at the low points of the ripple is plausible but not yet demonstrated.

## 2. What the paper establishes

- The h-BN layer forms a corrugated moiré (A-01), with the stated h-BN orientation (A-02). AFM height spectra give 0.106(7) nm, which recomputes from the plotted minima and agrees with the computed value (A-04, A-05). Using AFM rather than STM height for this is a sound choice.
- The DFT model places valley N atop Pt and hill N over a bridge site (A-03).
- Clean Pt(110) shows a conductance maximum near −1.1 V (B-01), and the h-BN conduction-band onset sets in lower on valleys (B-07).
- Dominant conductance maxima near the Fermi level lie at +110 mV on valleys and −70 mV on hills (C-01).
- FERS shows a moiré-periodic work-function modulation of about 0.1 eV (D-04), reasonably read as a lower bound on the near-surface variation (D-09). The computed electrostatic potential shows how such contrast decays with height, which is useful for comparing methods.
- The limitations that spectral energies carry no uncertainties and that the 1.3 eV reduction is qualitative are stated in the paper.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The hybrid-state assignment and what is drawn from it (C-02, C-03, C-04, C-05, E-02)

The evidence is two dI/dV curves (Fig. 4a) and N-projected DFT LDOS (Fig. 4b).

- **References are missing.** No clean-Pt or missing-row spectrum is shown between −1 and +1 V in dI/dV. h-BN has a wide gap, so current near the Fermi level comes largely from substrate states, which may also vary across the moiré.
- **A shift is not the only reading.** The valley curve has a smaller maximum near −60 mV and the hill curve a shoulder near +40 mV (±20 mV). The data can be read as two features whose relative weight changes.
- **The agreement with DFT is partial.** One maximum per site agrees within about 0.1 eV. The largest computed valley peak (about +400 meV) is only a weak shoulder in the data, and the computed hill curve is nearly empty above +300 meV where the measured one rises. Pt d character and antibonding character are not shown.
- **Charge transfer is computed, not measured**, and the Bader value of 0.1 e does not say per what (C-06).

The narrower statement supported is that near-EF conductance differs between hill and valley, consistent with site-dependent N–Pt hybridization. The priority claim rests on the same assignment. Resolving it needs maps at +110 and −70 mV, clean-Pt and missing-row spectra with the same tip and window, a dense line cut across the moiré, and orbital-resolved vacuum LDOS.

#### I-2: The interface resonance and the barrier model (B-03, B-04, B-05)

Fig. 3a shows a clear valley bump near −0.7 V. The hill feature near −1.45 V is a very slight shoulder, no larger than other undulations of the same curve. Nothing tracks one state from valley to hill, and the identification with the clean-Pt resonance is not tested. The wide h-BN gap favours a substrate contribution to the in-gap signal, but hybrid states lie there too.

The paper says the model of its ref. 61 predicts an upshift at valleys and a downshift at hills, in agreement with the spectra. In that source (graphene on Ag(111), read as arXiv:1610.08228v1), the shift at 3.3 Å, the paper's hill distance, is close to zero; the largest downshift at any distance is about 0.27 eV, smaller than the 0.4 eV reported; and at the valley distance the upshift exceeds 1 eV against about 0.45 eV reported. Its authors also state that the predicted downshift could not be confirmed experimentally. The paper says quantitative agreement is not expected, though its conclusion states the two-way shift without that caveat; what remains is the direction of the trend with distance. A calculation for h-BN/Pt(110) at both heights, and fitted peak positions along the line cut, would settle it.

#### I-3: Conclusions that go past the measurements (C-09, E-03)

"Governed by" N–Pt coincidence rests on one computed structure in which registry, height and density of states change together. "A microscopic approach for engineering" charge transfer and work function is not demonstrated: nothing is varied or controlled. Both stand as a description of correlations in this system.

## 4. Minor and cosmetic points

- D-01: the Fig. 5 caption says the feedback was opened at 2 V, while Eq. 1 assumes a fixed field and comparable studies sweep at constant current. A rough estimate by this review shows a constant-height sweep would move the absolute Φs by about 0.3–0.4 eV, but the hill–valley contrast by only about 0.015 eV. State the feedback condition; the agreement of the absolute value with photoemission depends on it.
- D-06: ref. 32 reports 148 ± 17 meV (FER) and 86 ± 16 meV (KPFM) for h-BN/Cu(111), not the 50 or 300 meV endpoints for which it is cited. By the same method, Cu(111) is then comparable to the 110 meV found here.
- D-07: ref. 37 (arXiv v2) states roughly 0.5 eV for h-BN/Ir(111), although its data allow 0.4 eV, and describes its corrugation as weak (about 0.4 Å) against the 0.15 nm quoted from ref. 36.
- D-02: digitized Fig. 5c values have standard deviation 54 meV and standard error 10 meV; the quoted (11) is not the standard deviation the methods describe.
- D-03: agreement with PES does not calibrate the FERS value.
- C-06, C-07: state the Bader normalization and the reference energy of the "upshift".
- B-02, D-05: rest on unsupplied Figs. S3 and S5.
- B-06: the two-dimensional character under h-BN is asserted.
- B-08, D-08, D-10, D-11: plausible mechanisms that rest on unmeasured heights or assumed band alignment.
- Cosmetic: the potential maps are called Figure S5 in the Fig. 6 caption and S6 in the text; the Fig. 3 caption's colour order is reversed against hill and valley; one set point is given "for all spectra" although the clean-Pt trace does not reach it; "identifies" should be "identify" in the abstract.

## 6. References

Ref. 61 supports the model's shape only in part. Ref. 37 supports the method, and the 400 meV value only in part. Ref. 32 supports the corrugation but not the two work-function values. Refs. 39 and 25 could not be opened; statements resting on them (C-08, D-03, and the computed structure) are unchecked. Records of the checked references match.

## 7. Methods

AFM height measurement is sound, with the number of repeats missing. Spectroscopy lacks substrate references and maps near the Fermi level. The DFT potential analysis is informative; the spectroscopic comparison lacks orbital and vacuum resolution. FERS needs its feedback condition stated. Uncertainty estimators and numbers of spectra and tips should be given. There is no data or code statement. Two crystals and about ten preparations are reported.

## 8. What would settle the open questions

The first two items are the smallest set that would resolve I-1; there are no Critical findings.

1. Clean-Pt, missing-row, hill and valley dI/dV in ±1 V with one tip and matched stabilization, plus maps at the feature energies.
2. A dense ±1 V line cut across the moiré, and Pt-d/N-pz resolved vacuum LDOS.
3. A barrier-model or DFT evaluation of the interface resonance at 0.22 and 0.33 nm, with fitted experimental peak positions.
4. DFT with registry and height varied separately; per-atom Bader charges.
5. The FERS feedback state with z(V); refit if open-loop.
6. Correct or locate the comparison values from refs. 32 and 37; post the Supporting Information with the preprint.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: corrugated moiré | established |
| A-04: corrugation 0.106(7) nm | established |
| B-03: moiré modulation of Pt states | established in part |
| C-03: antibonding Pt d–N pz state resolved | established in part |
| C-04: pushed above EF at valleys | established in part |
| C-05: partial charge transfer and local bond | established in part |
| D-04: modulated work function | established |
| E-02: first site-resolved observation | established in part |
| E-03: approach for engineering | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | moiré with pronounced corrugation | 1 | Supported |  | High |
| A-02 | h-BN azimuth | 1 | Supported |  | Medium |
| A-03 | registry at hill and valley | 1 | Supported |  | Medium |
| A-04 | corrugation 0.106(7) nm | 2 | Supported |  | Medium |
| A-05 | agreement with DFT 0.10 nm | 1 | Supported |  | Medium |
| B-01 | state on clean Pt at −1.1 V | 1 | Supported |  | High |
| B-02 | quasi-1D surface resonance | 2 | Cannot Evaluate | Minor | Medium |
| B-03 | modulation of Pt states across the moiré | 2 | Partially Supported | Major | Medium |
| B-04 | resonance at −650 mV (valley) and −1500 mV (hill) | 2 | Partially Supported | Major | Medium |
| B-05 | barrier model agreement | 2 | Partially Supported | Major | High |
| B-06 | rearrangement makes the resonance 2D | 2 | Unsupported | Minor | Medium |
| B-07 | conduction-band onset 300 mV lower on valleys | 1 | Supported |  | Medium |
| B-08 | onsets differ because of B and N character | 1 | Partially Supported | Minor | Medium |
| C-01 | maxima at +110 and −70 mV | 2 | Supported |  | High |
| C-02 | DFT LDOS agrees well with experiment | 2 | Partially Supported | Major | High |
| C-03 | antibonding Pt d–N pz state resolved near EF | 3 | Partially Supported | Major | Medium |
| C-04 | state pushed above EF at strongly coupled sites | 3 | Partially Supported | Major | Medium |
| C-05 | partial charge transfer and local bond formation | 2 | Partially Supported | Major | Medium |
| C-06 | Bader charge 0.1 e from N to Pt | 2 | Partially Supported | Minor | High |
| C-07 | the hybrid state upshifts in both regions | 2 | Unsupported | Minor | High |
| C-08 | state localized on N (cited) | 1 | Cannot Evaluate | Minor | Low |
| C-09 | everything governed by N–Pt coincidence | 2 | Partially Supported | Major | Medium |
| D-01 | FERS analysis gives Φs as intercept | 1 | Partially Supported | Minor | Medium |
| D-02 | average 4689(11) meV | 2 | Partially Supported | Minor | High |
| D-03 | agreement with PES | 1 | Partially Supported | Minor | Medium |
| D-04 | spatially modulated work function | 2 | Supported |  | Medium |
| D-05 | 1.3 eV reduction against clean Pt | 1 | Cannot Evaluate | Minor | Medium |
| D-06 | Cu(111) modulations of 50 and 300 meV | 1 | Partially Supported | Minor | Medium |
| D-07 | Ir(111) modulation of 400 meV | 1 | Partially Supported | Minor | Medium |
| D-08 | low FERS value from distance dependence | 2 | Partially Supported | Minor | Medium |
| D-09 | FERS value is a lower bound | 1 | Supported |  | Medium |
| D-10 | 300 meV from the conduction-band onset | 2 | Partially Supported | Minor | Medium |
| D-11 | DFT reproduces both values | 2 | Partially Supported | Minor | High |
| E-01 | hybridization probed only by space-averaging methods | 2 | Cannot Evaluate | Minor | Low |
| E-02 | first site-resolved observation | 3 | Partially Supported | Major | Low |
| E-03 | an approach for engineering charge transfer and work function | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Armbrust et al., Sci. Rep. 7, 46561 (2017), read as arXiv:1610.08228v1 | full_text | confirmed |
| C-002 | Schulz et al., Phys. Rev. B 89, 235429 (2014), read as arXiv:1404.7371v2 | full_text | confirmed |
| C-003 | Grewal et al., Beilstein J. Nanotechnol. 12, 559 (2021) | full_text | confirmed |
| C-004 | Thaler et al., Phys. Rev. Research 2, 043156 (2020) | metadata | unverified |
| C-005 | Steiner et al., ACS Nano 13, 7083 (2019) | metadata | unverified |
| C-006 | Schulz et al., ACS Nano 12, 5274 (2018) | full_text | confirmed |

## Appendix C: Limits of this review

- Figures S1–S6 and the SI discussion of FER averaging were not available: not in the arXiv v1 PDF or ancillary files; the publisher page of the published version returned HTTP 403.
- The published version was not read and may differ from v1.
- Refs. 39 and 25 were not opened. Refs. 24, 28, 30, 34, 36 were not opened, so the values and statements attributed to them are unchecked.
- Refs. 37 and 61 were read as arXiv preprints.
- Source C-006 is used only as background for a checklist question.
- Values read from plots carry the stated reading uncertainties. The constant-height FERS estimate is a simplified model, not a reanalysis of raw data.
- The search for earlier site-resolved observations was not exhaustive.
- No raw data were available.
