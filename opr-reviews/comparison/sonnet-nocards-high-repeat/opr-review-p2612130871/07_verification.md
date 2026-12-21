# Verification log

Done in a fresh context: no (no sub-agent tool was available, so the whole method, including this phase, ran in one agent; the verification below is a re-check by the same reviewer and is weaker than an independent one)
Web access: yes

## 1. Sources

Four sources could not be opened beyond the bibliographic record. `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-017 | [38] Beaurepaire et al., Appl. Phys. Lett. 84, 3465 | metadata | could not open beyond the record | none found (no text read) | marked unverified; used only for context in C-02, no verdict rests on it |
| C-018 | [29] Raju et al., Phys. Rev. Mater. 8, 014204 | metadata | open-access copy blocked by the network (403) | none found (no text read) | marked unverified; used only for context in A-02 |
| C-019 | [42] Niida et al., J. Phys. Soc. Jpn. 52, 1512 | metadata | no abstract reachable | none found (no text read) | marked unverified; used only for context in F-06 |
| C-020 | [26] Kren and Kadar, Solid State Commun. 8, 1653 | metadata | no abstract reachable | none found (no text read) | marked unverified; used only for context in A-04 |

Valid: C-001 to C-016 and C-021 (17 sources; 9 in full text, 8 at abstract level). The records of all 44 references with an identifier were also compared with the paper's reference list using `scripts/verify_citations.py`: 44 of 44 match; no notice was found on the arXiv page of the paper. A separate Crossref record shows an erratum for [11] (Phys. Rev. B 100, 169907); its content was not read, and C-012 is used only for the statement that the ANE and AHE share an origin.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-02, synthesis section 2 | easy-plane amplitude at 300 K is 24 percent of 10 K | 23.6 percent | 2.1 / 8.9 (Fig. 4b, read from the figure) | yes, within reading error |
| F-02, synthesis section 2 | hard-axis amplitude at 300 K is 16 percent | 16.4 percent | 0.95 / 5.8 | yes |
| D-01 | remanence about 36 percent here, paper states 34 percent | 35.6 percent | 1.6 / 4.5 (Fig. 2c, read from the figure) | yes within reading error; the paper's 34 percent is quoted as the paper's number |
| D-01, E-04 | non-hysteretic field-linear part about a quarter of the 7-T signal | about 25 percent | Fig. 2c, Eodd rises about 25 percent between 2 and 7 T | yes |
| A-02 | (02-20) reflection expected at 2theta = 38.46 degrees (Cu K-alpha-1, assumed), observed about 38.6 | 38.46 degrees | a = 5.4010 A, c = 4.3945 A from [27]; d(02-20) = a * sqrt(3) / (2 * sqrt(h^2 + hk + k^2)) with (h,k) = (0,2): 5.4010 * 1.7321 / 4 = 2.3388 A; 2theta = 2 asin(1.5406 / (2 * 2.3388)) = 38.46 degrees | yes (radiation not stated in the paper, so this is a plausibility check only) |
| A-02 | other peaks near 76.7 and 82.4 degrees | 76.7 and 82.4 degrees | same lattice parameters, d from the hexagonal formula, Cu K-alpha-1 | yes |
| C-02, synthesis M1 | moment per Mn about ten times that of Mn3Sn | 20.8 vs 2 mmuB per Mn: factor 10.4 | 0.05 muB per f.u. / 2.4 Mn = 20.8 mmuB; [9] gives about 2 mmuB per Mn | yes |
| B-07 | 30 nm is 1.4 times the penetration depth of 22 nm in Mn3Sn | 1.36 | 30 / 22 | yes |
| B-07, C-02 | [35]: Fe films 45, 90 and 19 nm against 17.3 nm | 2.6, 5.2, 1.1 | 45 / 17.3, 90 / 17.3, 19 / 17.3 | yes |
| D-02, M3 | coercivity about 0.4 T is more than eight times that of Mn2.4Ga crystals | at least 8 | 0.4 T / (below 0.05 T) in [28] | yes (a lower bound, since the [28] value is an upper limit) |
| A-01 | Mn2.86Ga is 74.1 at.% Mn, above 73.6 at.% (upper limit of the hexagonal range in [43]) | 74.1 | 2.86 / 3 = 0.9533 of Mn3: Mn fraction 2.86 / 3.86 = 74.1 | yes |
| E-03 | expected Ey minima about -0.5 and -4.1 against about -0.8 and near 0 observed | -0.5 and -4.1 | Eodd (about 3.9 to 4.5 at 7 T) and Eeven (about 0.2 and 1.8) from Fig. 2d, combined with the paper's own explanation of the two minima, compared with the minima read from Fig. 3b | yes: the mismatch stated in E-03 stands |
| F-04 | [32] gives about 6 percent change in thermal gradient over 10-300 K | 6 percent | quoted from [32] (C-001) | yes |

Reading errors from plotted figures are about 0.1 in the units of the figures.

## 3. Quotations

Every claim text in `claims.json` (41) was compared, after normalizing whitespace, hyphens, the degree symbol and math markup, with the text extracted from the paper. 38 matched as a single continuous string. Three did not match as one string (A-01, E-06, F-04) because the extracted text has a page break, figure text or a reference list inside the sentence. Each was then split into two pieces and each piece was found in the paper text; no wording error. The locations given for the headline claims (B-01, C-05, D-01, D-05, E-06, E-07, F-02, G-03) were checked against the page images and the figure crops. Quotations from outside sources in `citations.json` (17 with text) were checked by string search against the downloaded full text or the Semantic Scholar abstract; all 17 were found, and none is longer than 40 words. Four entries have no quotation (unverified).

## 4. Consistency

Verdict, severity and confidence were compared for every claim between its scrutiny block, the synthesis Appendix A table and `claims.json`. One difference was found and is described in section 6 (D-05 severity). After the correction, all 41 agree. Counts: 20 Supported, 15 Partially Supported, 6 Unsupported, 0 Contradicted, 0 Cannot Evaluate. The claim identifiers in the "used for" lists of `citations.json` were compared with the identifiers cited in the scrutiny blocks and reference notes.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| A-05 (octupolar order to 10 K, Partially Supported, Major) | Mn3Ga is known to be a non-collinear antiferromagnet with TN near 470 K; the loop and the signal at 10 K show a magnetic response consistent with it | yes, M3: [43], [27] and [9] report canting, distortion or metamagnetism, and the film's magnetic state is uncharacterized | none |
| B-07 (30 nm, bulk gradient, Partially Supported, Major) | the preserved polarity on flipping shows a bulk gradient, and the film is not thin compared with the 22-nm depth | yes, M1: the polarity argument is accepted as partial support; the film is 1.36 times a Mn3Sn depth, in a range [35] did not test | none |
| C-02 (dipole radiation negligible, Unsupported, Major) | the flip test and polarization independence exclude dipole radiation | yes, M1: [35] states that dipole emission is also unchanged by the flip; the moment is about ten times that of Mn3Sn | none |
| C-03 (octupole-driven bulk ANE, Eq. 1, Partially Supported, Major) | Eq. (1) is the standard ANE form and the octupole is known to give a large ANE in Mn3X [9] | yes, M1 and M2: the equation is accepted; the claim that it is the radiating term is not separated from the locked moment | none |
| C-05 (symmetries identify a bulk ANE, Partially Supported, Major) | the three symmetry tests are the standard ones | yes, M1: they exclude interfacial ISHE and AHE-type emission but not dipole radiation or a field-linear photo-Nernst term ([35], [32]) | none |
| D-02 (180-degree octupole switching, Partially Supported, Major) | the Zeeman mechanism for Mn3Sn is established [9] | yes, M3: the loop is consistent with it; no magnetization or Hall data on the film; coercivity at least eight times that in [28] | none |
| D-05 (hard-axis canting, Unsupported, Critical) | the response is linear and non-hysteretic, as expected from canting [40]; a non-magnetic film would give no signal | yes, C1: linearity does not discriminate; [32] shows field-odd emission from non-magnetic films at 10 K and 7 T; the waveform differs from the easy-plane one although the canting is static | severity re-examined, raised to Critical (section 6) |
| E-01 (0-T sinusoidal variation, Partially Supported, Major) | the 0-T scan shows a 360-degree variation with a 90-degree phase, which a field-induced signal cannot give | yes, M2: accepted as showing a crystal-locked signal at 0 T; no odd/even separation at 0 T and no poling protocol | none |
| E-06 (angular dependence shows octupole, Partially Supported, Major) | the anisotropy of the net moment is too small to explain the amplitude at 0 T | yes, M2: the moment is rigidly locked to the octupole by the easy-plane anisotropy ([9]); the data cannot tell which radiates | none |
| E-07 (contact-free readout at zero field, Partially Supported, Major) | the remanent state gives a finite signal at 0 T whose direction follows the crystal | yes, M2: a write-read cycle is not shown and the poling protocol is not stated | none |
| G-03 (demonstration of thermomagnetic generation and readout, Partially Supported, Major) | the emission and its crystal-fixed direction are shown | yes, in the summary and M1-M3: the demonstration holds for emission linked to the magnetic order, not for the octupolar attribution | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Group B summary counted 3 Supported and 4 Partially Supported | corrected to 4 and 3 | `03_scrutiny/group_B.md` | none | no |
| 2 | "Blocked by" lines listed claims that are Supported (D-04, D-06, F-05, G-01) | lines removed, or reduced to the failing claim (D-05: C-03; F-06: A-05; E-03: none) | `03_scrutiny/group_D.md`, `group_E.md`, `group_F.md`, `group_G.md`, `claims.json` | D-05, E-03, F-06, G-02 | no |
| 3 | Registry header said 40 claims | corrected to 41 | `02_claims_registry.md` | none | no |
| 4 | D-01 cross reference "(Q-8; ...)" pointed to an extraction question rather than the checklist item | changed to P-14 | `03_scrutiny/group_D.md` | D-01 | no |
| 5 | Coercivity comparison worded in different ways ("an order of magnitude", "eight times") | one wording kept: "more than eight times" (0.4 T against below 0.05 T) | scrutiny files, synthesis | D-02 | no |
| 6 | C-05 and D-05 left out two points found later: the non-hysteretic field-linear part of about 25 percent (C-05) and the near-unity residual resistivity ratio in [32] (D-05) | added to the scrutiny text | `03_scrutiny/group_C.md`, `group_D.md` | C-05, D-05 | no |
| 7 | The methods note on [32] described its beam geometry more precisely than [32] does | rewritten to say that [32] gives an 11-mm pump beam diameter and refers to a supplementary figure for the beam path | `05_methods.md` | none | no |
| 8 | D-05 had severity Major with verdict Unsupported although it is a headline claim (H4 in the abstract). Major is the right severity only when a narrower form of the claim stands; the narrower form here (linear, non-hysteretic response with opposite sign) is the separate, Supported claim D-04, and D-05 as registered is the mechanism only, for which nothing tested supports it. The check was prompted by the validator; the change is made because the reasoning above, applied to the rubric rule, gives Critical, and the basis is checkable (Fig. 2b, d; [32] and [40] read in full). The verdict is unchanged. | severity set to Critical; synthesis section 3.1 now holds this finding (C1), M-numbers shifted, counts and header text updated | `03_scrutiny/group_D.md`, `06_synthesis.md`, `claims.json` | D-05 | no (severity only) |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error; the four unverified sources ([38], [29], [42], [26]) appear only as context and are marked as such.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: [38] Beaurepaire et al. (the statement that THz emission from ferromagnetic films by ultrafast demagnetization is established, in C-02); [29] Raju et al. (the existence of earlier Mn3Ga film transport work, in A-02); [42] Niida et al. (the distortion of hexagonal Mn3Ga at low temperature, in F-06); [26] Kren and Kadar (the neutron-diffraction magnetic structure of Mn3Ga, in A-04). No verdict, and no Critical severity, rests on any of them. This was a single-agent run with no independent check; the figure readings in section 2 carry reading errors, and the substantive judgements (for example the Critical severity of D-05) are the reviewer's.
