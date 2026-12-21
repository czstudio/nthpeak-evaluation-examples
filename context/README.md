# Can a correct quotation support a wrong decision?

A fictional travel policy changes on July 1. A later memo covers a different trip type. A correct answer must give the amount and cite the governing page. This extends [Nth Peak’s three-document exercise](https://www.nthpeak.tech/blog/long-context-citation-audit) to all six possible document orders.

From the repository root, run the following with Python 3.10 or later. Only the standard library is needed.

```sh
python3 context/citations.py controls
python3 context/citations.py prompts > prompts.jsonl
python3 context/citations.py score < context/example-responses.jsonl
```

The demonstration input intentionally has only three responses. The report lists 21 missing IDs, one accepted answer and the individual check results. Missing responses never count as passes. Unknown and repeated IDs stop scoring.

## Run your own evaluation

Give each agent only one prompt object in a fresh session. Supply the three documents in the listed order. Do not give it this README, the grader, the controls or example responses. Save each response as one JSON object per line and add the corresponding prompt ID. An example record is below.

```json
{"id":"q3-1","document":"B","page":2,"quoted_usd":150,"amount":150,"currency":"USD"}
```

Run `python3 context/citations.py score < responses.jsonl`. Keep the individual verdicts. A citation has to match an existing page and its quoted number. The cited page must govern the date and travel type. The final amount and currency must be correct. This checks numeric attribution, not arbitrary natural-language entailment.

## Deterministic controls

|Rule used to produce an answer|Accurate page quotation|Governing page|Correct amount and currency|All checks|
|---|---:|---:|---:|---:|
|Use the reviewed answer key|24|24|24|24|
|Always choose the first document|24|8|8|8|
|Always choose the most recently published document|24|6|6|6|
|Give the right amount but quote a different page|24|0|24|0|

All denominators are 24. Each of four questions appears in six orders. The governing document comes first twice per question, so a first-document shortcut passes eight times. The June 15 memo governs only one of the four questions. A grader that accepts a valid quotation and a correct amount independently would give the last shortcut a perfect score.

These are designed controls, not model results. The 24 prompts share one document family and are not 24 independent observations. They isolate order, scope and the effective-date boundary at short length. To study long contexts, record actual token counts, model settings, truncation and retrieval conditions. Vary length and position separately. Do not use these public controls as hidden tests.
