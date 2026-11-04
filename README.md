# Team 28: Syntactic and Emotional Fingerprints of Fake vs. Real News in the Indian Digital Ecosystem
**Project Proposal**
*October 12, 2026*

## 1 Project Title
**Team 28:** Syntactic and Emotional Fingerprints of Fake vs. Real News in the Indian Digital Ecosystem

## 2 The Main Hypothesis / Research Question
Our project investigates the fundamental differences in structural, emotional, and linguistic characteristics between verified real news and fake news (e.g., WhatsApp forwards and digital news) within the Indian digital ecosystem.

Our primary hypothesis is that fake news exhibits a statistically distinct linguistic and emotional fingerprint compared to real news. Specifically, we hypothesize that fake news features significantly lower lexical diversity, more homogeneous syntactic structures, and an elevated baseline of extreme negative emotional polarity designed to manufacture outrage and manipulate public opinion.

### 2.1 Source Papers, Blogs, and Podcasts
*   **Statistical Foundation:** *The Difference Between "Significant" and "Not Significant" is not Itself Statistically Significant* by Andrew Gelman & Hal Stern (The American Statistician).
*   **Contextual Foundation:** *IFND: A Benchmark Dataset for Fake News Detection in India* (Mendeley Data / ResearchGate).

### 2.2 Programming Languages and Tools
*   **Language:** Python 3.x
*   **Feature Extraction:** `nltk` (VADER for Sentiment Analysis), `textstat` (Readability and complexity metrics).
*   **Statistical Modeling & Testing:** `statsmodels` (for regression summaries), `scipy.stats` (for core hypothesis testing).

### 2.3 Datasets
*   **Indian Fake News Dataset (IFND):** 56,000+ verified real and fake news articles from the Indian ecosystem (2013-2021).
*   **FakeNewsIndia:** 4,800+ false news instances specific to India, scraped from AltNews and BoomLive.

