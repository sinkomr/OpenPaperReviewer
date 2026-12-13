# Review of "Spectroscopic evidence of P-controlled Mn level hybridization in (Ga,Mn)(As,P)"

| | |
|---|---|
| Paper | arXiv:2612.11221, version v1 (7 Dec 2026) |
| Notices on the paper | none found (arXiv landing page checked 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (commit e9d91da) |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial: two of the 19 outside sources ([10] and [37] of the paper) were reached only as bibliographic records |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures room-temperature ellipsometry on three 30-nm (Ga0.93Mn0.07)(As1−yPy) films (y = 0.11, 0.26, 0.31), as-grown and annealed, and hard X-ray ARPES on two of them. From these it argues that P pushes the valence band away from the Mn levels, so that Mn states cross over from valence-band-hybridized at low P to localized and atom-like at high P. Much of the measurement holds: the lattice-parameter table recomputes exactly, the optical gap of the Mn films stays nearly constant while that of Mn-free Ga(As,P) rises, annealing changes the 2–3 eV ellipsometry response at low P, a distinct structure appears near 2.85 eV at y = 0.31, and valence-band features lie about 0.4 eV closer to EF in Mn films and move away from EF with more P. The interpretive headlines do not follow. The single most important reason: the 2.85 eV "Mn d–d" peak sits next to the GaAs substrate's E1 transition (≈ 2.95 eV) seen through a 30-nm film, and the paper has no Mn-free film at that P content and does not show the layer model. Neither end of the claimed crossover is therefore identified, and p–d hybridization is never measured.

**In plain language.** The authors shine light on thin magnetic semiconductor films and also knock electrons out of them with X-rays, to see how manganese atoms' electrons mix with the host crystal's electrons as phosphorus is added. They do see the spectra change with phosphorus. But the key new peak they attribute to manganese could come from the crystal underneath the film, and they did not measure a manganese-free film that would rule this out. So the changes are real, but what they mean is not yet shown.

## 2. What the paper establishes

- **Sample structure.** Table I's strain and misfit values follow exactly from its lattice parameters, and the Ga(As,P) references follow Vegard's law (A-02). The anneal raises TC in all three films, as intended (A-03). The Mn acceptor energies quoted for GaAs and GaP are correct (A-04, C-001).
- **Ellipsometry spectra.** All spectra share the expected III-V shape (B-01); the Drude response at low energy is visible, grows on annealing at y = 0.11 and falls with P (B-02, B-03). Annealing lowers ε2 between about 1.7 and 3 eV in the y = 0.11 and 0.26 films (B-05). A distinct structure near 2.83–2.89 eV appears at y = 0.31, before and after annealing (B-06, in that narrower form).
- **Optical gap.** E0 of the Mn films stays within 1.466–1.500 eV while that of Ga(As,P) rises with y, and the references show that the method resolves a film E0 shift in this geometry (B-08, B-09).
- **Photoemission.** The HARPES measurement is well referenced to a metal Fermi edge at a resolution well below the shifts discussed (Topic 3). Valence-band features at 1–2.5 eV and the ~7 eV feature lie about 0.4–0.5 eV closer to EF in the two Mn films than in Mn-free films (D-02, D-05, in that form), and lie 0.3–0.5 eV deeper at y = 0.26 than at y = 0.11 (D-03, in that form). The valence-band edge is visible in both kinds of film (D-06), and the sample grouping by map similarity is a fair qualitative reading (D-01).
- **Context.** The claims that (Ga,Mn)(As,P) already tunes anomalous Hall effect, anisotropy and TC are correctly cited (F-02).

## 3. Main problems

### 3.1 Critical

**The 2.85 eV peak is not shown to be a Mn d–d transition (C-03; carried into E-02, E-03, F-01).** The feature at y = 0.31 (EL = 2.83–2.89 eV, Table II) lies 0.06–0.12 eV below the room-temperature E1 of GaAs (2.95 eV, C-007), a transition the GaAs literature itself fits with a Lorentzian (C-006). The GaAs substrate is visibly present in every spectrum (the 1.42 eV E0 step in all panels of Fig. 1), and the film's own E1 shifts up with P (arrow at ≈ 3.1 eV in Fig. 1(d)), so a separate peak-and-dip appearing only at the highest y, and indifferent to annealing, is what substrate and film E1 would produce as they separate. The paper shows no Mn-free Ga(As,P) film at y = 0.26 or 0.31, no layer model and no fitted components (B-12). Its fitted half-widths of 0.34–0.66 eV are not atomic-like, and they do not show that the peak sharpens with P (B-07: the as-grown y = 0.11 Lorentzian is fitted narrower). The only outside support, a II-VI Cd1−xMnxTe study [37], could not be opened beyond its record (C-003) and concerns an isoelectronic host. The theory cited for the DBH-to-CFR language (C-005, full text) puts Mn in GaP, as in GaAs, in the (d⁵ + hole) dangling-bond-hybrid configuration; a CFR hole appears only in GaN. HARPES was not measured on y = 0.31. *Resolve:* SE on a Mn-free Ga(As0.69P0.31) film of the same thickness on GaAs with the same model; then a Mn series at y = 0.31.

**The low-P features are not shown to involve hybridized Mn states (C-01).** The "broad features" are an excess of as-grown over annealed ε2 (B-04); the as-grown Mn films are not above the Mn-free references at 2.5 eV. Defect broadening of E1 in as-grown low-temperature films, interstitial- or antisite-related absorption, and overlayer changes on annealing all give the same observation and are not excluded. The paper proposes no transition energy; the Mn d⁵ levels sit near Ev − 4 eV (C-005). The authors' own earlier SE/photoreflectance work on (Ga,Mn)As concluded against coupling of a detached impurity band to the valence band (C-008), and the paper does not reconcile this with its strongly hybridized low-P picture. *Resolve:* the same SE series on Mn-free LT-grown Ga(As,P) of equal y, as-grown and annealed.

**The annealing response is not shown to reflect valence-band-like states (C-02).** The weakening itself is observed (B-05), but the paper gives no mechanism with a testable consequence: hole density rises on annealing at y = 0.11 and falls at y = 0.26 (Table II) while the feature weakens in both. Removal of Mn interstitials or antisites, E1 sharpening and overlayer growth are not excluded. *Resolve:* the Lorentz amplitude against hole density across all films and Mn-free controls.

**Tuning of p–d hybridization and the crossover are not demonstrated (E-02, E-03, F-01).** No quantity measuring hybridization is reported. Both ends of the crossover rest on C-01 and C-03. "Without changing the Mn concentration" is nominal (A-01), while hole density (1.4×10²⁰–1.6×10²¹ cm⁻³) and TC (27–110 K) vary widely across the series. *Resolve:* an element-specific measure of Mn 3d character (resonant photoemission, XMCD) on all three films, with HARPES on y = 0.31.

### 3.2 Major

- **Valence-band shifts are shown for deep features, not for the band edge (D-02, D-03, E-01).** The paper itself states that the shift "vanishes as we approach 0 eV" and cannot locate the valence-band edge, and that HARPES does not show whether EF crosses the band. Only two Mn films were measured, the sample pairs differ in P, no VBM is fitted and no uncertainties are given. A rigid electrostatic offset between undoped references and heavily doped Mn films (band bending, surface photovoltage at 25 K) is not tested; the statement that bulk sensitivity "avoids" these effects is asserted (D-07). The Mn-level-to-VB separation of E-01 is never measured; it follows only if EF is pinned to the Mn levels, which is inferred from the constant E0 (C-04) rather than shown.
- **The ellipsometry fit cannot be seen (B-12).** Every SE number depends on a model described only in the missing supplement; Fig. 1 shows no fitted curves. Uncertainties larger than the values (Gamma at y = 0.11; N for two films) show undetermined parameters.
- **"Sharp" versus "broad" is not in the paper's own numbers (B-06, B-07).**
- **Interpretation of the constant E0 as Fermi-level pinning (C-04)** is a suggestion without a tested prediction. The causal link from the VB shift to the y = 0.31 transition (E-04) has no HARPES at y = 0.31.

## 4. Minor and cosmetic points

- Fig. 2(c) legend reverses as-grown and annealed relative to Table II (B-11, Cosmetic); no error bars although Table II gives ± 0.1–0.2 eV.
- Annealed y = 0.11 hole density 1.61×10²¹ cm⁻³ reaches the total Mn density for x = 0.07 (≈ 1.55×10²¹ cm⁻³) without comment; m* is not stated (B-10).
- The near-Γ integrated spectra (radius 0.5 Å⁻¹, against Γ–X = 1.11 Å⁻¹) are called "total DOS" (D-04).
- Mn content, P content and thickness determination not stated (A-01); TC values without uncertainty or data (A-05, Cannot Evaluate).
- Energy ranges differ between abstract and text (2.0–2.8 vs 2.0–2.6 eV; 2.6–2.9 vs 2.8 eV); "changing by less than 0.2 eV" for a 0.034 eV spread (B-09).
- "It is well-known" overstates a debated point, and [36] (by its abstract) does not address it (C-05). E-05's "favors the latter scenario" is unargued.
- Citation form: reference [20] is a placeholder ("[url]"); [13] author names garbled; [10] title misspelled; [2] has "et al." misplaced. Section III begins "is then measured" and cites [26]–[28] before [21]–[25], suggesting a missing passage.

## 6. References

- [11] Scarpulla et al. (full text, C-001): supports the GaAs (~110 meV) and GaP (~400 meV) acceptor energies.
- [39] Mahadevan and Zunger (full text, C-005): supports in part. It distinguishes DBH (GaAs) and CFR (GaN) holes and finds localization increasing from GaAs to GaP, but keeps GaP:Mn in the DBH-type (d⁵ + hole) configuration, so it does not support a CFR-like state at y ≤ 0.31.
- [38] Gray et al. (abstract, C-004): consistent with Mn-induced changes across the valence band of (Ga,Mn)As; the specific 7-eV shift and plotted values could not be checked.
- [10] Chapman and Hutchinson (C-002) and [37] Lee and Ramdas (C-003): could not be opened beyond their records. [10]'s value is independently confirmed through [11]; [37] is the sole outside support for C-03 and remains unverified.
- Not cited by the paper but relevant: room-temperature GaAs E1 (C-006, C-007); the authors' earlier (Ga,Mn)As E1 study, which reached the opposite conclusion on impurity-band–valence-band coupling (C-007, C-008).

## 7. Methods

- **SE layer model and substrate (Topic 1):** gap; the substrate is visible in every spectrum and no layer model is given. The Ga(As,P) references are a sound check on E0.
- **SE fitting (Topic 2):** gap; fits, residuals, correlations and m* not shown; several parameters undetermined.
- **HARPES referencing and band edges (Topic 3):** sound Fermi-edge reference and adequate resolution; no VBM extraction or electrostatic-offset check.
- **HARPES processing (Topic 4):** described; raw maps not shown; "total DOS" misnamed.
- **Samples and controls (Topic 5):** Table I is consistent; no Mn-free film at y = 0.26/0.31, no LT Mn-free annealing control, n = 1 per composition, HARPES missing at y = 0.31.
- **Consistency between techniques (Topic 6):** SE and HARPES overlap only on annealed y = 0.11 and 0.26; legend reversal; differing ranges.
- **Availability (Topic 7):** supplement referred to but absent; no data deposited.

## 8. What would settle the open questions

1. **(Resolves the Critical findings, with 2 and 3.)** SE on Mn-free Ga(As,P) films at y = 0.26 and 0.31, of the same thickness on GaAs, as-grown and annealed, analysed with the same, published layer model (C-01, C-03).
2. **(Critical.)** The full SE fits (components, residuals, figure of merit, correlations) for all spectra, showing whether the Lorentz term is required at each y and what its width is (B-04, B-06, B-07, B-12).
3. **(Critical.)** An element-specific measure of Mn 3d character and hybridization (resonant photoemission at the Mn 2p edge, XMCD) on all three Mn films, and HARPES on y = 0.31 (E-02, E-03).
4. Fitted valence-band-maximum positions with uncertainties for all HARPES films, with a core level in the same runs and a photon-flux series on the undoped references (D-02, D-03, D-07, E-01).
5. Measured Mn content and substitutional fraction for each film (SIMS or channeling), and Hall hole densities to compare with the Drude N (A-01, B-10).
6. The missing supplement (HRXRD, SQUID, Table 1s, strain/band-gap analysis) and corrected Fig. 2(c).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: P increases the Mn-level–VB separation | established in part |
| E-02: P systematically tunes p–d hybridization at fixed Mn | not established |
| B-04: broad absorption features at 2.0–2.8 eV at low P | established in part |
| C-01: these are transitions involving VB-hybridized Mn states | not established |
| B-05: they weaken on annealing | established |
| C-02: weakening is consistent with VB-like behaviour | not established |
| B-06: sharp, annealing-resistant peak at 2.6–2.9 eV at high P | established in part |
| C-03: the peak is an atomic-like Mn d–d transition | not established |
| D-02: Mn shifts the VB toward EF | established in part |
| D-03: more P shifts the VB away from EF at constant Mn | established in part |
| E-03: crossover from hybridized to localized Mn states | not established |
| F-01: a versatile platform for tuning impurity-state hybridization | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | x = 0.07, y = 0.11–0.31, 30 nm | 1 | Unsupported | Minor | Medium |
| A-02 | Table I lattice parameters and strain | 1 | Supported | none | Medium |
| A-03 | Annealing out-diffuses Mn interstitials | 1 | Supported | none | Medium |
| A-04 | Acceptor energy 0.11 eV (GaAs) to 0.4 eV (GaP) | 1 | Supported | none | High |
| A-05 | TC values (Table II) | 1 | Cannot Evaluate | Minor | Medium |
| B-01 | Common III-V spectral shape | 1 | Supported | none | High |
| B-02 | Drude weight at y = 0.11, larger after anneal | 1 | Supported | none | High |
| B-03 | Free-carrier response weaker at higher y | 1 | Supported | none | Medium |
| B-04 | Broad features 2.0–2.8 eV at low P | 1 | Partially Supported | Major | Medium |
| B-05 | Features weaken on annealing at low P | 1 | Supported | none | Medium |
| B-06 | Sharp, annealing-resistant peak at high P | 2 | Partially Supported | Major | Medium |
| B-07 | Sharp at high P, broad at low P | 2 | Unsupported | Major | High |
| B-08 | E0 of Mn films below Ga(As,P), ≤ 1.495 eV | 1 | Supported | none | Medium |
| B-09 | Optical gap nearly constant | 1 | Supported | none | Medium |
| B-10 | Hole density from Drude term | 1 | Unsupported | Minor | Medium |
| B-11 | EL vs y in Fig. 2(c) | 1 | Contradicted | Cosmetic | High |
| B-12 | SE fits presented | 2 | Cannot Evaluate | Major | High |
| C-01 | Low-P features = VB-hybridized Mn transitions | 2 | Unsupported | Critical | Medium |
| C-02 | Weakening consistent with VB-like behaviour | 2 | Unsupported | Critical | Medium |
| C-03 | High-P peak = atomic-like Mn d–d | 2 | Unsupported | Critical | Medium |
| C-04 | SE demonstrates Fermi-level pinning | 2 | Unsupported | Major | Medium |
| C-05 | "Well-known" Mn–VB hybridization near EF | 1 | Partially Supported | Minor | Medium |
| D-01 | Maps fall into two groups | 1 | Supported | none | Medium |
| D-02 | Mn shifts VB toward EF | 2 | Partially Supported | Major | Medium |
| D-03 | More P shifts VB away at constant Mn | 2 | Partially Supported | Major | Medium |
| D-04 | Total DOS; highest DOS at EF for y = 0.11 | 1 | Unsupported | Minor | High |
| D-05 | 0.4 eV shift of 7-eV feature | 1 | Supported | none | Medium |
| D-06 | VB edge visible in both films | 1 | Supported | none | High |
| D-07 | Bulk sensitivity avoids band bending/SPV | 1 | Partially Supported | Major | Medium |
| E-01 | P increases Mn-level–VB separation | 2 | Partially Supported | Major | Medium |
| E-02 | P tunes p–d hybridization at fixed Mn | 2 | Unsupported | Critical | Medium |
| E-03 | Crossover hybridized → localized (DBH → CFR) | 2 | Unsupported | Critical | Medium |
| E-04 | VB down-shift explains sharp d–d | 2 | Unsupported | Major | Medium |
| E-05 | HARPES + SE favour lattice-spacing scenario | 2 | Unsupported | Minor | Medium |
| F-01 | Versatile platform for tuning hybridization | 2 | Unsupported | Critical | Medium |
| F-02 | Prior tuning of AHE, anisotropy, TC | 1 | Supported | none | Medium |

Counts: 13 Supported, 7 Partially Supported, 13 Unsupported, 1 Contradicted, 2 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Scarpulla et al., PRL 95, 207204 (2005) [11] | full_text | confirmed |
| C-002 | Chapman and Hutchinson, PRL 18, 822 (1967) [10] | metadata | unverified |
| C-003 | Lee and Ramdas, Solid State Commun. 51, 861 (1984) [37] | metadata | unverified |
| C-004 | Gray et al., Nat. Mater. 11, 957 (2012) [38] | abstract | confirmed |
| C-005 | Mahadevan and Zunger, PRB 69, 115211 (2004) [39] | full_text | confirmed |
| C-006 | Lautenschlager et al., PRB 35, 9174 (1987) | abstract | confirmed |
| C-007 | Gluba et al., arXiv:1312.3930 (2013) | full_text | confirmed |
| C-008 | Gluba et al., APL 105, 032408 (2014) [26] | abstract | confirmed |
| C-009 | Dobrowolska et al., Nat. Mater. 11, 444 (2012) [12] | full_text | confirmed |
| C-010 | Yu et al., PRB 65, 201303 (2002) [36] | abstract | confirmed |
| C-011 | Fujii et al., PRL 111, 097201 (2013) | full_text | confirmed |
| C-012 | Li et al., JVST B 36, 02D104 (2018) [15] | abstract | confirmed |
| C-013 | Wang et al., JAP 95, 6512 (2004) [17] | abstract | confirmed |
| C-014 | Yastrubchak et al., JAP 115, 012009 (2014) [16] | abstract | confirmed |
| C-015 | Dong et al., PRMaterials 5, 014402 (2021) [42] | abstract | confirmed |
| C-016 | Liu et al., PRB 103, 214437 (2021) [40] | abstract | confirmed |
| C-017 | Cubukcu et al., APL 96, 102502 (2010) [41] | abstract | confirmed |
| C-018 | Lemaître et al., APL 93, 021123 (2008) [9] | abstract | confirmed |
| C-019 | Adachi, PRB 35, 7454 (1987) [34] | abstract | confirmed |

## Appendix C: Limits of this review

- The Supplemental Material (HRXRD, SQUID, the SE fitting description, Table 1s, the Ga(As,P) strain and band-gap analysis) was not supplied and is not on arXiv; A-05 and B-12 are Cannot Evaluate, and the SE layer model could not be checked.
- [10] and [37] could be reached only as bibliographic records (APS and ScienceDirect refused the connection); [38] and several others only at abstract level. Full texts of [39], [11], [12] and of two uncited works were read as arXiv preprints.
- No raw data were available; values from Figs. 1–4 were read by eye from page renderings at 100–220 dpi.
- The interpretation of HAXPES probing depth and depletion widths (D-07) is reasoning from standard semiconductor physics, not a verified source, and carries Medium confidence.
- No sub-agent tool was available; all phases, including verification, were run by one agent (see `07_verification.md`).
