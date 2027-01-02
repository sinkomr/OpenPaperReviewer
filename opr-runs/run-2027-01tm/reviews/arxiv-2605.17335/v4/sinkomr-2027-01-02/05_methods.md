# Phase 5: Methods deep-dive

## Topic 1: Contact geometry and quantisation

**What the paper does.** Local Rxx with source and drain at the ends of the top row (Fig. 1d inset); three nonlocal configurations. No optical image, dimensions or contact resistances.

**What standard practice requires.** Landauer–Büttiker values for each configuration, compared with data [C-003], [C-001].

**Assessment.** Gap. For the drawn six-contact geometry (assumption: unused contacts float and equilibrate, one helical pair, no backscattering) the values are: local h/2e² = 12.9 kΩ; Rnl (Fig. 1e, ED 6a) 2h/3e² = 17.2 kΩ; Rnl (ED 6b) h/3e² = 8.6 kΩ. Derivation: each segment between neighbouring contacts has resistance h/e²; current divides between the two paths in inverse proportion to their segment numbers (3:3 local; 2:4 nonlocal, giving 2I/3 on the short path and I/3 on the long one); Rnl = (segments between voltage probes) × (I_long/I) × h/e². Measured at ν = −2 / −3 (3 T, digitised): local 9.7 / 8.9; ED 6a 9.0 / 1.35; ED 6b 4.7 / 0.95 kΩ. The ν = −2 nonlocal values are 52–55 % of ideal in both geometries, a consistent reduction; ν = −3 is 8–11 %. Ref. 22's own nonlocal values are also well below ideal (about 15–20 %), which it attributes to bulk conduction [C-001]; the ratio of ν = −3 to ν = −2 in the same contacts does not depend on the drawing.

**Claims affected.** B-06, B-07, C-01, C-02, C-06.

**What would close it.** Device image, contact map, and measured-to-ideal ratios for several source–drain choices.

## Topic 2: Nonlocal controls

**What the paper does.** Normalises Rnl by Rxx; shows a 3 % floor at incommensurate fillings at B = 0 (Fig. 1f).

**Assessment.** Sound as a background check at B = 0 and for ν = −2. ED Figs. 6 and 9 show low Rnl away from commensurate fillings in field. Gap for ν = −3: the ratio is not shown at B = 3 T, where the bulk resistivity and magnetoresistance differ; no ohmic estimate is possible without dimensions.

**Claims affected.** A-08, C-01, C-02, C-07.

**What would close it.** Rnl/Rxx maps at 3 T and an exp(−πL/W) estimate.

## Topic 3: In-plane magnetoconductance

**What the paper does.** (G9T − G0T)/G0T (ED Fig. 7).

**Assessment.** Gap. No B⊥ is stated and the Methods list one 9 T magnet, so a 9 T in-plane measurement has B⊥ ≈ 0 and the reference is the B = 0 metal at ν = −3. Ref. 22 measured the response of states present at zero field and added activation analysis [C-001].

**Claims affected.** C-04, C-05, C-02, C-06.

**What would close it.** Tilted-field or vector-field data at fixed B⊥.

## Topic 4: Symmetrisation and sign conventions

**What the paper does.** Symmetrises Rxx and antisymmetrises Rxy at ±B (Figs. 2, 4, 5).

**Assessment.** Sound in principle. Fig. 5a is close to Fig. 2c with the sign reversed; the Fig. 4 caption writes the "symmetrized" Rxx with a minus sign between +3 and −3 T (evidently a typo, since the plotted values equal Fig. 2c). Rxy at ν = −2 is about 1.4 kΩ, 15 % of Rxx, so "nearly vanishing" is approximate.

**Claims affected.** E-04; caption typo.

**What would close it.** Stated sign convention and corrected captions.

## Topic 5: Temperature, field and gap determination

**What the paper does.** Rxx(T), Rxy(T) at 3 T; T* from one filling.

**Assessment.** Gap. No activation or compressibility gap for ν = −3; Rxy(T) at other fields not shown.

**Claims affected.** E-06, E-07, E-08, F-01.

**What would close it.** Gap against B, E, T from a bulk probe.

## Topic 6: Replication, uncertainty, availability

**What the paper does.** One main device (2.29°), one further device (2.89°, ED Fig. 5). No uncertainties, no repeat cool-downs, no data or code statement.

**Assessment.** Gap. Sound points: two nonlocal geometries and field sweeps up to 9 T are shown, and the independent figures agree with each other to a few percent for the local resistances (Figs. 2c, 2d, 3b, 4b).

**Claims affected.** B-05, B-08, B-09.

**What would close it.** Data deposit; a second device at the same angle.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 6 |
| P-2 | analysis detail | departs | A-01, A-03; Topic 4 |
| P-3 | same samples and values | departs | B-08, E-04 |
| P-4 | numbers recomputable | departs | B-02, D-03, E-02, B-09 |
| P-5 | figures match text | departs | B-03, D-06, D-07 |
| P-6 | separate data separate | complies | Fig. 2c and Fig. 5a differ only as expected apart from sign |
| P-7 | control for effect | not enough detail to tell | Topics 2, 3 |
| P-8 | alternatives tested | departs | B-07, F-02, F-03 |
| P-9 | evidence proportionate | departs | B-07 |
| P-10 | abstract matches results | departs | B-04, D-04 |
| P-11 | values beyond limits | complies | resistances lie below ideal helical values |
| P-12 | processing and raw data | not enough detail to tell | Topic 4 |
| P-13 | number of devices | departs | B-08 |
| P-14 | uncertainties | departs | Topic 6 |
| P-15 | calibrations | departs | A-01 |
| P-16 | Büttiker values | departs | Topic 1 |
| P-17 | independent gap probe | departs | Topic 5 |
| P-18 | in-plane test in right state | departs | Topic 3 |
| P-19 | plateau flat in ν, E, B | departs | B-03, B-05 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 changes are listed in 07_verification.md.
