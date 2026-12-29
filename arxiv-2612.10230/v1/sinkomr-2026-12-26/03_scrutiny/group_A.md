# Phase 3: Group A, Junction materials and transport

### A-01: Al2O3 replaced by SiO2

**Claim (verbatim).** "Here we replace the Al2O3 in the tunnel barrier and on the junction electrode surface with silicon dioxide (SiO2)" (Abstract, p.1)

**Internal evidence.** Methods (p.11) deposit 1.5-3 nm SiO2 and then oxidise for 15 min at 50 mbar O2; a second oxidation at 10 mbar follows the 3 nm cap. EDS (Fig. 1c) shows O and Si where Al signal drops. Al2p XPS on a 20 nm Al / 3 nm SiO2 film (ED Fig. 3) finds 1.1 +/- 0.1 nm of surface Al oxide. So part of the barrier region is an Al oxide as thick as much of an ordinary barrier.

**Literature.** The two oxidation steps (15 min at 50 mbar, 20 min at 10 mbar) are the same as in the group's published Al/AlOx junction recipe [C-001]. AlOx barriers measured by STEM average 1.66 nm, spread 1.2 to 2.2 nm, in one sample oxidised under different conditions [C-009].

**Alternatives.** (1) The barrier is a composite SiOx/AlOx in which AlOx carries a large part of the tunnel resistance: nothing excludes it. Transport supports it: d_eff of SiO2 junctions (0.68-0.78 nm) matches the AlOx control (0.75 nm) and does not grow with SiO2 thickness (ED Fig. 5b); R0A at 3 nm SiO2 overlaps the Al2O3 band (Fig. 1e). Against this, R0A at 1.5-2 nm SiO2 (about 0.12-0.22 kOhm um^2) is 3-5 times below the Al2O3 band and it rises about 30-fold from 1.5 to 5 nm, so any AlOx under the SiO2 is thinner or leakier than the control barrier and the SiO2 does carry resistance. This limits, but does not exclude, an Al oxide sublayer. (2) Si0 in Si2p (ED Fig. 4) suggests Al reduces SiO2, which forms Al oxide.

**Standard practice.** A demonstration of replacement needs a depth-resolved chemical profile (EELS across the barrier) of a finished junction, or XPS after the full recipe against an AlOx reference (P-7, P-15).

**Strongest reading.** Evaporated SiOx is incorporated in the barrier and on the electrodes; the barrier and surfaces still contain Al oxide of order 1 nm.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Methods p.11; paper: ED Fig. 3, p.15; C-001; C-009
- **Would settle it:** Cross-sectional EELS line scans (Al, Si, O valence) through the barrier of a finished junction.
- **Summary:** SiO2 is added to the junction, but the recipe keeps both oxidations and XPS finds about 1.1 nm of Al oxide under SiO2.

### A-02: SiO2 has 30 times lower loss

**Claim (verbatim).** "silicon dioxide (SiO2), which exhibits 30 times lower dielectric loss than Al2O3." (Abstract, p.1; p.2; Fig. 1a inset)

**Internal evidence.** The resonator data support a low-loss e-beam film relative to Ta2O5 and the PECVD film. The ratio itself cannot be rebuilt: the Al2O3 value used and the SiO2 participation ratios are not given. The inset shows fit uncertainties as shaded bands, but none is given on the ratio. The inset shows Q near 1e7 (SiO2) and 3e5 (Al2O3) at p = 1e-3, a ratio near 30. The film was not measured in a junction, nor after the 50 mbar oxidation.

**Literature.** [16] gives several AlOx values [C-002]: intrinsic (1.74 +/- 0.7)e-2, participation-scaled metal-air (1.82 +/- 0.74)e-3, and (2.99 +/- 0.23)e-3 at one photon. Their ratios to 1.1e-4 are about 160, 17 and 27; they are not on one definition, and the paper does not say which it used. If it was the one-photon value, it is compared with a zero-power SiO2 value. Earlier work found deposited SiO2 lossy: CVD SiO2 comparable to AlOx [C-004]; intrinsic PECVD SiO2 about 3e-3 and thermal SiO2 3.1e-4 [C-005]. The PECVD film here is also high. The statement is therefore specific to a deposition method.

**Alternatives.** The extraction assumes permittivity 10 for the 14 nm layers; SiO2 is near 3.9. For a field normal to a thin layer, participation scales as 1/permittivity; for a tangential field, as permittivity. The two interfaces shift in opposite directions, so the size and sign of the change in the ratio are not determined here.

**Standard practice.** State the participation ratios, the AlOx value and permittivity used, and propagate uncertainties (P-3, P-13).

