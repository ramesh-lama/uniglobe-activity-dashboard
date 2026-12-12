# Module 2 — Descriptive Analytics
## The Irrigation Mystery: What Is Really Happening to Rice Farmers in Nepal's Terai?

## From understanding agriculture to measuring an agricultural problem

In the previous module, you explored how an agricultural system works.

You investigated the crop, farmers, soil, water, weather, irrigation practices, resources, and the people involved. You began to understand the agricultural situation and how its different parts connect.

But understanding how a system works does not automatically tell us **how big a problem is, how often it happens, how long it lasts, or how much it differs from one place to another.**

For example, we may understand that farmers sometimes struggle to get irrigation water. But important questions remain:

- How many farmers experience a delay?
- How long do they wait?
- Is the delay similar across locations?
- Are some farmers or districts affected more than others?
- How much variation is hidden behind an average?

These are questions about **measurement and evidence**.

Agricultural understanding helps us describe the system and its context. Descriptive analytics helps us examine the available evidence in numbers: counts, percentages, averages, variation, distributions, and comparisons.

The two are connected. We need to understand what is being measured before we can interpret the numbers correctly.

### Your mission

Imagine that an agriculture planning team asks your group for help:

> **“We understand that irrigation delays can happen. But how common are they, how long do farmers wait, and do the experiences differ across districts? Show us what the evidence tells us.”**

You are the investigation team. Your job is not to guess the causes or propose solutions yet. First, find out what the available evidence shows—and what it cannot tell us.

By the end, you will turn research evidence into a small, clear **Agricultural Evidence Report** that another person—or a future AI system—can understand and reuse.

---

## The case file

Your starting point is this research paper:

**Urfels, A., McDonald, A. J., Krupnik, T. J., & van Oel, P. R. (2020). _Drivers of groundwater utilization in water-limited rice production systems in Nepal._ Water International, 45(1), 39–59.**

