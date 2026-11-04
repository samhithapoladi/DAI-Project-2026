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