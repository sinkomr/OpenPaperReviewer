# Review of "Coulomb blockade in microscopic material defects as a source of decoherence and noise in solid-state quantum circuits"

| | |
|---|---|
| Paper | arXiv:2607.15252v2 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports scanning-gate measurements on superconducting resonators that find gate-periodic resonator loss and frequency shifts, and attributes them to single-electron charging of metallic grains. The observation of Coulomb-blockaded charge islands that couple to the resonators, distinct from two-level systems, is well supported. The quantitative and general statements are weaker. The model parameters printed in the Fig. 2 caption do not give the plotted losses (they give millihertz where kilohertz are shown), the statement that cooling will not help rests on temperature data for one defect, the identification of the islands as metallic grains is indirect, and no data compare the defects with two-level systems in number or in loss. The single most important point to resolve is the parameter discrepancy, because it decides whether the model accounts for the size of the effect.

**In plain language.** The authors held a charged needle over a superconducting circuit and saw that some tiny spots absorb microwave energy in a regular pattern as the voltage changes. That pattern is what a tiny isolated patch of conductor gaining one electron at a time would produce. The paper does not show what the patches are made of, or that they matter as much as the better-known causes of energy loss.

## 2. What the paper establishes

- Gate-periodic structure with many equal periods, concentric rings and charge jumps (A-01, A-03), read as Coulomb blockade of a charge island (A-02).
- The frequency response does not saturate with drive over about four decades while a two-level system in the same field of view does, so the two differ (A-04, A-05).
- Linear-response relations between loss and frequency shift, and their independence of drive, follow as stated (B-04, B-05).
- For the defect of Fig. 1, no clear broadening or narrowing between about 0.25 and 1.1 K (Fig. S8).
- Film characterisation by XRR, XRD, AFM and SEM (C-03); citations for 1e periodicity and power-independent loss (C-08, C-09).
- At least one periodic defect on each of three resonators (D-02); such loss would be grouped with power-independent terms in a power sweep (D-05); making a qubit insensitive to offset charge would not remove it (D-09).
- The scanning-gate method and the Fourier pipeline are described in enough detail to follow, and the TLS in the same view is a good internal control.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Printed model parameters do not reproduce the plotted loss (B-02, B-03)

Eq. S37 with the Fig. 2 caption values (Cr = 5 x 10^-6 fF, Z = 50 Ohm) gives a peak δκ/2π of 0.55 mHz for Fig. 2d and 0.6 to 2.2 mHz for Fig. 2f, for temperatures 0.1 to 1 K. The plots show about 1.8 and 3.7 kHz. A separate capacitance estimate (δf/f = C_eff/2C_res, C_eff about (Cr/CΣ)^2 e^2/4kBT) gives the same order. Since δκ scales as Cr^2, Cr = 5 aF (a thousand times larger; a unit slip is one possible explanation, which is speculation) gives 0.55 kHz and 0.6 to 2.2 kHz, still a factor of about 2 to 6 short. A Cr near 9 aF would reproduce the Fig. 2d height, so this may be a misprint, but the value used is not stated, and Fig. 3 shows about 7 kHz at the Fig. 2f point (B-07). The temperature and impedance used are not stated, and the Fig. 2f fit uses Rt = 15 kOhm, below the RK = 25.8 kOhm that the stated validity condition of the theory requires Rt to greatly exceed. The periodicity and the difference between a defect with and without visible frequency shift are reproduced; the absolute magnitudes are not shown to be. Resolve by releasing the fit inputs and code.

#### I-2: That cooling will not help is shown for one defect only (B-11)

Fig. S8 (defect of Fig. 1) shows no clear narrowing between about 1.1 and 0.25 K, which supports the statement for that defect whatever sets its width. No other defect has temperature data, and p. 16 calls the thermal width of the Fig. 2f defect at 200 mK comparable to what is observed, which would let cooling narrow it. Resolve with width and peak loss versus temperature, to base temperature, for several defects.

#### I-3: Metallic grains are inferred, not identified; the size statement covers one defect (C-01, C-04, D-08)

