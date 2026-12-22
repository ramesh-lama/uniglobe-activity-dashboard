# Module 2: Descriptive Analytics — Understanding What Is Happening

## 1. The Problem: Farmers Need to Understand Their Field Conditions

In Module 1, you investigated rice farming and the irrigation challenge in your selected Terai locality. You explored how farmers make irrigation decisions and what may cause delays when monsoon rainfall is insufficient.

Farmers may have rainfall records, soil-moisture readings, irrigation records, and information about their fields. However, these records may be scattered, difficult to interpret, or insufficiently summarized.

Without a clear picture of what has happened, it is difficult to understand the water situation in the fields.

**Your challenge:**

How can we use available agricultural data to describe rainfall, soil moisture, irrigation activities, and field conditions in our selected locality?

Do not assume that all data is available or complete. First identify what information exists, where it came from, and what it can tell you.

## 2. Your Goal

Learn to use data and descriptive statistics to explain what is happening in the rice-farming system.

By the end of this module, you should be able to:

- Identify data needed to investigate the irrigation problem.
- Organize agricultural observations in a clear, structured format.
- Check data for missing, inconsistent, or unusual values.
- Calculate counts, totals, averages, medians, minimums, maximums, ranges, and percentages.
- Summarize rainfall, soil moisture, and irrigation records.
- Compare fields and time periods using appropriate summaries.
- Present patterns and findings using tables and charts.
- Explain what the data shows, what it does not show, and where evidence is missing.

**This module focuses on understanding data, not explaining causes or predicting the future. Do not make causal claims or build prediction models at this stage.**

## 3. Your Investigation Journey

Follow these four steps.

### Step 1 — Encounter: What do we need to know?

Return to the irrigation problem identified in Module 1.

Think about:

- How much rainfall has been recorded?
- What soil-moisture readings are available?
- When and how often have fields been irrigated?
- Do records cover the fields and periods we want to understand?
- What information would help describe the water conditions?

**Output:** A short list of questions that can be answered using available data.

### Step 2 — Understand: Explore the available data

Find out what data is available and how it was collected.

Investigate:

- Which datasets or records are available?
- What does each row and column represent?
- Which fields, locations, and dates are covered?
- What units are used (for example, rainfall in millimetres or soil moisture in percent)?
- Are observations missing, duplicated, inconsistent, or unusual?
- What are the limitations of the data?

Use CSV files for structured numerical records where possible. Keep the source and meaning of each dataset documented.

**Output:** An organized data inventory and a basic data-quality review.

### Step 3 — Analyze: Describe what the data shows

Use suitable descriptive statistics, tables, and charts to investigate your questions.

For example:

- Calculate total and average rainfall over a selected period.
- Find the minimum, maximum, and average soil-moisture readings.
- Count irrigation events and summarize irrigation duration or recorded water use.
- Compare measurements between fields or time periods.
- Examine how measurements change over time.
- Identify missing records and observations that need checking.

Choose a summary that matches the question. For example, a total may describe accumulated rainfall, while an average may summarize typical readings.

**Output:** Evidence-based tables, charts, and descriptive findings.

### Step 4 — Generalize and Communicate: What can we conclude?

Review your findings and explain them clearly.

- What patterns are visible in the available data?
- Which fields or periods differ?
- What observations are important to the irrigation problem?
- Are the patterns consistent across all fields, or only some?
- What cannot be concluded from these data?
- What additional information would be needed for further investigation?

**Output:** A concise descriptive analytics report for the selected locality.

## 4. Questions to Guide Your Analysis

Use these questions as starting points. Select those that can be answered with the data you actually have.

| Area | Questions |
|---|---|
| Rainfall | How much rainfall was recorded? What were the daily or weekly totals? Which periods had the least rainfall? |
| Soil moisture | What were the average, minimum, and maximum readings? How did readings change over time? |
| Irrigation | How many irrigation events were recorded? What was the interval between events? What duration or water quantity was recorded? |
| Field comparison | How did rainfall, soil moisture, or irrigation records differ between fields? |
| Data quality | Which dates or fields have missing records? Are there duplicate or unusual readings? |
| Crop stage | What water-related observations are available for different rice growth stages? |

**Important:** A low soil-moisture reading or a long interval between irrigation events is an observation. By itself, it does not prove why the condition occurred or establish exactly when irrigation is required.

## 5. Your Required Project Files

Create these files in your group's GitHub repository. Complete them progressively as you investigate.

| File | What should it explain? |
|---|---|
| `Data_Inventory.md` | What datasets are available, where they came from, and what they contain. |
| `Data_Quality.md` | Missing, duplicate, inconsistent, unusual values, and data limitations. |
| `Descriptive_Statistics.md` | The statistical summaries and calculations used to answer your questions. |
| `Data_Visualizations.md` | The charts or tables created and what each one shows. |
| `Descriptive_Findings.md` | The main patterns and evidence-based observations. |
| `Descriptive_Analytics_Report.md` | A concise report answering the investigation questions and explaining limitations. |

Keep the original datasets in a `data/` folder. For example:

```text
data/
├── rainfall.csv
├── soil_moisture.csv
├── irrigation_records.csv
└── field_information.csv
```

Use only files that are relevant and available. Do not create fictional records to fill data gaps. If you use sample data for practice, label it clearly as sample data.

**Do not try to complete all files at once.** Build them as you move through the investigation steps.

## 6. What You Should Learn About Descriptive Statistics

You will use statistical summaries to answer practical agricultural questions.

| Measure | Example use in the irrigation problem |
|---|---|
| Count | How many rainfall or soil-moisture observations are available? |
| Sum / Total | How much rainfall was recorded during a period? |
| Mean | What was the average soil-moisture reading? |
| Median | What was the middle soil-moisture reading? |
| Minimum and maximum | What were the lowest and highest recorded values? |
| Range | How much did the recorded values vary? |
| Percentage | What proportion of records were below a defined threshold? |
| Frequency | How often were irrigation events recorded? |

Select measures according to the question and the type of data. Always state the period, field, units, and number of observations behind a result.

## 7. Starter Learning Resources

Use these resources to learn the basic ideas. Your analysis must still be grounded in the agricultural data available for your selected locality.

1. [OpenStax — Introductory Statistics](https://openstax.org/details/books/introductory-statistics) — descriptive statistics and data summaries.
2. [NIST/SEMATECH e-Handbook of Statistical Methods](https://www.itl.nist.gov/div898/handbook/) — statistical methods and data exploration.
3. [FAO — Crop Evapotranspiration, Irrigation and Drainage Paper 56](https://www.fao.org/4/X0490E/X0490E00.htm) — agricultural context for crop water requirements.
4. [Pandas documentation](https://pandas.pydata.org/docs/) — working with tabular data in CSV format.

## 8. When Have You Completed This Module?

Your group has completed this module when it can:

- Explain what agricultural data is available and its limitations.
- Show how the data was checked and summarized.
- Use appropriate descriptive statistics to answer investigation questions.
- Present clear tables or charts.
- Describe important patterns without claiming to know their causes.
- Identify what additional data or investigation may be needed.

> **Remember the learning philosophy**
>
> Encounter the question → Understand the data → Analyze the evidence → Generalize and communicate.
>
> You are not expected to know what the data will show before you analyze it. Let the available evidence guide your findings.

**The next step:** Your descriptive findings will provide the starting point for Module 3 — Diagnostic Analytics, where you will investigate possible reasons behind the patterns you observed.
