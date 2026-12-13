# Right of Reply: letting a private organization answer before you publish

*Guide v1 · 2026-12-13 · Published for independent review · Not adopted · Recommended, optional*

> **Status of this step.** Right of reply is **recommended, not required.** Whether it should become a required step before publishing records about private organizations is a question the maintainer is putting to legal counsel. This guide will be updated with the answer.

## Why do it

A record about a private company, nonprofit, club or school makes statements about an organization that can answer back, and that can sue. Sending the organization the record before you publish it, and giving it a fair chance to correct it, does three things:

- **It catches errors** that the sources, the AI reviews and your own check all missed. The organization knows its own facts.
- **It shows good faith.** A record that was sent to its subject, with a set time to respond, is strong evidence that the publisher cared whether it was true. In a defamation claim, that care matters.
- **It puts the organization's side beside the record,** where readers can weigh it, instead of in a lawsuit.

It does not give the organization a veto. You decide what to change, and a reply never replaces the record.

It is recommended for records about organizations that are not governments: institution type `private_company`, `nonprofit` or `other`. A government body usually cannot sue for defamation, though you may still offer it the same chance.

## Who does it

**The person who will publish the record.** That is usually the person who made it. If someone else will publish it, for example a journalist or a group you give it to, agree in advance who sends it. Whoever publishes the record answers for it ([Terms](../../TERMS.md)).

BPF does not send records, collect replies or hold records while they wait. During the reply window, the record stays **private, with you**. Don't publish it, post it in a public repository or folder, or share it beyond the people helping you, until the window has closed.

## When

After the record is ready to publish: the two independent AI reviews are resolved and you have checked every specific fact against its source (`checks.status: source_checked`). Send the version you intend to publish, not an earlier draft.

## Where to send it

To a contact the organization publishes for this kind of question. In order of preference:

1. its **legal department** or general counsel, if it publishes an address;
2. its **media or press contact**;
3. for a listed company, its **investor-relations contact**, or the address in its latest annual report;
4. for a small organization, its **registered office** or the contact address on its official website.

Use an address the organization itself publishes. Don't send it to an employee's personal address.

## What to send

- **The record**, exactly as you intend to publish it.
- **The [Authority Response Form](../../02-Forms/03-Authority-Response.md)**, so the organization can correct a fact, add information, or disagree with a finding in a form that can be filed beside the record.
- **A short cover note** that says:
  - what the record is: a structural description of the organization's powers, made from public sources under the Bounded Power Framework, and not an accusation or a verdict;
  - that you intend to publish it, and where;
  - the date by which you would like a reply. Allow **at least 14 days and at most 30**;
  - that you will consider every correction and change anything its sources show to be wrong;
  - that a reply received in time will be published beside the record, unless the organization asks you not to publish it;
  - how to reach you.

**Keep proof of sending:** the sent email with its date, or a tracked or certified letter receipt. Keep any reply, including a refusal to comment.

## When the window closes

- **If the organization replies with a correction** that its evidence supports, issue a new version of the record that fixes it. A new version always quotes what it changed (the form's "Versions" section).
- **If it disagrees**, or you don't accept the correction, publish the record with its reply filed beside it as an authority response. Readers see both.
- **If it doesn't reply,** you may publish. Add one line under the Status line in *At a glance*: "Sent to the institution for reply on [date]; no response was received by [date]."
- **If it asks for more time** for a good reason, you may agree a short extension. Note the new date.

In the record's front matter, record what you did:

```
checks:
  ...
  right_of_reply: {sent: YYYY-MM-DD, deadline: YYYY-MM-DD, response: none}
  # response: none | received
```

The checker reminds you of this step for a source-checked record about an organization that is not a government, if `right_of_reply` is missing. That is a warning, not an error: the step is recommended, not required.

## After publishing

A reply can still arrive after the window closes. Treat it the same way: correct what its evidence shows is wrong, in a new version, and file the reply beside the record. The record says how to send a correction; keep that address working.
