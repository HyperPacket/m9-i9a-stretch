# Integration 9A — Query Suite Notes

Fill in one section per query (Q1–Q8) with:
- **Intent:** one sentence stating what the query answers in business terms.
- **Result:** the first 5 rows (or triple count for CONSTRUCT, boolean for ASK).

Use the template below.

---

## Q1 — Authors at NeurIPS

**Intent:** Retrieve a unique list of all authors who have published papers at the NeurIPS venue.

**Result:** 
- :author000
- :author017
- :author022
- :author035
- :author042

## Q2 — Papers per topic

**Intent:** Count the number of publications associated with each specific topic to understand research trends.

**Result:** 
- (:topic_multimodal, 5)
- (:topic_graph-neural-nets, 2)
- (:topic_information-retrieval, 4)
- (:topic_attention, 1)
- (:topic_interpretability, 2)

## Q3 — Canonical coauthor pairs

**Intent:** Identify distinct pairs of authors who have collaborated on one or more papers, listed once per pair.

**Result:** 
- (:author000, :author006)
- (:author000, :author037)
- (:author000, :author077)
- (:author000, :author082)
- (:author001, :author004)

## Q4 — Papers and DOIs

**Intent:** List all papers in the dataset and their DOIs, if available, ensuring papers without a DOI are still included.

**Result:** 
- (:paper063, None)
- (:paper043, "10.1234/example.43")
- (:paper004, "10.1234/example.4")
- (:paper007, None)
- (:paper048, "10.1234/example.48")

## Q5 — Prolific authors (ASK)

**Intent:** Determine if there are any highly prolific authors in the dataset who have authored more than 10 papers.

**Result:** True

## Q6 — 2023 papers with authors (CONSTRUCT)

**Intent:** Create a new graph containing only the authorship relationships for papers published in the year 2023.

**Result:** 31 triples emitted.

## Q7 — Top 5 most-cited

**Intent:** Find the 5 papers with the highest citation counts to identify the most impactful research.

**Result:** 
- (:paper063, 485)
- (:paper043, 475)
- (:paper004, 473)
- (:paper007, 470)
- (:paper048, 470)

## Q8 — "Hinton" via SKOS

**Intent:** Find all authors whose primary or alternative name matches "Hinton" to account for naming variations.

**Result:** 
- :author000 (matched via prefLabel)
- :author007 (matched via altLabel)
