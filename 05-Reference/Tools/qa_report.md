# Registry QA + cross-reference report  (92 records, 146 typed edges)

## Top chokepoints (in-degree = records that depend on this node)
- 15  `SCBP-REG-0048-OHGA.md`  Ohio General Assembly
- 15  `SCBP-REG-0050-OHAG.md`  Office of the Ohio Attorney General
- 14  `SCBP-REG-0029-CCBOE-OH.md`  Cuyahoga County Board of Elections
- 12  `SCBP-REG-0034-CCCP-OH.md`  Cuyahoga County Court of Common Pleas — General Division
-  8  `SCBP-REG-0033-CCPO-OH.md`  Cuyahoga County Prosecutor's Office — Criminal Prosecution Function
-  8  `SCBP-REG-0049-OHSC.md`  Supreme Court of Ohio
-  6  `SCBP-REG-0061-NEORSD.md`  Northeast Ohio Regional Sewer District
-  6  `SCBP-REG-0028-CCCL-OH.md`  Cuyahoga County Council

## Mutual-dependency cycles (7)
- CDP-OH ↔ CCPO-OH
- CCEX-OH ↔ CCCL-OH
- CCCL-OH ↔ CCCP-OH
- CCPO-OH ↔ CCCP-OH
- OHGOV ↔ OHGA
- OHGA ↔ OHSC
- ICANN ↔ IETF

## Issues — 0 errors / 0 warnings / 3 info
- [INFO] SHCC-OH: non_consenting pop UNKNOWN — blocks §10.7 band check (direct)
- [INFO] CHOC-OH: non_consenting pop UNKNOWN — blocks §10.7 band check (direct)
- [INFO] CLEARVIEW-US: non_consenting pop UNKNOWN — blocks §10.7 band check (both)