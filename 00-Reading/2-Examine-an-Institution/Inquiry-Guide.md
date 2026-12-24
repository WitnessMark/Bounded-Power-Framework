# Inquiry Guide

An inquiry produces an **observed record** of an institution: what it can do to people, one power at a time, and how each power compares with the [Core Requirements](../../01-Framework/SCBP-04-Core-Requirements.md). The registration card describes the institution and identifies its powers. It can be made on its own. An evaluation or complaint is not a condition of registration. A Power Evaluation reports what exists and what is missing for one power. It is a structural description, not an accusation and not a verdict.

An inquiry needs no legal training, no detailed knowledge of the framework, no internal documents, and no one's permission. It draws on public sources: laws, regulations, court records, government reports, the institution's own publications, and reputable news. Some answers will not be found. Those are recorded as UNKNOWN, never guessed.

With an AI assistant, an inquiry takes between twenty minutes and an hour. By hand, it takes longer.

## 1. Choose the institution

Any institution that can affect people qualifies:

- a government body: police, a court, a jail, a benefits office, a licensing board;
- a private body people depend on: an insurer, a credit bureau, a platform, a tenant-screening company;
- a membership body: a homeowners' association, a cooperative, a congregation.

A very large institution, such as a whole city, a state or a large company, holds powers in many departments. The inquiry is narrowed to the part that matters.

## 2. Choose a card or evaluation

Look for the existing card first in the [registry](../../04-Registry/). If the purpose is to identify an institution and its powers, make just a registration card. To compare one or more powers against the requirements, choose the powers to evaluate. An institution usually holds several powers. A police department may use force, make arrests, run cameras and tow cars. Each is recorded separately, because each has its own limits and its own ways of being stopped. A few powers recorded well are worth more than many recorded badly.

For each power, the record establishes:

- what the power can do to people, and to whom;
- what it rests on: a law, a contract, a rule;
- whether an independent body authorized it, and whether it expires;
- whether harm limits are published;
- **what can stop it**, and whether anything can stop it as a whole;
- whether it reaches the four Floors: ecological, economic, agency, and human rights;
- what data it collects, and what it depends on.

## 3. Make the record

### With an AI assistant

