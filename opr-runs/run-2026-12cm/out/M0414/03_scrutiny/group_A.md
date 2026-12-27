# Scrutiny, group A: DFT band alignment and the effective work function

### A-01: Calculated SBH is linear in eWF with S = 1

**Claim (verbatim).** "This observed linearity with eWF is consistent with the Schottky-Mott relation, and independent of the choice of exchange functionals, yielding a pinning factor (S) of 1" (Results, first paragraph; Fig. 1b, Fig. S1, Tables 1 and S1)

**Internal evidence.** Refitting Table 1 (D3) gives slopes 0.997 (MoS2, 13 metals), 1.001 (WS2, 13) and 1.072 (WSe2, 9), with r^2 = 0.96-0.98. eWF - SBH is 4.23 ± 0.03 (MoS2), 3.88 ± 0.04 (WS2) and 3.48 ± 0.04 eV (WSe2), mean and standard deviation; Ir/WSe2 is the low point at 3.40 eV. Fig. S1/Table S1 (optB86b) show the same slope with offsets about 0.2 eV higher. 'Independent of the choice of exchange functionals' is shown for two dispersion schemes on the PBE/optB86b side, not for exchange functionals in general (vdW-DF2 is used only for binding energies).

**Literature.** Farmanbar and Brocks write the electron barrier as WM|MoS2 - chi, where WM|MoS2 is the work function of the MoS2-covered metal [C-001]; that is the paper's eWF.

**Alternatives.** The unit slope follows from how the two axes are built: if the TMD band edges keep a fixed position below the vacuum level on the TMD side of the slab, then SBH = E_C - E_F = eWF - chi identically. The linearity therefore tests rigid alignment of the TMD bands, not an independent law relating barrier to metal.

**Standard practice.** A dipole correction for the asymmetric slab is not stated (P-13). Items: P-9, P-13.

**Strongest reading.** In PBE-based slab calculations on pristine monolayers, the electron barrier equals the TMD-side work function minus a nearly metal-independent affinity, to about 0.1 eV.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 1; paper: Table S1; C-001
- **Summary:** Refit of Tables 1 and S1 gives slopes near 1; the result is an alignment identity within DFT.

### A-02: Smaller slopes against the clean-metal WF

**Claim (verbatim).** "when employing the traditional metal WF, the SBH data points appear scattered, displaying low slopes of 0.40, 0.30, and 0.25 for monolayer MoS2, WS2, and WSe2, respectively." (Results, first paragraph; Fig. 1a)

**Internal evidence.** The fitted lines and labels are in Fig. 1a. A refit of the WSe2 points read from the figure (WF ± 0.05 eV, SBH ± 0.02 eV) gives 0.25, matching. WF values are not tabulated, so MoS2 and WS2 were checked by eye only.

**Literature.** DFT pinning factors below one against the clean-metal work function are established [C-001, C-003].

**Alternatives.** Slopes depend on the metals chosen and on the 4-layer film work functions, which the Methods say vary between TMDs.

**Standard practice.** No uncertainty on the slopes is given. Items: P-9.

**Strongest reading.** Against the clean-slab WF the calculated barriers have slopes well below 1.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a
- **Summary:** Fitted slopes are shown in Fig. 1a; the WSe2 value reproduces.

### A-03: Electron affinity independent of the metal

**Claim (verbatim).** "these values remain consistent regardless of the specific metal contacts, agreeing excellently with those of freestanding monolayer cases." (Band alignment section, p. 6; Table 1)

**Internal evidence.** eWF - SBH from Table 1: MoS2 4.17-4.29, WS2 3.79-3.96, WSe2 3.40-3.52 eV, against free-standing values of 4.2, 3.9 and 3.5 eV. The text says 'As shown in Table 1, the derived chi2D values are', but Table 1 has no chi column; the values are derived by subtraction.

**Literature.** Same relation as in [C-001].

**Alternatives.** Orbital hybridization could shift chi for strongly bound metals; the scatter shows it is at most about 0.1 eV here.

**Standard practice.** Adequate for the claim. Items: P-9.

**Strongest reading.** The derived affinity is metal-independent to about ±0.1 eV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 1
- **Summary:** Recomputed affinities cluster at the free-standing values.

### A-04: eWF of Pt on the three TMDs

**Claim (verbatim).** "the eWF of Pt on monolayer MoS2, WS2, and WSe2 is 5.0 eV, 4.8 eV, and 4.5 eV, respectively." (Band alignment section, p. 5)

**Internal evidence.** Table 1 gives Pt: 4.92, 4.71 and 4.37 eV. The quoted 5.0, 4.8 and 4.5 eV are the Pd row (5.01, 4.80, 4.47 eV). Table S1 (optB86b) gives Pt 5.15, 4.98, 4.65 eV, which does not match either.

**Literature.** Not applicable.

**Alternatives.** A different supercell (Table 4) gives Pt 4.98 (MoS2) and 4.51 (WSe2), which would fit two of the three values; WS2 has no second Pt entry.

