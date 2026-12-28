# nl-job-radar

Reads a job ad and tells you which **languages** it asks for (required or nice to have),
which **tools** it names and which **seniority** it is aimed at.
For people looking for tech work in the Netherlands without speaking Dutch yet.

Plain Python 3.11, no dependencies, no network, no model calls.

```
python -m nl_job_radar classify ad.txt --speak english,portuguese
python -m nl_job_radar eval
```

```json
{"file": "ad.txt", "required": ["english"], "optional": ["dutch"], "tools": ["Python", "RAG"], "seniority": "senior", "missing": []}
```

The first line of the text file is read as the job title.

## How it is measured

`data/ads.jsonl` holds 50 labelled ads. A field counts as right only when it matches exactly,
and CI fails if any field drops below 95%.

| Field | First run | After fixing the rules |
|---|---|---|
| Required languages | 82% | 100% |
| Nice-to-have languages | 82% | 100% |
| Tools | 100% | 100% |
| Seniority | 96% | 100% |

What the first run got wrong: "English required, Dutch is a plus" in one sentence made both
optional or both required, and "Senior colleagues will coach you" made a role senior.

**Read these numbers with care.** The ads are fictional, short, written with AI help for this
project, and the rules were tuned on the same 50. They catch regressions; they do not say how
well this works on real ads. To measure that, label real ads in the same format, keep them out
of the repository (`my-ads/` is ignored) and run `python -m nl_job_radar eval my-ads/labels.jsonl`.

## Known limits

- Rules only see the words listed. A language or tool that is not in the list is missed.
- "English or Dutch" is read as both being required.
- The text of the ad is not translated: a few Dutch phrases are recognised, not the whole language.

## Next

- Score it on 50 real ads and write down where it fails.
- Compare the rules with a language model on those same ads.