1. **Download the bundle:** [AI-Registration-Bundle.md](AI-Registration-Bundle.md). It holds the instructions for the AI, the split forms, the combined reference form, the vocabulary and the full Core Requirements. Only the short part at the top, headed "FOR THE PERSON", is meant for people.
2. **Open a new conversation** in [Claude](https://claude.ai) or [ChatGPT](https://chatgpt.com) and **attach the file**. These two have drafted and reviewed records reliably; other assistants have searched instead of opening sources, or invented institutions.
3. **Name the institution and where it is**, for example "the county jail in [county], [state]", and send.
4. **Choose the card alone or the powers to evaluate** from the list the AI returns. Before it hands over the draft, the AI runs a first check for errors on its own work. That first pass helps, but it is not independent.
5. **Have the other assistant find what is wrong with it.** Download the [AI Record Review Bundle](AI-Record-Review-Bundle.md). If Claude drafted the record, open a new conversation in ChatGPT; if ChatGPT drafted it, use Claude. Attach the review bundle and the standalone card or whole record packet, and send. Each card and evaluation is reviewed separately inside it. Take the review report back to the first conversation, which resolves every finding.
6. **Read the draft and work through its checking list** (step 4).

### By hand

Complete the [registration card](../../02-Forms/04-Registration-Card.md) on its own, or, to assess powers, complete a separate [Power Evaluation](../../02-Forms/05-Power-Evaluation.md) for each chosen power. Each has its own sources, check status and version; the AI delivers them together in one [record packet](../../02-Forms/Record-Packets.md). The [classification key](Classification-Key.md) describes the call numbers; leave NNNN unassigned until registry intake for a new institution. Later records reuse the confirmed card's assigned number. The evaluation names the exact card version. The [combined form](../../02-Forms/01-Registration.md) remains available for older records and authorization.

A personal observation of a structural fact, such as what a notice said or what fee was charged, can be recorded as a `first_hand` source, with no link. A personal incident belongs in a separate [witness report](../1-Something-Happened/Witness-Report-Guide.md).

## 4. Check what came back

Every answer in a record is one of three kinds. No other kind is allowed.

| Answer | Meaning |
|---|---|
| A value with a tag such as `[S3]` | A fact, with its source listed in Part C |
| **UNKNOWN** | The available evidence does not establish the answer, including what could not be found, opened or verified |
| **NONE EXISTS** | Evidence shows the thing is absent: no expiry date, no published harm limit, no independent stop |

NONE EXISTS is often the most important finding, but only when evidence supports it. Failing to find something is UNKNOWN, not NONE EXISTS.

The AI ends with a **checking list**: each source it could not read in full, with its link, what to look for, and which parts of the record depend on it. Each source is opened and read. Where it says what the record says, `unverified` becomes `yes`. Where it does not, the record is corrected or the claim becomes UNKNOWN. A record with unchecked sources is a draft.

The independent AI review looks for the errors that matter most: a date, amount, quotation or court case that its source does not support; a claim with no source; something true of a parent company, another agency or another place, attributed to this institution; an allegation written as fact; a named person; and wording that judges rather than describes. It makes errors less likely, but it is not a person reading the sources.

The record's **Status** line, in *At a glance*, says what was actually checked: a draft, reviewed by the other AI assistant, or checked against its sources by a person on a given date. It never claims more than was done.

Then:

- **Every number has a source tag.** A number without one is sourced or changed to UNKNOWN.
- **People appear by role,** such as "the director" or "the arresting officer", never by name. An office that only one person holds, such as the Sheriff or the Mayor, identifies that person, so conduct is attributed to the office or the institution.
- **Every court case has a link** to the decision or to a reputable report of it. A case an AI cites without one may not exist, or may not say what is claimed; the checker flags it.
- **Facts stay apart from allegations.** A court judgment or a settlement is a fact; the claims in a lawsuit are allegations.

The checker in `02-Forms/` can test the file, for those who can run Python: `python3 validate_record.py CARD EVALUATION` (or one FILE for a combined record), with Python 3, `pip install pyyaml`, and `validate_record.py` and `VOCAB.yml` in the same folder. Every ERROR is fixed. The checker is optional.

## 5. Keep it

*The record belongs to its author.* It is saved wherever its author saves it, and no one files it. This project publishes no records of real institutions.

A record can be kept for private use, shared with others such as a neighbourhood group, a journalist or an oversight body, or published. Publishing is the author's choice and responsibility: the author is the one making those statements in public, and checks the sources again first. For a record about a private company, nonprofit or other organization that is not a government, it is recommended to send the organization the finished record first and give it up to 30 days to reply. The [Right of Reply Guide](Right-of-Reply-Guide.md) explains how. Until then the record stays private.

New information calls for a **new version of the file affected**, with a section headed "What changed from version 1" that quotes the old text, gives the new, and says why. The old version is never quietly overwritten.

An answer from the institution belongs beside the exact card or evaluation version it answers, as an **authority response**, not inside it. The author decides point by point whether to accept it in a new version. The [water utility example](../../03-Examples/SCBP-RSP-EXAMPLE-CITY-WATER-UTILITY-2026-11-05.md) shows the whole exchange.

## When something goes wrong

**The AI cannot read the bundle.** Attach it again, or try another assistant. Attaching works better than pasting.

**The AI invented a number or guessed.** Tell it: *"Use only public sources. Where the evidence does not establish an answer, write UNKNOWN. Write NONE EXISTS only where evidence shows it does not exist. Never estimate."*

**The AI cited an encyclopedia or a summary instead of the source.** Tell it: *"Cite the primary source: the law, the regulation, the court record or the institution's own publication. If you cannot open it, mark the claim unverified and put the link on the checking list."*

**The AI listed a stop path that is not real.** Paying, complying, leaving or switching a setting off is not a stop path. Neither is the general ability to pass a new law or abolish the institution, nor a vote by the institution's own board. A sunset vote that must take place, or a standing review body with power to end the power, counts if it is independent of the institution. Tell it: *"Count only stop paths that exist under current law and are held by someone independent of the institution."*

**The wording is loaded.** Tell it: *"Describe structure, not motives. No loaded words and no bold for emphasis."* "No expiry date exists" carries more weight than any adjective.

**The output stopped partway.** Tell it: *"Continue from where you stopped,"* then ask for the complete individual file, not a mixture of two files.

**The institution is very large.** Tell it: *"List its departments and their main powers, and let me choose."*

## Variations

- **Two institutions compared.** The same kind of power is recorded at each, such as jail fees in two counties, and the findings compared row by row.
- **One power in depth.** One power is recorded fully, then followed by questions about its stop paths or its data.
- **The examples first.** The [worked examples](../../03-Examples/README.md) are finished records of 32 fictional institutions.

## Records and witness reports

A record and a witness report are two halves of one picture. A **record** shows how an institution's powers are built: their limits, their stop paths, and their gaps. A **witness statement** puts on record what one of those powers did. See the [Witness Statement Guide](../1-Something-Happened/Witness-Report-Guide.md).

Either can be made without the other. A witness does not have to find a record. When both exist, anyone the witness asks, such as a lawyer, can read the statement against the record and see which part the incident bears on, such as a stop path that did not work. A shared record makes that easier.

## Purpose

The purpose is not to accuse. It is to make visible how a power is built: who holds it, what limits it, and what can stop it.
