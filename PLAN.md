# r/Mattress Recommendation Mining — Project Plan

DSC 207R final project. Mine r/Mattress, where post titles and bodies are the questions and comments are the answers, to find what the community associates with each mattress brand, which brands it likes or dislikes, and how much of the conversation is promotional.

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
- [x] `03_mentions_specs`: brand discovery and review, brand mentions, asker profile
  - [x] Section 1: load clean tables
  - [x] Section 2: discover brand names (name before "mattress" + name test), hand review in `ref/brand_review.csv` (462 rows, 177 brands)
  - [x] Section 3: match brands (57% of posts, 30% of comments name a brand; 34 brands = 80% of mentions)
  - [x] Section 4: asker profile (weight, sleep position, pain, sleeps hot, budget) and reply targets (type, firmer/softer)
  - [x] Section 5: save (`data/processed/mentions.parquet`, `asker_profile.parquet`)
- [x] `04_q1_brand_sentiment`: good-vs-bad sentiment per brand (own word lists, negation marking, diverging bars), findings
- [x] `05_q2_brand_characteristics` (**archived 2026-12-02** to `notebooks/archive/`, kept whole in case it comes back; dropped to keep three distinct questions: Q1 sentiment, Q2 thickness, Q3 astroturfing): four shopping characteristics per brand (firm, affordable, lasts, eco / natural; net + vs − words, vs average brand) as a heatmap, chi2 distinctive words as support, findings. Tried and dropped 2026-12-01: 17 hand-made word groups, KMeans brand groups, an MLP brand classifier
- [x] Split the old `04_q1_brand_associations` into 04 (Q1) and 05 (Q2) (2026-11-30). The old Q2 firmer/softer model moved to `notebooks/archive/` (dropped: the target felt forced and the model barely beat the baseline)
- [x] `06_q3_astroturf`: suspicious = copy-paste OR promo (300 of 9,074 accounts; industry flair 25.9% vs 3.1%); chart of brand share + account counts
- [x] `05_q2_mattress_thickness` (added 2026-12-02 as `07_q4`, renamed to Q2 when the old Q2 was archived): thickness in inches parsed from raw texts 2016–2025 (8–20", "mattress" must be named), one vote per person per thickness per year, 100% stacked bars by band. Average 10.6" (2016) → 12.2" (2025); 14"+ 3% → 32%
- [ ] Assemble `Final_Project_Fall2026.ipynb` (saved outputs + "Data and reproducibility" section)
- [x] Data uploaded to the restricted Drive folder `DSC_207R_Final_Project_Dataset` (link in the final notebook, Step 1.3); repo at https://github.com/GoldenMouse/DSC207R-Final-Mattress-Project
- [ ] Video (5–10 min)

**Final notebook motivation (user, 2026-12-01):** open by defending the large data-curation effort (full Arctic Shift download, cleaning, hand-reviewed brand list) as driven by personal interest: our own long, frustrating mattress hunt, and being lifelong Reddit users who turned to r/Mattress for advice. User's details: a 5-year search, at least 6 mattresses bought and returned, knows mattresses better than many salespeople; lifelong Reddit user. That domain knowledge shaped the brand review, the four Q2 characteristics and the store/model-name exclusions.

## Decisions so far

| Topic | Decision |
|---|---|
| Data source | **Arctic Shift API.** The completeness checks in `01_collect` passed, so it is the only source. |
| Collection | Download **everything, unfiltered**: full history (June 2010 →), every field, deleted and removed rows included. Filter locally later. |
| Analysis window | **2020–2025** (6 full years). Applied in `02_clean_eda`. Note: 2020 = COVID buying shift. |
| Deleted/removed content | **Record, never drop.** `author_status` (active / deleted = account deleted / hidden = name hidden because the item was deleted or removed), `text_status` (ok / deleted_by_author / removed_by_moderator / removed_by_reddit / removed_other), `text_is_placeholder`. Only ~4–8% of rows lack an author name, since the archive captures items soon after posting. Q1–Q3 leave out texts by deleted/hidden accounts (2026-12-01): one vote per person needs a known author (about 1% of single-brand texts). |
| Geolocation | Bonus only. At most a light keyword pass. |
| ML methods | scikit-learn `CountVectorizer` (bag of words) in Q1 and Q2. Q2: four short word lists (standard shopping criteria) + `chi2` for distinctive words. Sentiment from our own good/bad word lists: NLTK's VADER was tested on 12 mattress sentences: 5 right vs 7 for our lists, and 3 of VADER's errors were backwards ("back pain is gone" negative, "sagging" neutral; brand "Boring" scored as a feeling), shown in 04 Section 3. NLTK's `mark_negation` + `TweetTokenizer` for negation. Q3: a simple rule. No classifier (the course grades using a library well, not method complexity). |
| Scope cuts (2026-11-30) | **No spec table** (firmness/type/price per model needs ~40 site visits; brands span many types and prices). **No stance labeling** (would need 500–800 hand labels). **No year-by-year trend in Q1** (brands launch and disappear during 2020–2025; per-year counts get thin; archive timing differs by year). |
| Notebooks | One per stage. Each must run end-to-end with **Run All**, with no test-only cells. Shared code lives in `notebooks/mattress_utils.py`. |

## Research questions

**One deliverable per question** (decided 2026-11-30): one method and one headline chart each. Extra analyses stay in the notebooks as supporting work only.

1. **Q1: Brand sentiment.** Which brands does r/Mattress like or dislike? Our own positive/negative word lists with negation marking (Pang et al. 2002 method, NLTK negation word list), one vote per person. **Deliverable: the good-vs-bad sentiment chart** (`04`).
2. ~~**Q2: Brand characteristics.**~~ **Archived 2026-12-02** (`notebooks/archive/05_q2_brand_characteristics.ipynb`); final project uses Q1, Q2 (thickness), Q3. What characteristics does r/Mattress associate with each brand? **Deliverable: a heatmap of where each brand lands on four characteristics shoppers compare: firm (vs soft), affordable (vs expensive), lasts (vs sags), eco / natural (vs smell, fiberglass)** (`05`), with chi2 distinctive words as support. Cooling left out (advertised by almost every brand; barely separated brands); pain relief left out (too rare).
3. **Q3: Astroturfing.** How much of each brand's discussion comes from promotional-looking accounts? **Deliverable: one rule (copy-paste OR promo content) and one chart** of each brand's share of talk from suspicious accounts, labeled with how many accounts. Whether Q1 changes without them is one sentence, not a second analysis.
4. **Q2 (new): Mattress thickness over time.** Have mattresses gotten thicker? Thickness in inches parsed from raw texts, 2016–2025, one vote per person per thickness per year. **Deliverable: 100% stacked bars of thickness bands by year** (`05_q2_mattress_thickness`).

Optional extras: complaint/regret topics (sagging, sleeping hot, off-gassing), whether upvotes track sentiment, online-only vs. retail brands.

### Q2 general approach (was part of Q1)
1. **Mentions:** brand matching from `03` (one text naming one brand = one mention).
2. **Texts that name exactly one brand**, so a comparison post's words aren't credited to the wrong brand.
3. **Four characteristics**, each with a + and − word list; per person, did they use + / − words for the brand (NLTK negation; store/model names like "Mattress Firm", "Luxury Firm" ignored); score = % + − % −, minus the average brand; cells with < 30 people are gray.
4. **`chi2`** distinctive words per brand as support (one document per person and brand, names removed).
5. Dropped: a hand-made word-group version (17 groups, lift heatmap; picking words by hand was hard to defend) and KMeans brand groups (TruncatedSVD + KMeans gave 3 stable groups, showroom / online / custom latex, but the user found them unconvincing).

### Dropped Q2: firmer / softer from the asker's profile (archived)
- **Features** (asker's post, word patterns): weight (21.6% of posts), sleep position (21.8%), budget (22.2%), pain (12.6%), sleeps hot (5.1%). Only these profile features, not the whole post text, so replies echoing the post don't leak in.
- **Target** (other people's replies within 90 days): firmer vs. softer, clear winner only (≥2 mentions and ≥2× the other). The type target (latex / hybrid / foam) was dropped: a quick test showed almost no signal (macro-F1 0.35 vs. 0.24 baseline).
- **Size:** 3,083 posts with a firmness target and ≥1 feature; 70.6% firmer, so the baseline is "always firmer". Judge by macro-F1.
- **Quick test:** weight is the strongest feature (heavier → firmer: 20% softer at 230 lb+ vs. 40% under 150 lb); stomach sleepers firmer (21%), side sleepers softer (35%).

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
- **Robustness:** recompute the Q1 associations without the high-suspicion accounts.
- **Test cases / leads** (from 03 review, 04 and 05):
  - Santivya: small brand, 2024 burst, comments that read like ad copy ("you might want to check out Santivya").
  - Puffy: odd distinctive phrases ("easily antagonizes", "robust foundation", "sink provides"), top pressure relief / support and lowest regret.
  - Logan & Cove: one account posted ~60 near-identical negative reviews (a repeat complainer, not a promoter; brand rep replies too).
  - Layla ("bots", "spam"), Endy ("referral code"), Douglas ("goodmorning.com"), Boring ("founders", "marketing"), Saatva (referral / cashback links).
- **Privacy:** report aggregates only, with hashed usernames, and never name individual accounts.

## Data

| Dataset | Source | Scope |
|---|---|---|
| Posts (all fields) | Arctic Shift | Full history, unfiltered |
| Comments (all fields) | Arctic Shift | Full history, unfiltered |
| Account info (age, karma, other subreddits) | Reddit API | Only candidate accounts for Q3 |
| Brand/model aliases | built from our own data (`ref/brand_review.csv`): candidates found by two text patterns, then reviewed by hand. No outside brand lists (review and retailer sites forbid copying, or block automated access) | 177 brands |

**Hosting (decided 2026-12-01): all datasets go in Google Drive, none on GitHub.** `data/raw/`, `data/clean/` and `data/processed/` are shared from a restricted Drive folder with the named instructors only (they hold Reddit text and usernames, including text later deleted by its authors; the clean comments file is 172 MB, over GitHub's 100 MB limit). GitHub holds the code, `ref/` and the notebooks with saved outputs; `data/raw/` and `data/clean/` stay git-ignored (`data/processed/` is already committed: Reddit IDs, brands and profile flags only, no text or usernames). Instructions: quick path = download `data/clean/` and run from the EDA on; full path = download `data/raw/` (or rebuild with `01_collect`) and run `02` → `03` → final.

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
  03_mentions_specs.ipynb   brand discovery + review, brand mentions, asker profile
  04_q1_brand_sentiment.ipynb        good-vs-bad sentiment per brand
  05_q2_mattress_thickness.ipynb     thickness mentions by year, 2016–2025 (reads data/raw)
  archive/05_q2_brand_characteristics.ipynb  archived Q2 (four characteristics heatmap + chi2), kept to pull back if needed
  archive/05_q2_profile_model.ipynb  dropped Q2 (firmer / softer model), kept for reference
  06_q3_astroturf.ipynb            suspicion score, Q1 robustness check
Final_Project_Fall2026.ipynb   assembled at the end for submission
```

`03` reads the clean tables from `data/clean/`; later notebooks read the previous stage's output from `data/processed/`. The heavy steps, the download and the API lookups, stay out of the final notebook and are linked from the reproduction instructions.

## Limitations to report
- **Deleted/removed counts are a lower bound.** They reflect status at the time the archive captured each item, and the archive saved 2020–2021 posts months later than 2023–2025 posts, so rates aren't comparable across years.
- **Scores were captured early.** Upvote scores and comment counts were recorded soon after posting, so they aren't final.
- **The data reflects Reddit users,** who are mostly from the US and skew toward people with problems.
- **Q3 has no ground truth.** False positives are expected: enthusiastic real owners can look like promoters.
- **Q1 sentiment is word counting, not reading,** and counts "returned" as negative, which weighs on brands with trial periods.
- **Q2 shows reputation, not product facts.** The four characteristics and their words are our choice (standard shopping criteria); small brands have too few people for some cells. Associations are pooled over 2020–2025, so brands that launched or changed models in that period are described as one.
- **Brand matching:** model names without their brand in the same text are skipped (loses some real mentions like "the Sapira"); store names (Costco) are not brands; brand names that are also everyday words (Purple, Bear) are counted without a context check.
