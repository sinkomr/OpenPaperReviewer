# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Jiang et al. 2019 | abstract | could not open (Table S1 values) | — | stays unverified; only stated as unchecked |
| C-009 | Hota et al. 2019 | abstract | could not open (Table S1 values) | — | stays unverified; only stated as unchecked |
| C-013 | Maraqah et al. 1991 | metadata | could not open | — | stays unverified; no finding rests on it |

Valid: C-001 to C-007, C-010 to C-012, C-014, C-015 (12 sources). Record lookup: 13 matched; C-010 and C-011 first returned HTTP 429 and were found on a repeat lookup by identifier. For Major findings, C-001 and C-002 were re-read in the fetched full texts, C-004 likewise, and C-006 and C-010 abstracts were fetched again. C-007 is abstract only (publisher page not retrievable). One uncited outside item (a graphene-oxide electrolyte seen in a search result, block F-07) was removed.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, D-04 durations, 0.005 µA | discharge ≈1.5 × charge | 1.3-1.55 × | S19a turning points: charge ≈3550-3900 s, discharge ≈5050-5600 s | no, corrected |
| D-01, 0.01 µA | 2230 s vs 1940 s | ≈2270 vs ≈1910 s | digitized Fig. 3d | yes |
| D-04, Eq. 2 from traces | 1-1.5 × reported | 1.1-1.5 × | 0.005 µA × 5800 s / (2.5 V × 0.038375 cm2) = 302 vs 249; 0.5 µA × 25 s / 0.0959 = 130 vs 85 | range corrected |
| D-02 energy from traces | ≈0.0135 µWh/cm2 at 0.01 µA | 0.016 (0.01 µA), 0.017 (0.005 µA) | I ∫V dt from peak to 0 V, digitized Fig. 3d, / (2 × 0.038375 cm2) | no, corrected |
| D-02 normalisation | 15.5; 4.4 mWh/cm3 | same | 0.0124e-6/8e-7; 0.0124e-6/2.8e-6 | yes |
| D-05 | a few µW/cm2 | ≈3 | 6.5 µA/cm2 × ≈0.4 V (rough) | yes |
| D-11 | ≈18 × | 17.7 × | 275e-3 × 8e-7 = 0.22 µWh/cm2; /0.0124 | yes |
| A-06, Fig. S22 | 1.11e6 vs 1.0e6 Ω | same | read at 300 dpi | yes |
| D-06, S16 | ends ≈72 % at ±1.25 V | ≈70-75 % | read at 300 dpi | yes |
| D-09, S23 | 20-30 %; drop to ≈15 | e4 ≈102-110 to ≈77; e8 ≈90 to ≈70 | read at 300 dpi | yes |
| E-02 | 0.29 ± 0.03 eV | 0.289 ± 0.026 | 3.359 × 1000 × 8.617e-5 | yes |
| E-03 | dimensions not stated; "two orders" | given in S25c inset; several hundred times | 1.074e-6 S × 1.0 cm / (0.699 cm × 16e-4 cm) = 9.61e-4 S/cm | no, corrected |
| C-01 | 4-8 × lower | 3-8 × | 7200/2200 = 3.3; 9200/1100 = 8.4 | no, corrected |
| A-05, S15 | central 20-30 nm | ≈17-28 nm on fingers | read at 300 dpi | no, corrected |
| D-12 | ≈35 × below Wang | 34 × | 0.42/0.0124 | yes |

## 3. Quotations

All 37 claim texts were matched mechanically against a plain text extraction of the PDF: 37 exact, none unmatched. Locations of the Major claims were checked by reading.

## 4. Consistency

No mismatch was found between blocks, synthesis table and `claims.json` before the changes below. `claims.json` was rebuilt from the blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-06 | No liquid is added; S22 shows VMT governs the impedance; p.7 states water matters | partly | kept Major: no CV/GCD blank, and the introduction contrasts the device with electrolytes exposed to moisture exchange (p.2) without carrying the humidity dependence into abstract or conclusions | — |
| C-01 | The value is labelled optically extracted and model-extracted; no conclusion uses its absolute size | no | severity lowered Major to Minor | p.5 ("model-extracted effective conductivity"), Conclusions ("model-extracted MXene conductivity"): the conclusions use only spatial losses, judged under F-01 |
| C-05 | Thickness agrees with AFM; S11-S13 are bare-MXene controls; method is in ref. 38; conductivity is called model-extracted | controls were missed | answered with evidence; kept Major: the abstract claims the conductivity distribution and no model, fit quality or electrical check is shown | — |
| D-01 | The charge-based value at 0.01 µA (≈200) is close to 205; S20 shows a second device | no | answered with evidence; kept Major: device, current and single-electrode basis must be added, and e8 gives ≈170 | — |
| D-02 | Electrode-volume basis is standard and stated (p.13, p.19, Table S1 footnote, Conclusions) | partly | answered; kept Major: abstract and p.6 set 15.5 beside the 28 nm stack without the basis, and 0.0124 is not reproduced; confidence High to Medium since experts may weigh the convention differently | — |
| D-04 | The falling trend is clear, and efficiency is ≈100 % at 10 µA/cm2 (Fig. 3i) | yes | kept Major: stated values are not reproducible from the traces and discharge exceeds charge at low current | — |
| D-11 | A slip; 15.5 is given everywhere else | yes | kept Major: the printed conclusion must change | — |
| D-12 | Table S1 discloses its basis and lists areal values openly | yes | kept Major: "competitive" must be weakened (lowest areal energy; higher and solid-state work omitted) | — |
| F-01 | The paper compares pristine and cycled devices; pristine maps show even conductivity | no | answered with evidence; kept Major: pristine maps are other devices and already show edge rims | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Curve-level energy said to agree with 0.0124 | it is ≈30 % higher; not reproduced | group_D, synthesis, 05 | D-02 | no (confidence High to Medium) |
| 2 | Charge/discharge ratio and Eq. 2 range imprecise; e8 value missing | corrected | group_D, synthesis | D-01, D-04 | no |
| 3 | C-01 severity too high | Minor | group_C, synthesis | C-01 | severity |
| 4 | Conductivity ratio 4-8 | 3-8 | group_C | C-01 | no |
| 5 | Bare-MXene controls S11-S13 and model-extracted hedge omitted; ref. 38 abstract called "bare" electrodes | added; reworded | group_C, ref_38, synthesis | C-01, C-05 | no |
| 6 | VMT film dimensions said to be unstated; out-of-plane ratio wrong | corrected | group_E, 00 | E-03 | no |
| 7 | AFM stack heights overstated | ≈17-28 nm | group_A | A-05 | no |
| 8 | AFM states called alike | spread of up to ≈10 nm added | group_C | C-03 | no |
| 9 | Unregistered search-result source | removed | group_F, synthesis | F-07 | no |
| 10 | Pristine-comparison defence not addressed | added | group_F, synthesis | F-01 | no |
| 11 | D-05 estimate loosely worded | restated | group_D | D-05 | no |

Final sweep: no source was found to be in error, so none needed removing from use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 and C-009 (the Table S1 values for Jiang and Hota, stated as not checked; D-12); C-013 (ref. 27, stated as not read). No verdict of Contradicted and no finding's severity rests on them. Also unchecked: the full text of ref. 38 (C-007), Videos S1 and S2, the SI of the comparison papers, and ref. 28 behind B-03. Values from plots carry reading error of a few per cent (energy integrals perhaps 10 %).