**Strongest reading.** Films of UHV e-beam SiO2 on Ta-on-Si resonators show roughly an order of magnitude or more lower loss than published AlOx values; the factor 30 cannot be reconstructed from the stated inputs.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-002; C-003; C-004; C-005; paper: SI pp.12-14
- **Would settle it:** Publish the participation inputs and repeat the extraction with SiO2 permittivity; measure AlOx and SiO2 films in the same geometry.
- **Summary:** Holds at most for the e-beam UHV films used; inputs to the ratio are undisclosed, and earlier CVD SiO2 was as lossy as AlOx.

### A-03: Consistent with ambient-grown SiO2

**Claim (verbatim).** "we indeed observe a surface loss tangent that is consistent with what was previously reported for SiO2 grown in ambient conditions [8]" (p.2)

**Internal evidence.** The paper reports 1.1e-4 per 2.5 nm (SI p.13) but says on p.2 that thermal Si oxide may have tan delta of about 1e-5, ten times lower.

**Literature.** The preprint of [8] finds that 1.5 nm of SiOx contributes under 10 % of an 11e-4 surface loss, so under about 1.1e-4, with no measured value [C-001]. No 1e-5 figure was found in the preprint.

**Alternatives.** The two numbers may refer to different normalisations (surface loss vs intrinsic); the paper does not say.

**Standard practice.** Quote both values on one definition.

**Strongest reading.** The measured value does not exceed the upper bound set by [8].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; paper: p.2
- **Would settle it:** One table of SiO2 loss values with a single definition.
- **Summary:** Ref. [8] gives only an upper bound for ambient silicon oxide, and the paper's own p.2 quotes a tenfold lower value.

### A-04: Loss tangents of 14 nm films

**Claim (verbatim).** "The TLS-related surface loss tangent is tan δSiO2 ,UHV = (4.1 ± 0.2) × 10−3 for 14 nm of SiO2 deposited by UHV electron beam evaporation" (p.2)

**Internal evidence.** SI p.13 calls 4.1e-3 (UHV) and 1.4e-2 (HV) 'Total Measured Loss', which includes 11.3e-4 from the bare resonator. The values agree with Fig. 1a: the UHV line gives Q near 2.2e6 at p = 1e-4, i.e. 4.5e-3 (read, +/- 15 %).

**Literature.** Loss model as in [25].

**Alternatives.** None needed; this is a labelling error.

**Standard practice.** Name the quantity as total surface loss.

**Strongest reading.** Total surface loss of the coated resonators is 4.1e-3 (UHV) and 1.4e-2 (HV).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI p.13, Eq. 4
- **Would settle it:** Correct the symbol and name in the main text.
- **Summary:** The SI shows 4.1e-3 is the total measured surface loss, including bare Ta-on-Si, not the SiO2 loss tangent.

### A-05: Loss depends on deposition technique

**Check.** Table 2 gives Q_TLS,0 of the four PECVD resonators several times below e-beam resonators of similar participation (P-10). The difference covers method and chamber together, which the claim's wording allows.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1a; paper: Table 2
- **Summary:** Ten e-beam and four PECVD resonators separate cleanly (Fig. 1a, Table 2).

### A-06: Isolated loss per 2.5 nm

**Claim (verbatim).** "The loss tangents for evaporated SiO2 in UHV and HV are found to be (1.1 ± 0.1) × 10−4 and (4.9 ± 0.4) × 10−4 per 2.5 nm, respectively." (SI p.13)

**Internal evidence.** Subtracting 11.3e-4 from 4.1e-3 and scaling linearly from 14 to 2.5 nm gives 5.3e-4, 4.8 times the quoted 1.1e-4; the HV case gives 2.3e-3 against 4.9e-4. The same factor in both suggests a participation conversion that is not written out.

**Literature.** Method cited to [8, 25].

**Alternatives.** A different normalisation (participation of the two interfaces relative to p_MS) could give the quoted value.

**Standard practice.** List p_SiO2,MA and p_SiO2,SA (P-13).

**Strongest reading.** Cannot be judged from the material given.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI pp.13-14
- **Would settle it:** The simulated p_SiO2,MA and p_SiO2,SA and the algebra from Eq. 4.
- **Summary:** The participation ratios that convert 14 nm totals into these values are not given.

### A-07: TEM confirms the replacement

**Claim (verbatim).** "We confirm with TEM that the Al2O3 dielectric layer in the tunnel barrier is replaced by SiO2 (Fig. 1b, c)." (p.2)

