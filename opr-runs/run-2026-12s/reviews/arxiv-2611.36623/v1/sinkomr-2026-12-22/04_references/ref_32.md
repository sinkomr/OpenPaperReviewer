# Reference [32]: NXem application definition

**Why it is on the reading list.** High: basis of the record layer and of claim F-05.

## 1. Record

Record check: not checked (cited web page unreachable); the definition was read from the pynxtools 0.17.1 package, nexus v2026.01
Notices on the source: none found

## 2. Access

Level reached: full text of the NXDL file. Read at: https://pypi.org/project/pynxtools/0.17.1/.

## 3. What the source reports

- A NeXus application definition for electron microscopy.
- Contains a recommended field operation_mode under measurement/eventID/instrument/ebeam_column.
- Also has a field imaging_mode under roiID/img (class of image signal), and no field named for the column imaging or diffraction mode.
- The bundled version may differ from the 2025 page the paper cites.

Supporting quotation: "<field name="operation_mode" type="NX_CHAR" recommended="true"/>" (applications/NXem.nxdl.xml)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| §4.2, p.9 | NXem has no field for the imaging mode | F-05 |

## 5. Alignment

Same schema; possibly a different release. operation_mode is described as the column's illumination-related operation mode.

## 6. Citation verdict

Supports in part: there is no dedicated column-mode field, but the free-text operation_mode could hold the value.

## 7. Consequence

F-05 judged Partially Supported, Minor.

Citation id in the citations table: C-005