No defect is imaged (position accuracy about 1 um), the materials analysis is of the Nb film only, and the paper itself lists other possible electron boxes. The electrostatic simulation treats only the NbN-on-sapphire defect (rg = 12 nm, disc on silicon), so "all the Sisyphus defects found are consistent with grains of size 10-30 nm" is shown by simulation for one of them (the fitted Cj of a second is compatible by the SI's junction estimate). The mitigation route by removing grains is a proposal that no experiment tests. Resolve with a per-defect size analysis and a comparison of defect density between films of different grain or oxide structure.

#### I-4: Parity with two-level systems and the challenge to the TLS picture are not measured (D-03, D-07)

No two-level-system count, no single-photon loss budget and no qubit are given. In Fig. S7c saturable loss is about 16 kHz while single defects add about 2 to 4 kHz at their peaks. What stands: a different loss mechanism, present on each device examined, worth including in loss budgets.

## 4. Minor and cosmetic points

- Model-data agreement in Fig. 1d is qualitative (B-01). The cross in Fig. 3 sits at about twice the Fig. 2f fitted loss (B-07).
- "V_rf^2 = ħω0/2Cr" uses the island coupling capacitance where the resonator capacitance is meant (B-06). Eq. S5 gives a zero-point voltage √2 below the circuit value that Eqs. S36, S37 correctly use (B-04).
- The lack of temperature dependence is linked on p. 4 to lifetime broadening in strongly coupled defects, but the defect measured was fitted with Rt = 600 kOhm, for which ħΓ/kB is about 1 mK and thermal theory predicts a fivefold broadening from 0.2 to 1 K; p. 6 and p. 16 allow other causes (B-10).
- A gate voltage does move the Fig. 2d defect off resonance, against "does not work for Sisyphus defects"; offset-charge jumps would make a static setting unreliable (D-06).
- Widths quoted on p. 16 (0.25 and 0.04) are twice what the quoted formula gives (B-08).
- Loss modulation is resolved only above roughly 100 to 1000 photons (B-09). The photon number for Figs. 2d and 2f is not given.
- In Fig. 2c the sharp features at <N> = 10^5 point upward in frequency, whereas Eq. S36 allows only downward shifts; this is above the photon number where the SI reports nonlinearity, and the cause is open.
- Thermal cycling is asserted without data (A-06). Tc data are not shown and bulk Nb is usually 9.25 K, not 9.4 K (C-07).
- Ubiquity of isolated grains is not measured (C-02); commensurability of fitted RC values is order-of-magnitude (C-05).
- Nb nanograins in the cited oxide appear only after a 360 °C anneal (C-06).
- "At least four defects": two clear, others faint or marginal; Fig. S14 peaks at 0.92, 1.85, 2.74 V^-1 are in ratio 1:2:3 (D-01). Coherence-time estimate holds in order of magnitude for this resonator only (D-04).
- Two broken cross-references "??" in the SI; no data or code statement; different Ctip values for defect A (2.3 x 10^-19 F on p. 17, 3.25 x 10^-20 F in Fig. 2) with the tip positions not given.

![Power spectra at one tip position, four peaks labelled as four defects](figures/figS14_psd.png)

*Panel b: peaks 1, 2, 3 sit near 0.92, 1.85 and 2.74 V^-1. From Fig. S14 of Banerjee et al., arXiv:2607.15252v2; CC BY 4.0; cropped and resized.*

![Fourier spectrogram with ridges labelled 1 to 4](figures/fig4_spectrogram.png)

*Note the unlabelled ridge at twice the frequency of the main ridge (for example near 1.8 V^-1 at +17 um). From Fig. 4 of Banerjee et al., arXiv:2607.15252v2; CC BY 4.0; cropped.*

## 6. References

Deep-dives: [33], [50], [38], [49], [29], [53] support their use (read as preprints). [51] supports only a narrower statement: the metallic nanograins follow heating to 360 °C (C-06). Reference identifiers that were checked matched their records; most entries without identifiers were not checked.

## 7. Methods

Scanning-gate identification of charging is sound. The Fourier processing is well described but its harmonic test is incomplete. Gaps: unstated fit inputs, no width-versus-temperature analysis, no low-power loss for the defects, no spatial or per-device materials correlation, no sampling log or TLS comparison, no data or code.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. Fit code, free parameters, T, Z, Cr and uncertainties; check that Eq. S37 regenerates Figs. 2d, 2f and 3.
2. Fitted peak width against temperature, to base temperature.
3. Loss budget at about one photon, separating TLS from periodic defects in the same scans.
4. Per-defect size estimates and a comparison across films with different grain or oxide structure.
5. Peak frequency versus position for all four labelled peaks; before/after thermal-cycle maps.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: Coulomb blockade of a charge island | established |
| A-05: distinct from TLS | established |
| C-01: tunnelling in metallic grains causes decoherence | established in part |
| D-02: defects very common | established |
| D-03: as common and debilitating as TLS | established in part |
| D-05: conventional analysis would misattribute | established |
| D-07: challenges TLS-limited paradigm | established in part |
| D-08: removing grains is a practical route | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | concentric rings | 1 | Supported | none | High |
| A-02 | Coulomb blockade | 2 | Supported | none | High |
| A-03 | offset jumps | 1 | Supported | none | High |
| A-04 | power independence | 2 | Supported | none | Medium |
| A-05 | distinct from TLS | 2 | Supported | none | High |
| A-06 | thermal cycling | 2 | Unsupported | Minor | High |
| B-01 | ring pattern reproduced | 2 | Partially Supported | Minor | High |
| B-02 | joint fit of kappa and df | 2 | Partially Supported | Major | High |
| B-03 | stated coupling capacitance | 2 | Contradicted | Major | High |
| B-04 | ratio at degeneracy | 1 | Supported | none | High |
| B-05 | photon-number independence | 1 | Supported | none | High |
| B-06 | coupling scaling formula | 1 | Contradicted | Minor | High |
| B-07 | position in Fig. 3 | 1 | Partially Supported | Minor | Medium |
| B-08 | thermal width agrees | 1 | Contradicted | Minor | High |
| B-09 | both responses power independent | 2 | Partially Supported | Minor | High |
| B-10 | lifetime broadening explains T independence | 2 | Contradicted | Minor | Medium |
| B-11 | cooling will not help | 2 | Partially Supported | Major | Medium |
| C-01 | mechanism in metallic grains | 2 | Partially Supported | Major | Medium |
| C-02 | grains ubiquitous | 2 | Partially Supported | Minor | Medium |
| C-03 | XRR and XRD | 1 | Supported | none | High |
| C-04 | all defects fit 10-30 nm | 2 | Partially Supported | Major | Medium |
| C-05 | RC values commensurate | 2 | Partially Supported | Minor | Medium |
| C-06 | nanograins in Nb oxide | 2 | Partially Supported | Minor | High |
| C-07 | reduced critical temperature | 1 | Partially Supported | Minor | Medium |
| C-08 | similar films, power-independent loss | 1 | Supported | none | Medium |
| C-09 | 1e periodicity | 1 | Supported | none | Medium |
| C-10 | not created by scanning | 2 | Supported | none | Medium |
| D-01 | four defects in one dataset | 2 | Partially Supported | Minor | Medium |
| D-02 | very common | 2 | Supported | none | Medium |
| D-03 | as common and debilitating as TLS | 3 | Partially Supported | Major | High |
| D-04 | handful limits coherence | 2 | Partially Supported | Minor | Medium |
| D-05 | misattribution | 2 | Supported | none | Medium |
| D-06 | gates cannot detune | 2 | Partially Supported | Minor | Medium |
| D-07 | challenges TLS paradigm | 3 | Partially Supported | Major | Medium |
| D-08 | eliminating grains | 2 | Partially Supported | Major | Medium |
| D-09 | immune to charge engineering | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | F. Persson et al. (doi:10.1021/nl903887x) | full_text | confirmed |
| C-002 | J.-S. Oh et al. (doi:10.1016/j.apsusc.2023.157297) | full_text | confirmed |
| C-003 | S. Bose et al. (doi:10.1088/0953-8984/18/19/010) | full_text | confirmed |
| C-004 | M. Drimmer et al. (arXiv:2403.12164) | full_text | confirmed |
| C-005 | D. Chouvaev et al. (doi:10.1103/PhysRevB.59.10599) | full_text | confirmed |
| C-006 | S. Kafanov et al. (doi:10.1103/PhysRevB.78.125411) | full_text | confirmed |
| C-007 | A. M. Savin et al. (arXiv:0707.0732) | full_text | confirmed |
| C-008 | T. Charpentier et al. (arXiv:2507.08953) | abstract | confirmed |
| C-009 | S. Casalbuoni et al. (arXiv:physics/0403045) | full_text | confirmed |
| C-010 | A. Roy-Gobeil et al. (doi:10.1021/nl504468a) | abstract | confirmed |
| C-011 | M. Hegedüs et al. (doi:10.1126/sciadv.adt8586) | full_text | confirmed |

## Appendix C: Limits of this review

Sources were read mostly as preprints or manuscripts. Refs. [64], [65], [43], [44] were not opened, and no verdict rests on them. Raw data and code are not available. Values read from plots carry the reading uncertainty of the rendered figures. The model evaluation assumes Z = 50 Ohm and the orthodox linear-response formulas of the SI; the authors' numerical code was not available. The novelty search was brief.