**Standard practice.** Not applicable. Items: P-10.

**Strongest reading.** Pt eWF is 4.92, 4.71, 4.37 eV in the D3 table the text is discussing.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1
- **Would settle it:** Correct the sentence or say which supercell or functional it uses.
- **Summary:** Table 1 lists 4.92/4.71/4.37 eV for Pt; the quoted numbers are the Pd row.

### A-05: eWF needed for ohmic p-type contact

**Claim (verbatim).** "Extrapolated eWFs required for ohmic p-type contacts of monolayer MoS₂, WS₂, and WSe₂ are 6.2, 5.9, and 5.4 eV, respectively." (Band alignment section, p. 5)

**Internal evidence.** With Fig. 1b's hole axis (hole barrier = 2.0 eV - electron barrier), the target is chi + 2.0 eV = 6.2, 5.9, 5.5 eV. The same 2.0 eV gap is assigned to all three materials and spin-orbit coupling is omitted, justified only by its effect on the conduction band at K. The valence-band splitting at K in W dichalcogenides is several tenths of an eV (recollection, not checked here), so the W-based targets are probably too high by part of that.

**Literature.** Not checked against an outside gap value.

**Alternatives.** A different quasiparticle gap moves all three targets one-for-one.

**Standard practice.** A gap and spin-orbit treatment consistent with the valence edge would be needed for a p-type target. Items: P-12.

**Strongest reading.** For an assumed 2.0 eV gap, targets are about chi + 2.0 eV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b; paper: Methods, SOC statement
- **Would settle it:** Recompute the valence edge with spin-orbit coupling and a material-specific gap.
- **Summary:** Holds only for an assumed common 2.0 eV gap without spin-orbit splitting of the valence band.

### A-06: Strain below 3% in the supercells

**Claim (verbatim).** "the superstructure was constructed with a strain (applied to the metal) of less than 3%." (Band alignment section, p. 5)

**Internal evidence.** Table 4 lists strains of 4.2%, -4.1% and 3.7%. The 3.7% case (Pd/WSe2, 4/3) has the eWF and barrier used in Table 1 and Fig. 1.

**Literature.** Not applicable.

**Alternatives.** The sign or definition of strain could differ between text and table; no definition would bring 3.7% below 3%.

**Standard practice.** Not applicable. Items: P-10.

**Strongest reading.** Most supercells are within 3%; some are near 4%.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 4; paper: Table 1
- **Would settle it:** State the actual strain per supercell.
- **Summary:** Table 4 lists strains up to 4.2%, including a cell used in Fig. 1.

### A-07: Linearity insensitive to strain

**Claim (verbatim).** "further DFT calculations on metal/TMD superstructures with varying strain confirmed that the linearity of the Schottky-Mott relation is insensitive to strain" (Experimental validation section; Fig. 4c, Table 4)

**Internal evidence.** Most pairs in Table 4 move along the unit-slope line. One entry is inconsistent: Au/MoS2 9/7 is listed with eWF 4.88 eV and barrier 0.52 eV, while Table 1 gives 4.69 eV and 0.52 eV for the same cell. 4.88 gives eWF - SBH = 4.36 eV against about 4.2 for the rest, and it is the visibly off-line Au point in Fig. 4c. Table 4 also labels the WSe2 Bi cell 7/13 where Table 1 has 12/13 with identical values.

**Literature.** Not needed.

**Alternatives.** Because SBH = eWF - chi (A-01), insensitivity mainly tests that chi does not change with metal strain.

**Standard practice.** Adequate apart from the table error. Items: P-10.

**Strongest reading.** Barriers follow eWF - chi across the strain variants, apart from one apparently mistyped entry.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 4; paper: Table 1; paper: Fig. 4c
- **Summary:** Holds; the one off-line Au/MoS2 point appears to be a table error (4.88 vs 4.69 eV).

### A-08: Extension to bilayers

**Claim (verbatim).** "The model extends effectively to bilayer TMDs, holding true irrespective of stacking order (Figure S7 and Table S2)" (Conclusion; Fig. S7, Table S2)

**Internal evidence.** Refit of Table S2: slopes 1.13 (2H MoS2), 1.08 (3R MoS2), 1.07 (2H WS2), 1.11 (2H WSe2), r^2 = 0.96-1.00. Two stacking orders were calculated for MoS2 only. Interlayer distances were copied from the monolayer cells.

**Literature.** Layer-number dependence of pinning against clean-metal WF is reported in [C-012]; it does not test eWF.

**Alternatives.** Same alignment identity as A-01.

**Standard practice.** Stacking independence for WS2 and WSe2 is untested. Items: P-9.

**Strongest reading.** Unit slope holds for bilayers in 2H, and in 3R for MoS2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S2
- **Would settle it:** Add 3R calculations for WS2 and WSe2 or restrict the statement.
- **Summary:** Slopes reproduce, but stacking order was varied only for MoS2.

## Group A summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01
- Registry changes made in this phase: none