**Internal evidence.** Fig. 1c shows a band with O and Si and reduced Al counts. A projected EDS map at a 5 nm scale bar does not resolve a 1 nm AlOx sublayer from the Al electrodes, and no line profile or quantification is shown. The thickness of the imaged junction's SiO2 is not stated.

**Literature.** No outside source needed.

**Alternatives.** SiOx plus interfacial AlOx gives the same maps.

**Standard practice.** EELS or quantified EDS line profiles with the Al bonding state (P-7).

**Strongest reading.** Silicon and oxygen are present in the barrier region.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1c
- **Would settle it:** EELS Al L-edge across the barrier.
- **Summary:** EDS shows Si and O in the barrier region but cannot exclude Al oxide at one or both interfaces.

### A-08: XPS Al oxide peak reduced

**Claim (verbatim).** "We also observe in XPS that the peak corresponding to Al2O3 is significantly reduced" (p.2; ED Fig. 3)

**Internal evidence.** ED Fig. 3 shows one coated sample. 'Reduced' is relative to a reference that is not plotted.

**Literature.** Native oxide on Al films is about 2.7 nm [C-002], so 1.1 nm is a reduction if the same analysis applies.

**Alternatives.** The sample may not have had the junction oxidation; the text does not say.

**Standard practice.** Same-run uncoated control after the same oxygen exposure (P-4).

**Strongest reading.** A SiO2-coated Al film carries less Al oxide than published native-oxide values.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 3; C-002
- **Would settle it:** Al2p spectra of coated and uncoated films from one run, each after the full oxidation.
- **Summary:** Oxide is 1.1 nm on the coated film, but no uncoated reference spectrum is shown and the film is not a junction.

### A-09: Residual oxide from interface bonding

**Claim (verbatim).** "We attribute the residual Al2O3 peak to the interface layer between the metal and the oxide, where aluminum atoms bind to oxygen atoms in the SiO2 layer." (p.2)

**Internal evidence.** Si0 on Al and its absence on Ta oxide (ED Fig. 4) shows that some SiO2 is reduced at the metal. It does not show how much of the 1.1 nm oxide arises that way.

**Literature.** None cited.

**Alternatives.** Oxidation through a thin or porous SiO2 during the 50 mbar step (the step exists to fill pinholes) or during air exposure.

**Standard practice.** Compare films with and without the O2 step, transferred without air (P-5).

The SI itself says the nature of the intermediate peak is unknown and 'may arise' from the interface (p.15). Whether oxide remains in the barrier is judged in A-01.

**Strongest reading.** A reaction between Al and SiO2 contributes some interfacial oxide or silicon.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods p.11; paper: ED Figs. 3, 4
- **Would settle it:** Vacuum-transfer XPS before and after the oxidation step.
- **Summary:** Oxygen exposure after SiO2 deposition, or air, can equally form the oxide; neither is tested.

### A-10: Similar critical current density

**Claim (verbatim).** "Since these values are similar, minimal geometric modifications are needed to fabricate transmons with a SiO2 junction to achieve similar Josephson energy" (p.2)

**Internal evidence.** 62 nA and 105 nA over 0.3025 um^2 give 205 and 347 nA/um^2, as stated. From Fig. 1e, R0A spans about 0.14 to 4 kOhm um^2 between 1.5 and 5 nm, so similarity holds only near 3 nm.

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** Several junctions and the thickness (P-11).

**Strongest reading.** At one SiO2 thickness, Jc can be brought within a factor of about two of the Al2O3 control.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1d, e
- **Would settle it:** Jc statistics at the thicknesses used in qubits.
- **Summary:** One junction of each type, SiO2 thickness unstated, and Ic depends on that thickness.

### A-11: Weak exponential thickness dependence

**Claim (verbatim).** "We observe that R0 A scales exponentially with thickness; however, this exponential dependence is weak, with characteristic decay length 2κ ≃ 0.94 nm−1 ." (p.2; Fig. 1e)

**Internal evidence.** The exponential follows the data over 1.5-5 nm. The stated uncertainty +/- 0.06 ignores the area dependence of R0A (ED Fig. 6). For WKB tunnelling 2 kappa = 2 sqrt(2 m phi)/hbar, about 10 nm^-1 for phi = 1 eV and m = m_e. 0.94 nm^-1 would need phi near 0.01 eV, against fitted 1.5-2.7 eV (ED Fig. 5c). Both cannot describe a uniform SiO2 barrier of the nominal thickness.

**Literature.** Standard WKB estimate; no source relied on.

**Alternatives.** Transport limited by an AlOx layer or thin spots, with deposited SiO2 changing effective thickness or height only weakly; or actual thickness differing from nominal. Not tested.