- [Open the research paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC7077347/)
- [DOI](https://doi.org/10.1080/02508060.2019.1708172)

The study examines rice irrigation in **Banke, Rupandehi, and Kailali**. It discusses farmers' irrigation decisions, soil and crop cues, groundwater, pumps, tubewells, queues, electricity, maintenance, and financial constraints.

Here are three clues from the paper. Verify each one before using it:

- The reported proportion of farmers waiting for large soil cracks was **47% in Banke, 68% in Rupandehi, and 71% in Kailali**.
- The paper reports an average delay of roughly **one week after a farmer decides to irrigate**.
- The paper also discusses the time between the last rainfall and irrigation. **That is a different measure.**

These are findings reported by the researchers—not data collected by your group. Always check the paper for the exact definition, sample, period, and source figure or table.

---

# Six investigation challenges

Work through the challenges in order. Each one begins with a question. Discuss what you think might be happening, then use the evidence to check your ideas.

## Challenge 1 — What is the irrigation problem?

**Curiosity question:** If a farmer decides that the rice field needs water, does that mean water is available immediately?

The planning team has heard about irrigation delays but does not understand the situation studied by the researchers.

**Your challenge**
1. Read the paper's abstract, study area, methods, and conclusion.
2. Find out where the study took place, what rice-irrigation situation it examined, and what evidence the researchers collected.
3. Identify what the paper tells us—and what it does not tell us.

**Create:** `Case_Context.md`

Keep it to one page. Explain the problem, study locations, period, and main topics.

## Challenge 2 — Can we trust and understand these numbers?

**Curiosity question:** Is “7 days” enough information to understand an irrigation delay?

A number without a definition can be misleading. Seven days from when? For whom? In which location and period?

**Your challenge**
1. Find five to ten useful facts, values, or findings in the paper.
2. For each one, record what it measures, its unit, location, period, sample or denominator (if given), and where it appears in the paper.
3. Identify whether it is an individual observation, a published summary, or a qualitative finding.
4. Note missing information and any limits to comparison.

**Create:**
- `Evidence_Table.csv` — one row per verified finding.
- `Data_Dictionary.md` — short definitions of the fields and measures.
- `Evidence_Check.md` — what is clear, unclear, or unavailable.

Do not invent farmer-level records from published percentages or averages.

## Challenge 3 — What does a “typical” delay hide?

**Curiosity question:** If the average delay is about a week, does every farmer wait about a week?

A single average may hide very different experiences. The planning team wants to know what “typical” means and how much farmers' experiences vary.

**Your challenge**
1. Verify exactly what the reported delay measures.
2. Check whether the paper provides individual delay observations or only a summary.
3. If suitable observations are available, calculate and compare mean, median, range, quartiles, IQR, and standard deviation.
4. If only a published average is available, explain what it tells us and what it cannot tell us.
5. If you need more observations to practise, use a separate **simulated practice CSV** and label it clearly.

**Create:** `Delay_Analysis.md` and, where appropriate, a chart.

**Think about:** Would the mean and median tell the same story? What would a very long delay do to the average?

## Challenge 4 — Why do the districts look different?

**Curiosity question:** Banke is reported at 47%, Rupandehi at 68%, and Kailali at 71% for waiting for large soil cracks. What does that difference actually mean?

The planning team wants a fair comparison—not just a league table.

**Your challenge**
1. Verify what the three percentages measure and find their source in the paper.
2. Put them in a small table and create a bar chart.
3. Calculate the percentage-point differences.
4. Compare other district findings only when definitions and evidence allow.
5. State what the comparison shows. Do not claim that a difference proves its cause.

**Create:** `District_Comparison.md` and one clear chart.

**Think about:** Are the sample sizes known? Are the districts being compared in the same way?

## Challenge 5 — What changed over time?

**Curiosity question:** Can two points in time prove that something changed steadily every year?

The paper describes historical changes in groundwater and surface-water irrigation.

**Your challenge**
1. Find the time-based values and record the measure, unit, start and end years, and geographic scope.
2. Enter verified values in a CSV.
3. Calculate absolute or percentage change only when the values are comparable.
4. Decide whether the evidence shows a trend or only a difference between two time points.

**Create:** `Time_Change.md`, a source-based CSV, and a chart if the data supports one.

Do not invent missing years or intermediate values.

## Challenge 6 — Can you brief the planning team?

**Curiosity question:** If the planning team has only two minutes, what should it understand about irrigation in these study areas?

Bring your strongest evidence together.

**Your challenge**
1. Select three to five important findings from your investigation.
2. Present them in a short dashboard or one-page visual report.
3. For every finding, show its meaning, value, unit, location, period, and source.
4. Include one important limitation or unanswered question.
5. Ask another group to review your report: could they misunderstand any number?

**Create:**
- `Findings.md`
- `Dashboard/dashboard.html` (or an agreed one-page visual report)
- `Knowledge_Base/README.md` with links to your verified findings.

Your final report must distinguish source-reported findings from calculations and simulated practice.

---

## Your statistics toolbox

You do not need to calculate every statistic in every challenge. Choose a method that answers the question and that your data can support.

| What you want to understand | Skills and methods |
|---|---|
| How often does something happen? | Counts, frequencies, proportions, percentages, contingency tables |
| What is typical? | Mean, median, mode; weighted or trimmed mean when justified |
| How different are the observations? | Minimum, maximum, range, quartiles, percentiles, IQR, variance, standard deviation, CV, MAD |
| What does the distribution look like? | Histogram, box plot, skewness; kurtosis, modality, and long tails when enough data exist |
| Are two things associated? | Crosstabs, scatter plots, covariance, Pearson, Spearman, Kendall; association is not causation |
| Are the data suitable? | Missing values, duplicates, cardinality, class imbalance, outlier checks using IQR fences or z-scores |
| How can we compare or summarise groups? | Group-by summaries, pivot tables, bar charts, heatmaps |
| How does something change over time? | Time grouping, absolute and percentage change, rolling averages when frequent time-series data exist |
| How certain is the estimate? | Sample-size awareness, standard error, confidence intervals, bootstrap estimates when the data and sampling design support them |
| How can we show the evidence? | Bar chart, histogram, box plot, violin plot, ECDF, scatter plot, heatmap |

**Important:** The research paper may provide summary values rather than raw observations. You cannot calculate a median, standard deviation, correlation, or confidence interval from a published average alone. If you use simulated data to practise a method, label it **SIMULATED — NOT REAL FARMER DATA** and keep it separate from the research evidence.

---

## Keep your work simple

Use two file types:

- **CSV:** the verified values you will inspect, calculate, and visualise.
- **Markdown:** the problem, definitions, methods, findings, sources, and limitations.

A small, useful repository is better than many empty files:

```text
Module2/
├── README.md
├── Case_Context.md
├── Evidence_Table.csv
├── Data_Dictionary.md
├── Evidence_Check.md
├── Delay_Analysis.md
├── District_Comparison.md
├── Time_Change.md
├── Findings.md
├── References.md
├── Dashboard/
│   └── dashboard.html
└── Knowledge_Base/
    └── README.md
```

Add a separate `practice_data.csv` only if you need simulated data to practise a method that the research paper cannot support.

---

## The finish line

Your group is ready for the next module when it can answer:

1. What does the evidence tell us about rice irrigation in these study areas?
2. What differences can we see between the districts?
3. How reliable are these comparisons?
4. What do we still not know?

### The rule to remember

**Describe what the evidence shows before trying to explain why it happens.**

Module 3 — Diagnostic Analytics — will investigate the next question:

**Why might these patterns and differences exist?**

---

## Need help?

- [Urfels et al. (2020) — Research paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC7077347/)
- [NIST/SEMATECH — Exploratory Data Analysis](https://www.itl.nist.gov/div898/handbook/eda/eda.htm)
- [OpenStax — Introductory Statistics](https://openstax.org/details/books/introductory-statistics)
- [Penn State — Elementary Statistics](https://online.stat.psu.edu/stat200/)
