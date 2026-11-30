# r/Mattress Recommendation Mining — Project Plan

DSE 207R final project. Mine r/Mattress, where post titles and bodies are the questions and comments are the answers, to find which mattresses the community recommends or warns against. Break the results down by year, and by type, price and firmness using a hand-built spec table.

> Living document: update the checklist and decisions as the project moves.
> The course due date needs confirming: the template says "Winter 2025 / due 15 Mar 2026", but the filename says Fall 2026.

## Progress

- [x] Plan and research questions agreed
- [x] `01_collect` Sections 1–2: Arctic Shift downloader (resumable, unfiltered)
- [x] `01_collect` full download (finished 2026-11-29: 197 months, 73,276 posts, 587,293 comments)
- [x] `01_collect` Section 3: raw → parquet (`data/raw/posts_raw.parquet`, `comments_raw.parquet`) with status columns, plus `data/raw_manifest.csv`
- [x] `01_collect` Section 4: completeness checks (all 12 passed)
- [x] `02_clean_eda`: 2020–2025 filter, cleaning, thread structure, EDA
  - [x] Section 1: load, filter to 2020–2025 (thread rule), column overview and selection
  - [x] Section 2: clean (is_mod, clean_text, urls)
  - [x] Section 3: thread structure (is_top_level, parent_comment_id, is_submitter, hours_after_post)
  - [x] Section 4: EDA
  - [x] Section 5: save (`data/clean/posts.parquet`, `comments.parquet`)
- [ ] `03_mentions_specs`: brand/model aliases, mention extraction, sleeper profile, spec table
  - [x] Section 1: load clean tables
  - [x] Section 2: discover brand names (name before "mattress" + name test), hand review in `ref/brand_review.csv` (462 rows, 177 brands)
  - [x] Section 3: match brands (57% of posts, 30% of comments name a brand; 34 brands = 80% of mentions)
  - [ ] Section 4: spec table
  - [ ] Section 5: asker profile
  - [ ] Section 6: save
- [ ] `04_stance`: hand-label sample → bag-of-words classifier
- [ ] `05_q1_rankings`
- [ ] `06_q2_profile_model`
- [ ] `07_q3_astroturf`
- [ ] Assemble `Final_Project_Fall2026.ipynb`, push processed data to GitHub
- [ ] Video (5–10 min)

## Decisions so far

| Topic | Decision |
|---|---|
| Data source | **Arctic Shift API.** The completeness checks in `01_collect` passed, so it is the only source. |
| Collection | Download **everything, unfiltered**: full history (June 2010 →), every field, deleted and removed rows included. Filter locally later. |
| Analysis window | **2020–2025** (6 full years). Applied in `02_clean_eda`. Note: 2020 = COVID buying shift. |
| Deleted/removed content | **Record, never drop.** `author_status` (active / deleted = account deleted / hidden = name hidden because the item was deleted or removed), `text_status` (ok / deleted_by_author / removed_by_moderator / removed_by_reddit / removed_other), `text_is_placeholder`. Only ~4–8% of rows lack an author name, since the archive captures items soon after posting. |
| Geolocation | Bonus only. At most a light keyword pass. |
| ML methods | Bag-of-words (CountVectorizer/TF-IDF) plus LogisticRegression / RandomForest. No MLPClassifier: there isn't enough labeled data for it to help. |
| Notebooks | One per stage. Each must run end-to-end with **Run All**, with no test-only cells. Shared code lives in `notebooks/mattress_utils.py`. |

## Research questions

1. **Q1: Most recommended vs. most warned against.** Rankings and trends by year, and by type, price and firmness.
2. **Q2: "People like me."** From the asker's profile (sleep position, weight, pain, hot sleeper, budget), predict the type and firmness the community recommends. Supervised scikit-learn model.
3. **Q3: Astroturfing.** How much of the recommendation signal comes from accounts that behave promotionally, and does the Q1 ranking change when they're removed? Unsupervised suspicion score.