### 2.4 Links to LLM Transcripts
*   [https://share.gemini.google/VOJgAf4Y2lm6](https://share.gemini.google/VOJgAf4Y2lm6)
*   [https://share.gemini.google/qyk9Jth7n4BB](https://share.gemini.google/qyk9Jth7n4BB)
*   [https://share.gemini.google/o63aB1QrijSA](https://share.gemini.google/o63aB1QrijSA)

## 3 Logistics

### 3.1 Spreadsheet
*   [Google Sheets Tracking Link](https://docs.google.com/spreadsheets/d/1Cp1lZVoXlT6B-XU6E0JbgPFzm1CEPkorbzi7KLAv1-w/edit)

### 3.2 Proposed Breakup of Work
Assuming a total time budget of ~72 hours (18 hours across 4 members), our work is structured into parallel, concurrent tracks to maximize efficiency:

*   **Phase 1 (Concurrent Data Setup):** Members 1 and 2 simultaneously handle dataset merging, regex text cleaning, and missing value handling, while Members 3 and 4 set up the automated feature extraction scripts and validation environments.
*   **Phase 2 (Parallelized Analysis):** The team splits into two concurrent analytical tracks: Members 1 and 3 execute diagnostic normality checks and core hypothesis testing, while Members 2 and 4 simultaneously run regression modeling and visualization pipelines.

**Working Modality:** Weekly syncs via GitHub to merge Jupyter Notebooks, utilizing Friday Help Sessions for troubleshooting.

## 4 Specific Help Needed from the Teaching Team
We will figure this out as we go along with the project.

# Checkpoint 1 Report
**CS215 Course Project**  
**Team 028**  

---

## Section 1: Meta Information
1.  **Title:** Debunking the recipe: What the grammar and emotion of Indian news reveals about misinformation
2.  **Group number:** 028
3.  **Mentor:** Yugesh
4.  **Group members:** Advay (25B0979), Pranav (25B1023), Riddhima (25B1068), Samhitha (25B1088)
5.  **Repository:** GitHub

---

## Section 2: Progress So Far

### 1. Descriptive statistics
We are working with the Indian Fake News Dataset (IFND), a public download from Kaggle. It is a CSV of headline-length claims from Indian outlets and fact-checkers, each labelled real or fake, so there were no access permissions to sort out. The numbers below are from our own runs on the file.

| Metric | Raw file | After cleaning |
| :--- | :--- | :--- |
| **Rows x columns** | 56,714 x 7 (id, Statement, Image, Web, Category, Date, Label) | 50,531 rows |
| **Real (TRUE) / Fake** | 37,800 (66.6%) / 18,914 (33.4%) | 33,308 (65.9%) / 17,223 (34.1%) |
| **Source outlets/categories** | 29 outlets / 9 categories | 29 outlets / 8 categories |
| **Missing values** | Only Date: 11,321 rows (20%), all fake | About 9,300 rows with no usable date |
| **Headline length** | Mean 13 words, median 12 (range 2 to 54) | Same |

The biggest categories are Violence, Government, COVID-19, Politics and Election, and almost all the headlines that have a date fall in 2018 to 2021. One thing worth knowing early: most fake headlines come from just a few fact-checking sites (one outlet alone supplies 11,321 of the 18,914).

### 2. Data cleaning steps completed (Advay)
*   **Encoding:** The CSV is not valid UTF-8 and crashes a normal read. We load it as `latin1` and repair three kinds of garbling (Mac-style quote marks like nationOs, UTF-8 text read the wrong way, and old Windows control characters), so apostrophes and dashes are consistent.
*   **Text tidy-up:** Collapsed stray spaces and line breaks, and stripped quotation marks that wrapped a whole headline (only when both ends had one).
*   **Labels:** TRUE becomes 0 (real) and Fake becomes 1 (fake).
*   **Duplicates:** 773 rows were the same headline listed under both labels, so we dropped every copy because we cannot tell which label is right. We then removed 3,342 repeat copies. We do this after the text repair, otherwise copies that only differ by broken characters slip through.
*   **Category typo:** "MISLEADIND" merged into "MISLEADING".
*   **Dates:** The Date column came in four formats (Oct-20, 12-Aug, 4-2021 and a few garbled ones). The numbers only ever run from 11 to 21, so they are years, not days. We turned them into numeric year and month columns, which gives 43,282 headlines with a usable month. The rest stay missing.
*   **Output:** One clean file, `ifnd_clean.csv`, with a row id that every other script reads.

### 3. Division and revision of responsibilities
In the proposal we planned two people on data setup and two on feature scripts. Once we looked at the data, cleaning turned out to be one sequential job and the feature scripts are independent of each other, so we switched to one person on cleaning and three on features.

| Member | Work |
| :--- | :--- |
| **Advay** | Cleaning pipeline (`file_read.py`) |
| **Riddhima** | Lexical features: word count, type-token ratio, hapax ratio, average and long-word share, digit count, question-word start |
| **Samhitha** | Emotion features: VADER polarity, Text Blob subjectivity, punctuation count, clickbait words, negations, direct-address words, colon/dash |
| **Pranav** | Stylometric features: uppercase ratio, letter frequency, vowel ratio, all-caps words, title-case ratio, quote count |

**Next (Phase 2):** Split four ways again: univariate comparisons; modelling and checks; plots and figures; and the robustness work, meaning headline length and source outlet, plus the final write-up.

### 4. Fine-grained problem statement
**Where we started:** fake headlines have lower lexical diversity, more uniform syntax and a more negative emotional tone than real ones. 

**Where we are now:** after getting into the data, we tightened this to a question we can actually measure: which countable features of an Indian news headline (vocabulary, emotional tone, punctuation and capitalisation) separate fake from real, how large are the differences, and which of them are still there once we account for headline length and the outlet that published it?

*   **"Homogeneous syntax" was too vague to test.** We replaced it with concrete style features (capitalisation, punctuation, word types).
*   **Type-token ratio drops mechanically as headlines get longer**, and fake headlines in this data are longer, so word count is a control from the start.
*   **Still open: how to measure the size of a difference.** We know that with 50,000+ rows almost everything will look "significant", so we want to report how big each difference is and not just a p-value. We have not yet decided which measure suits features that are skewed counts, such as punctuation.
*   **Still open: change over time.** The cleaned dates let us ask whether these patterns shift across 2018 to 2021, including the COVID period. Only headlines with a date can be used, and fake headlines are thinly dated, so we are not sure yet whether to look by month, by year, or not at all.

**Methods are not final.** Realistically we are not sure yet, and we would rather pick the method for each question than commit to one now. Our basic idea is a regression that uses all the features together to predict whether a headline is fake. What we have not decided is which kind of regression fits a yes/no outcome best, how to handle features that overlap (type-token ratio and hapax ratio are close to the same thing), and which tests to use for the one-feature-at-a-time comparisons. We expect to settle these during Phase 2 once all the features are merged and we can look at their distributions.

### 5. Updated tracking spreadsheet
*   [Link: Spreadsheet](https://docs.google.com/spreadsheets/) *(Assuming exact link is maintained elsewhere)*

### 6. Blockers and challenges
*   **Fake headlines mostly come from fact-checkers.** Only a handful of outlets publish both real and fake headlines, so some differences we find may reflect how those sites write rather than how fake news is written. We would value the teaching team's advice on how far to go in controlling for this, or whether reporting results with and without that adjustment is enough.
*   **Messy dates.** The formats look like a spreadsheet auto-converted them, 20% are missing, and the missing ones all belong to one outlet, so any trend over time is thinner for fake news than for real news.
*   **Full Article Content Missing.** We initially thought about analyzing the entire text of the article, but soon realized web scraping was not feasible as some links are dead and some sites do not allow a script to run.