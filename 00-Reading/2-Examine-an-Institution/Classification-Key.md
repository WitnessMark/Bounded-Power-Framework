# Classification key and map

*Proposed · 2026-12-23 · Vocabulary v1 · Classification only, not a finding or a grant of power.*

A registration card has a permanent record ID and a descriptive call number, like a library book. The call number helps readers find similar institutions; the record ID connects their records. Classification does not say what a power can do, how harmful it is, or whether it conforms.

## Read the number

`PRV-TRN-BPF-NNNN` is a draft card for a private transportation institution, such as a towing company. `PRV` identifies its sector; `TRN` its main function; `BPF-NNNN` is the unassigned accession number.

- Keep `NNNN` for every new **unregistered institution**, including its card and every link to it. Reuse the number of a confirmed existing card even on a new draft evaluation or statement. A short institution-and-place suffix distinguishes drafts within a packet: `SCBP-REG-NNNN-TOWING-CITY`. It is not globally unique. The AI never assigns the next number.
- A card on its own may be accepted at registry intake. Only then is it assigned an unused serial, after checking whether the exact institution already has a card. For example, if the registry assigns 0093, the stable record ID is `SCBP-REG-0093-TOWING-CITY` and the call number is `PRV-TRN-BPF-0093`. Record the allocation and update the owner's submitted, linked draft IDs and version references together before publication. See the planned registry intake procedure at https://github.com/WitnessMark/Bounded-Power-Framework/tree/main/04-Registry. Private or unsubmitted records stay with their authors. An allocation is not a review, approval, or adoption. No public intake is operating yet.
- A serial is never reused. The record ID and power IDs remain stable after allocation. Preserve previous versions and record former call numbers when classifications change; the function code can change without breaking links.
- A new evaluation of P2 is `SCBP-REG-NNNN-TOWING-CITY-P2-E1` (E2 for another evaluation); a statement keeps its own report ID and links by the card's full record ID and power ID. A witness need not know either ID.
- Historical `SCBP-REG` records and fictional `EX` cards keep their existing identities. Do not infer that an old serial was assigned to a new split card. Reconcile older entries that concern the same institution before assigning any numbers; preserve the historical records and cross-references.

Choose the sector of the identified holder, not its funding or geography. An international nonprofit is normally NPO, not INT; INT is for an international public or intergovernmental body. Choose the main function of that holder, not the category or harm of a particular power. A holding company and its operating subsidiary may be different holders. Use UNK if the evidence does not establish the classification; OTH means it is known but no listed code fits. Explain OTH in ordinary words. The codes are search aids, not boundaries on what can be recorded.

## Sector (who holds it)

| Code | Meaning |
|---|---|
| GOV | Government: national, state, regional or local |
| TRB | Tribal government |
| PRV | Private company |
| NPO | Nonprofit, association or cooperative body run for members |
| INT | International public or intergovernmental body |
| OTH | Other, including informal groups |
| UNK | Sector not yet established |

## Function (what it mainly does)

| Code | Meaning |
|---|---|
| POL | Policing and law enforcement |
| COR | Jails, prisons and detention |
| CRT | Courts |
| IMM | Immigration and borders |
| CHW | Child welfare |
| BEN | Benefits and social services |
| TAX | Tax and public revenue |
| UTL | Utilities: water, energy, waste |
| EMS | Fire, rescue and emergency services |
| HLT | Health care and public health |
| EDU | Schools and education |
| LIB | Libraries, archives and culture |
| LIC | Licensing and professional regulation |
| ENV | Environment and natural resources |
| FIN | Money, banking and payments |
| INS | Insurance and risk coverage |
| CRD | Scores, ratings and risk assessment |
| DAT | Data, records and software |
| PLT | Online platforms and apps |
| LAB | Work and employment |
| TRN | Transport, vehicles, parking and towing |
| HSG | Housing and land |
| REL | Religious and community bodies |
| HUM | Humanitarian and mutual aid |
| GEN | General government |
| OTH | Other |
| IND | Manufacturing and industry |
| ELC | Election administration |
| JUS | Prosecution and public legal services |
| STD | Standards and accreditation |
| INF | Public works and infrastructure |
| MEM | Membership and recreation |
| UNK | Function not yet established |

## Example map

| Sector | Function | Example call number (draft) |
|---|---|---|
| Private company | Transportation, parking, towing | PRV-TRN-BPF-NNNN |
| Government | Policing | GOV-POL-BPF-NNNN |
| Nonprofit | Health care | NPO-HLT-BPF-NNNN |
| Government | Environment | GOV-ENV-BPF-NNNN |
| Tribal government | General government | TRB-GEN-BPF-NNNN |
| Private company | Insurance and risk coverage | PRV-INS-BPF-NNNN |
| Private company | Ratings and risk assessment | PRV-CRD-BPF-NNNN |
| Unknown | Unknown | UNK-UNK-BPF-NNNN |

The machine-readable codes and sector mapping are in [VOCAB.yml](../../02-Forms/VOCAB.yml). Each power on a card has its own category from that vocabulary; for example towing a vehicle is property control (`property_land_or_seizure`) and compulsory storage charges are fees (`fines_fees_or_charges`). They remain separate powers even though the institution has one call number.

Use INS for bodies that determine insurance coverage or claims, including health insurance. A health care provider that delivers care is HLT. A rating firm supplying risk scores to insurers is CRD where scoring is its primary function; the insurance decision and the score are different powers. The sector is determined separately. Existing cards keep their permanent record IDs and previous call numbers in their history. Fictional examples use EXAMPLE record IDs, not allocated registry serials; their call numbers end in NNNN.
