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