**Standard practice.** Calibrated thickness and area-controlled series (P-15).

**Strongest reading.** R0A rises roughly exponentially with nominal SiO2 deposition at 0.94 nm^-1 for the junctions plotted.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e; paper: ED Fig. 6
- **Would settle it:** R0A versus thickness at fixed area, with TEM-measured barrier thickness.
- **Summary:** The fit describes the points, but R0A is not area independent, and the rate is about ten times below direct tunnelling.

### A-12: R0 versus area power law

**Check.** The data follow the fitted lines (P-15). Since alpha differs from 1, R0A varies with area (about 3 times over the 15-fold area range of the 1.5 nm series), which affects Fig. 1e; the sentence itself is correct.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: ED Fig. 6
- **Summary:** Both series follow A^-alpha with alpha near 1.4; the consequence for R0A is taken up in A-11.

### A-13: Barrier height rises with thickness

**Claim (verbatim).** "We observe an increase in the apparent potential barrier height with increasing deposited SiO2 thickness, which may arise from heterogeneity in the barrier throughout its thickness" (p.2; ED Fig. 5)

**Internal evidence.** The 2 nm device (two temperatures) gives 1.5 eV; 3 nm gives 2.0-2.5 eV; 4 nm 2.1-2.7 eV. The caption says device spread exceeds fit errors. Fit curves announced as dashed lines are not distinguishable in ED Fig. 5a.

**Literature.** Simmons-type model [31, 32].

**Alternatives.** Device-to-device variation; a composite AlOx/SiOx barrier whose composition changes with thickness, which the hedged wording covers.

**Standard practice.** Several devices per thickness (P-11).

**Strongest reading.** Devices at 3-4 nm give higher fitted barriers than the one at 2 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 5c
- **Would settle it:** Three or more junctions per thickness.
- **Summary:** The rise rests mainly on a single 2 nm device; 3 and 4 nm overlap.

### A-14: Similar DC transport

**Check.** Fig. 1d shows the same gap voltage near 0.4 mV and hysteresis; fitted values are close to the AlOx control. The similarity is also what an AlOx-dominated barrier would give (A-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1d, e; ED Fig. 5
- **Summary:** I-V shape, gap voltage, Jc within a factor of two and similar fitted barrier values.

### A-15: PECVD hydrocarbons add loss

**Claim (verbatim).** "suggesting that hydrocarbons are contributing additional loss in PECVD-deposited SiO2" (p.2)

**Internal evidence.** ED Fig. 2 compares one spectrum per method. The 1.6 ratio is visible on the main peak near 285 eV, while the caption assigns it to C-O near 286 eV.

**Literature.** Loss in CVD SiO2 has been linked to OH concentration [C-004].

**Alternatives.** Hydroxyl or hydrogen from precursors, film density, chamber vacuum.

**Standard practice.** Vary carbon alone, or measure OH by FTIR (P-5).

**Strongest reading.** The lossier film also carries more carbon.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 2; C-004
- **Would settle it:** Loss versus independently varied carbon and OH content.
- **Summary:** A carbon difference of 1.6 between two films is a correlation; hydroxyl content, a known SiO2 loss source, is not examined.

### A-16: Cited comparison gives factor 30

**Claim (verbatim).** "a systematic comparison between Al2O3 and SiO2 suggests that the dielectric loss of SiO2 is 30 times less than that of Al2O3 [8, 16, 26]" (p.1)

**Internal evidence.** The paper's own resonator work is introduced after this sentence, and p.2 then presents '30 times lower' as the paper's own estimate from it, citing [16] for Al2O3.

**Literature.** [8] bounds 1.5 nm of ambient SiOx at under 10 % of 11e-4 [C-001]; [16] gives AlOx intrinsic loss (1.74 +/- 0.7)e-2 and says SiOx is under 5 % of its resonators' loss [C-002]; [26] has no mention of SiO2 [C-003].

**Alternatives.** The factor may come from combining the AlOx value of [16] with this paper's own SiO2 number; the sentence attributes it to prior work.

**Standard practice.** State it as this paper's derivation, with the inputs.

**Strongest reading.** Published bounds indicate thin ambient silicon oxide is much less lossy than AlOx per unit of participation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; C-002; C-003
- **Would settle it:** Name the source value for each oxide and show the division.
- **Summary:** None of the three cited works reports a factor of 30: two give only upper bounds on silicon-oxide loss, one does not treat SiO2.

## Group A summary

- Verdicts: 3 Supported, 10 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-01
- Registry changes made in this phase: none
