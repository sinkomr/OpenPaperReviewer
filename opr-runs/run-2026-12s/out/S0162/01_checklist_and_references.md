# 01 Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply; none dropped):

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis choices available or reproducible? | C-AVAILABILITY | whole paper |
| P-2 | Are calibration, instrument floors and uncertainties given and carried through? | C-UNCERTAINTY | Tables 1-6 |
| P-3 | Are there blanks, nulls and controls (Ba-deficient without Eu, dummy sample, empty leads)? | C-CONTROLS | samples, Figs. 8, 13, 14 |
| P-4 | Are fits, windows, background and normalisation stated and tested? | C-PROCESSING | Figs. 2-5, 9, 11-14 |
| P-5 | Does each claim have evidence in proportion to it? | C-EVIDENCE | all |
| P-6 | Do text, tables and figures agree? | C-CONSISTENCY | all |
| P-7 | Are repeats or sample-to-sample scatter reported? | C-STATISTICS | all |

Ad hoc items (techniques: Rietveld XRD, XPS O 1s, magnetometry, dc transport, J-E mechanism fitting, lock-in magnetoelectric measurement):

| Item | Question | Source and benchmark | Where |
|---|---|---|---|
| P-8 | Is a refined composition physically allowed, and does the cell volume move as ionic radii predict? | ad hoc; crystallographic site counting and the radii the paper itself quotes (unverified judgement as a benchmark) | Table 1 |
| P-9 | Are O 1s components near 531 eV taken as oxygen vacancies without an independent probe? | ad hoc; Easton and Morgan 2025 [C-002] | p.11 |
| P-10 | Does the law of approach use the coefficient for uniaxial anisotropy, and does K1 agree with single-crystal values? | ad hoc; Shirk and Buessem 1969 [C-001]; derivation in Phase 3 D-06 | p.15, Table 4 |
| P-11 | Does a variable-range-hopping fit satisfy hopping length > localization length, over a range that can tell exponents apart? | ad hoc; hopping length formula [C-003] | Fig. 9 |
| P-12 | Does a Schottky or Poole-Frenkel slope give a permittivity of at least 1 and scale as 1/T? | ad hoc; emission equations as printed (eqs. 3, 4), review [C-004] (abstract only; the criterion is unverified judgement) | Figs. 12, S3 |
| P-13 | Is the lock-in signal shown to differ from inductive pickup (null sample, frequency and Hac dependence)? | ad hoc; Faraday's law (unverified judgement as a benchmark) | Fig. 14 |

## Part B: Reference triage

No headline claim of this paper rests on a citation as its sole support; the headline claims rest on the paper's own data. References that supply a number or basis:

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 57 Chiu 2014 | basis of Schottky and Poole-Frenkel analysis | pp.20-21 | matches | none seen | high |
| 47 Pollert 1983 | source of electron affinity 4.5 eV for work functions | p.14 | matches | none seen | medium |
| 15 Khademi 2012 | comparison values in introduction | p.3 | matches | none seen | medium |
| 18 Zafar 2017, 19 Liu 2020 | comparison in introduction; 19 also supports Msat discussion | pp.3, 14-16 | 18 not found by script (identifier ran into the next line); 19 matches | none seen | low |
| 52 Kishor and Bhowmik 2026 | basis of ME formula | p.24 | not found by script (identifier ran together) | not checked | low |

Records were looked up with `verify_citations.py` on 59 references with identifiers: 50 match; 4 first-author mismatches ([6], [13], [35], [53]) look like name-format differences, with [13] printing "Jai" where the record has "Jia"; 5 not found ([10], [17], [30], [43], [51]) because the text extraction joined the next reference onto the identifier, and they were not rechecked by hand. All other references are background, low priority.

Placeholders in the text: none found. [58] is printed as "J. Am. Chem. Soc." but its DOI prefix (10.1111/jace) is that of the Journal of the American Ceramic Society.

Relevant work not cited: Shirk and Buessem 1969 [C-001] for the anisotropy constant of BaFe12O19, which a reader would expect beside Table 4.