Optional extras: complaint/regret topics (sagging, sleeping hot, off-gassing), whether upvotes track sentiment, online-only vs. retail brands.

### Q1 general approach
1. **Find mentions:** brand/model names in posts and comments, matched against an alias list. A reply to "Is X good?" counts as being about X.
2. **Label each mention:** recommend / warn / neutral. Hand-label a few hundred, then let a bag-of-words classifier label the rest. Asking about a brand is neutral, not an endorsement.
3. **Count one vote per person per brand per thread.**
4. **Rank:** by share of recommend votes and by share of warn votes, with a minimum number of votes to qualify. Also show raw volume.
5. **Break down** by year, then by type, price and firmness via the spec table.

### Q3 general approach
- **Per-account signals:**
  - one-brand focus
  - praising one brand while criticizing its competitors
  - new accounts
  - copy-pasted comments
  - coupon or referral links, "I work for…", brand flair
  - posting bursts
  - removal by mods or Reddit
- **Account age:** most posts include `author_created_utc`, so only a smaller set of accounts needs Reddit API lookups.
- **Validation:** self-disclosed brand reps serve as a partial answer key.
- **Robustness:** re-rank Q1 without the high-suspicion accounts.
- **Privacy:** report aggregates only, with hashed usernames, and never name individual accounts.

## Data

| Dataset | Source | Scope |
|---|---|---|
| Posts (all fields) | Arctic Shift | Full history, unfiltered |
| Comments (all fields) | Arctic Shift | Full history, unfiltered |
| Account info (age, karma, other subreddits) | Reddit API | Only candidate accounts for Q3 |
| Brand/model aliases | built from our own data (`ref/brand_review.csv`): candidates found by two text patterns, then reviewed by hand. No outside brand lists (review and retailer sites forbid copying, or block automated access) | 177 brands |
| Mattress specs (type, firmness, price, …) | hand-built (`ref/`) | Top ~40–80 models |
| Hand-labeled mentions | hand-built | ~500–800 |

Raw data stays local in `data/raw/`, and the clean full-text tables from 02 stay local in `data/clean/` (both git-ignored; the clean comments file is 172 MB, over GitHub's 100 MB limit). Only derived tables in `data/processed/` go to GitHub, with usernames hashed.

**What the data looks like so far:**
- The subreddit was nearly empty before October 2014, then grew steadily. It reached ~700 posts a month by 2023.
- In March 2023, 14% of posts had a deleted author.
- In March 2023, 39 of 691 posts were removed by moderators or by Reddit.

## Notebooks

```
notebooks/
  mattress_utils.py         shared paths/helpers
  01_collect.ipynb          download → raw monthly .jsonl → parquet + checks
  02_clean_eda.ipynb        2020–2025 filter, statuses, threads, EDA
  03_mentions_specs.ipynb   aliases, mentions, sleeper profile, spec join
  04_stance.ipynb           hand labels → bag-of-words classifier (vs. VADER baseline)
  05_q1_rankings.ipynb
  06_q2_profile_model.ipynb
  07_q3_astroturf.ipynb
Final_Project_Fall2026.ipynb   assembled at the end for submission
```

`03` reads the clean tables from `data/clean/`; later notebooks read the previous stage's output from `data/processed/`. The heavy steps, the download and the API lookups, stay out of the final notebook and are linked from the reproduction instructions.

## Limitations to report
- **Deleted/removed counts are a lower bound.** They reflect status at the time the archive captured each item, and the archive saved 2020–2021 posts months later than 2023–2025 posts, so rates aren't comparable across years.
- **Scores were captured early.** Upvote scores and comment counts were recorded soon after posting, so they aren't final.
- **The data reflects Reddit users,** who are mostly from the US and skew toward people with problems.
- **Q3 has no ground truth.** False positives are expected: enthusiastic real owners can look like promoters.
