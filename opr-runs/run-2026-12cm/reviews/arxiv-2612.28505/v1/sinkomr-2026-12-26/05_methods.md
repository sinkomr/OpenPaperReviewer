# Methods deep-dive

## Topic 1: KPFM measurement and referencing

**What the paper does.** Regional means (Eq. 1), HOPG measured afterwards with the same probe, potentials quoted relative to it (Sec. 2.2).

**What standard practice requires.** State the KPFM mode and settings, since mode and stray fields change the measured contrast [C-001]; bracket sample scans with reference readings.

**Assessment.** Gap. No instrument, mode, lift height, bias or environment is given. One reference reading cannot be shown to apply to all scans; Au means move by +177, −7 and −259 mV. Sound: the within-map contrast cancels a common offset.

**Claims affected.** A-03, C-01, D-02.

**What would close it.** Mode and settings; HOPG before and after every map.

## Topic 2: Region selection and figure-to-number traceability

**What the paper does.** Au regions marked; MoS2 regions not (Sec. 2.2).

**What standard practice requires.** Every region used for a number should be shown; before and after regions co-located.

**Assessment.** Gap. Decoded maps reproduce Sample 2 contrasts to 4 mV but not Samples 1 and 3. Au regions differ in position between before and after.

**Claims affected.** A-06, C-02, C-04, C-05.

**What would close it.** Masks and raw maps.

## Topic 3: Topography analysis

**What the paper does.** One column-averaged profile per state; range and RMS; states that these are not areal roughness (Sec. 2.2).

**What standard practice requires.** Co-located areas, stated levelling; profile length and processing bias RMS [C-010].

**Assessment.** Gap. Rectangle lengths do not match profile lengths; accumulations are excluded. Sound: the formulas and the limitation to profiles are stated, and text values match the figures.

**Claims affected.** A-05, B-01 to B-04.

**What would close it.** Areal roughness on identical co-located areas, levelling stated.

## Topic 4: Ironing protocol and damage

**What the paper does.** DLC sphere (50 nm radius), 40 N/m nominal, force stepped within 120-400 nN, inspection between scans (Sec. 2.2).

**What standard practice requires.** Force per sample and outcome, since the result depends on force [C-003]; an integrity check.

**Assessment.** Gap. No per-sample force, speed, line spacing or pass count; no post-treatment spectroscopy. Sound: probe and force range are named.

**Claims affected.** D-01, D-05.

**What would close it.** A protocol table; Raman/PL maps.

## Topic 5: Identification of residues

**What the paper does.** Infers PDMS residue from morphology and prior work.

**What standard practice requires.** Chemical identification, or wording as hypothesis. PDMS residue is reported on transferred MoS2 [C-004, C-005], which makes it a candidate but does not identify these features; blisters of trapped material are an alternative source of raised features [C-011, C-009].

**Assessment.** Gap for the identification; the paper does label it an interpretation.

**Claims affected.** D-01, D-04.

**What would close it.** Nano-IR, ToF-SIMS or AFM phase/adhesion contrast on the features.

## Topic 6: Replication, uncertainty and data

**What the paper does.** Three flakes, one before/after pair each, no uncertainties; data on request.

**Assessment.** Gap. Noise is comparable with several effects (pixel std about 18 mV in Fig. 1(b) against a 29 mV contrast; about 0.1 V in Fig. 5(b) against a 41 mV change). Pixel noise averages down in a region mean, so offsets and region choice probably matter more. Raw data are not deposited.

**Claims affected.** C-01, C-02, C-04, C-07.

**What would close it.** Uncertainties including reference drift; deposit of raw scans.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code access | departs | Topic 6 |
| P-2 | uncertainties on values | departs | Topic 6 |
| P-3 | KPFM calibration stability | departs | A-03; Topic 1 |
| P-4 | untreated control | departs | C-01, D-04 |
| P-5 | alternatives measured | departs | D-01 |
| P-6 | processing and region choice | departs | A-06; Topic 2 |
| P-7 | conclusions match results | departs | D-04 |
| P-8 | figures agree with numbers | departs | A-05, C-02, C-04 |
| P-9 | selection and replication disclosed | not enough detail to tell | Topic 6 |
| P-10 | KPFM mode and settings | departs | Topic 1 |
| P-11 | co-located comparison | not enough detail to tell | A-05, A-06 |
| P-12 | roughness method dependence | departs | B-04; Topic 3 |
| P-13 | force tied to outcome | departs | D-05; Topic 4 |
| P-14 | flake integrity and identity | departs | A-02, D-01 |

## Effect on verdicts

No verdict changed.
