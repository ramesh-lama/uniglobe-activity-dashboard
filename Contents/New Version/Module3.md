# Module 3 — Diagnostic Analytics
## Student Guide: Investigating Why Patterns and Differences Occur

### 1. The Problem

In Module 2, you used available data to describe rainfall, soil moisture, irrigation activities, and field conditions in your selected locality.

However, describing a pattern does not explain why it occurs.

For example:
- Some fields may have lower soil-moisture readings than others.
- Irrigation intervals may differ between farmers or locations.
- Some fields may experience longer delays in obtaining irrigation water.
- Irrigation activity may vary across crop stages or periods of rainfall.

These observations raise further questions. What factors may be associated with the differences? Do the available data support an explanation? What additional evidence is needed?

**Challenge question**

> Why do irrigation conditions and observed field conditions differ across farms, fields, locations, or periods in the selected locality?

Investigate this question using evidence. Do not assume that a factor is a cause simply because it occurs alongside an observed pattern.

---

### 2. Module Goal

Use comparisons, group analysis, association analysis, and structured root-cause investigation to examine possible explanations for patterns identified in Module 2.

Diagnostic analytics asks:

**“Why might this be happening, and what evidence supports that explanation?”**

It goes beyond describing what happened, but it does not automatically establish cause and effect.

### 3. Learning Outcomes

By the end of this module, you should be able to:

1. Select important patterns or differences from the Module 2 findings.
2. Formulate diagnostic questions that can be investigated with available evidence.
3. Compare fields, farmers, locations, crop stages, or time periods appropriately.
4. Examine relationships or associations between relevant variables.
5. Use structured methods such as Five Whys or a Fishbone diagram to organize possible contributing factors.
6. Distinguish evidence-supported findings from assumptions and hypotheses.
7. Identify alternative explanations, limitations, and missing evidence.
8. Communicate a careful diagnostic interpretation without claiming unsupported causation.

---

### 4. Your Investigation Journey

Follow the same problem-based learning approach:

**Encounter → Understand → Investigate and Analyze → Generalize and Communicate**

#### Step 1 — Encounter: Identify What Needs Explanation

Revisit your Module 2 `Descriptive_Findings.md` and `Descriptive_Analytics_Report.md`.

Select two or three important patterns, differences, or unusual observations that deserve further investigation.

Examples:
- Why do some fields have lower recorded soil moisture than others?
- Why are irrigation intervals longer in some locations?
- Why do irrigation records differ between farms?
- Does the pattern look different during periods with less rainfall?

**Your task:** Write down the observation and explain why it is worth investigating. Do not write a cause yet.

#### Step 2 — Understand: Formulate Diagnostic Questions

Turn each selected observation into a question that can be examined.

For each question, identify:
- The outcome or condition you want to understand.
- The groups, locations, or periods you may compare.
- The factors that may be relevant.
- The data or other evidence available.
- The evidence that is missing.

Example:

| Observation | Diagnostic question |
|---|---|
| Irrigation intervals differ between farms. | Are irrigation intervals associated with water-source type, pump availability, or location? |
| Soil-moisture readings differ between fields. | Do the differences correspond with soil type, rainfall, crop stage, or irrigation history? |

A possible factor is not yet an established explanation.

#### Step 3 — Investigate and Analyze

Choose methods that match your question and the quality of your evidence.

**A. Comparative analysis**

Compare relevant groups, such as:
- Fields or farms.
- Locations or water-user groups.
- Different irrigation sources.
- Crop growth stages.
- Periods with different rainfall conditions.

Use suitable summaries such as counts, percentages, medians, means, ranges, or charts. Report group sizes and units. Check whether the groups are genuinely comparable.

**B. Stratified analysis**

Separate the data into meaningful subgroups before comparing them.

For example:
- Compare irrigation intervals by water-source type.
- Compare soil-moisture readings within the same crop stage.
- Compare fields within similar rainfall periods.

Stratification can reveal differences hidden by an overall average. Avoid creating very small groups that cannot support a meaningful comparison.

**C. Association analysis**

Examine whether two variables tend to vary together.

Possible examples:
- Rainfall and soil-moisture readings.
- Irrigation interval and soil-moisture readings.
- Distance to a water source and irrigation delay.
- Pump availability and reported waiting time.

Depending on the data, use scatter plots, cross-tabulations, or an appropriate correlation measure.

Remember:
- Association does not prove causation.
- A relationship may be influenced by another factor.
- A weak or absent relationship in a small dataset does not prove that no relationship exists.
- Correlation is not meaningful for every pair of variables; consider variable types and data quality.

**D. Root-cause investigation**

Use a structured method to organize possible contributing factors.

- **Five Whys:** repeatedly ask why an observed problem may occur. Treat each answer as a hypothesis until supported by evidence.
- **Fishbone diagram:** organize possible factors into categories. For this project, categories might include water availability, infrastructure, cost, labor, weather, field conditions, coordination, and information.

These methods help structure investigation. They do not prove that the listed factors caused the problem.

#### Step 4 — Generalize and Communicate

Bring the evidence together.

For each diagnostic question, report:
- What comparison or analysis you performed.
- What you observed.
- Which possible factors are supported by evidence.
- Which explanations remain hypotheses.
- What alternative explanations may exist.
- What limitations affect your interpretation.
- What additional data or field investigation would strengthen the conclusion.

End with a short diagnostic summary. State clearly what you can explain and what remains uncertain.

---

### 5. Suggested Diagnostic Questions

Select questions relevant to your locality and available evidence. You do not need to answer all of them.

**Irrigation access and delays**
- Do irrigation delays differ by water source or location?
- Are longer waiting times associated with limited pump availability?
- Do reported irrigation costs differ between water sources?
- Are irrigation intervals different among groups of farmers?

**Rainfall, soil moisture, and irrigation**
- Are soil-moisture differences associated with rainfall differences?
- Do fields with different irrigation histories show different soil-moisture patterns?
- Does the relationship appear different across crop stages?

**Field and farm conditions**
- Are observed differences associated with soil type, field location, or water access?
- Do similar fields show similar patterns?
- Could differences in measurement methods or missing records explain some of the observed variation?

**Farmer practices and coordination**
- Do irrigation practices differ among farmers or water-user groups?
- Are reported delays associated with scheduling, labor availability, or coordination?
- What evidence would be needed to distinguish these explanations?

---

### 6. Required Project Artifacts

Create the following Markdown files in your group's repository. Keep each file focused and link to supporting tables, charts, or datasets where appropriate.

```text
M3_Diagnostic_Analytics/
├── Diagnostic_Problem.md
├── Diagnostic_Questions.md
├── Selected_Descriptive_Findings.md
├── Comparative_Analysis.md
├── Association_Analysis.md
├── Root_Cause_Analysis.md
├── Diagnostic_Findings.md
├── Diagnostic_Analytics_Report.md
└── References.md
```

**What each file should contain**

| File | Expected content |
|---|---|
| `Diagnostic_Problem.md` | The selected Module 2 observation and why it needs explanation. |
| `Diagnostic_Questions.md` | Clear, answerable questions and the evidence needed for each. |
| `Selected_Descriptive_Findings.md` | The verified Module 2 findings used as the starting point. |
| `Comparative_Analysis.md` | Group comparisons, stratification, tables/charts, and interpretation. |
| `Association_Analysis.md` | Relationships examined, methods used, results, and limitations. |
| `Root_Cause_Analysis.md` | Five Whys or Fishbone analysis, with evidence status for each proposed factor. |
| `Diagnostic_Findings.md` | Consolidated findings, supported explanations, hypotheses, alternatives, and gaps. |
| `Diagnostic_Analytics_Report.md` | A concise report answering the diagnostic questions and explaining limitations. |
| `References.md` | Sources, datasets, field interviews, and other evidence with dates and links where available. |

You may include notebooks, scripts, spreadsheets, diagrams, or other supporting materials. However, code or charts alone are not the deliverable. Explain what the evidence means in Markdown.

---

### 7. Evidence: Finding, Hypothesis, or Unsupported Claim?

Use these distinctions in your report.

| Type | Meaning | Example |
|---|---|---|
| Observation | A pattern directly shown by the data. | Recorded irrigation intervals differ between two groups. |
| Association | Two measured variables vary together in the available data. | Longer recorded intervals tend to occur with lower soil-moisture readings. |
| Hypothesis | A possible explanation that needs further evidence. | Limited pump availability may contribute to longer intervals. |
| Supported explanation | An explanation backed by relevant, sufficiently strong evidence. | Records and farmer interviews both indicate that pump breakdowns contributed to delays during the documented period. |
| Unsupported causal claim | A cause is asserted without adequate evidence. | Low soil moisture was caused by pump shortages, based only on a correlation. |

A farmer interview is valuable evidence, but record who was interviewed, when, and in what context. Do not treat one person's experience as proof that the same condition applies to every farmer.

---

### 8. Advanced Diagnostic Analytics Challenge

After completing the core activities, choose **two or three** challenges that suit your data and skills. Do not attempt every challenge merely to make the report more technical.

1. **Group differences and uncertainty**
   - Compare groups using suitable summaries and visualizations.
   - Where appropriate, explore confidence intervals or a suitable statistical test.
   - Explain sample size, assumptions, and practical significance. A statistically significant difference is not automatically an important agricultural difference.

2. **Correlation analysis**
   - Examine an appropriate relationship, such as rainfall and soil moisture.
   - Choose Pearson or Spearman correlation only when appropriate for the variables and data.
   - Visualize the relationship and discuss outliers, sample size, and possible confounding factors.

3. **Cross-tabulation and categorical relationships**
   - Explore variables such as water-source type, reported delay category, or irrigation access.
   - Present counts and row or column percentages.
   - Do not interpret percentages without showing the underlying group sizes.

4. **Confounding and alternative explanations**
   - Identify another variable that may influence an observed relationship.
   - Compare results across relevant subgroups where data allow.
   - Explain how the interpretation changes, or why the available data cannot resolve the issue.

5. **Evidence triangulation**
   - Compare quantitative records with interviews, field observations, or published local studies.
   - Identify where evidence agrees, differs, or leaves uncertainty.
   - Keep the source and date of each piece of evidence visible.

6. **Diagnostic prioritization**
   - Rank possible contributing factors by evidence strength, relevance, and the need for further investigation.
   - Explain the criteria used. Do not present a subjective ranking as a measured result.

---

### 9. Important Rules

- Start from verified Module 2 findings, not from an assumed explanation.
- Do not invent data or present practice data as real observations.
- Do not confuse association with causation.
- Do not label every factor in a Fishbone diagram as a proven cause.
- Show sample sizes, units, sources, time periods, and relevant limitations.
- Do not remove unusual observations without investigating them.
- Do not generalize from a small or unrepresentative sample to all farmers in the locality.
- If evidence is insufficient, state what is unknown and what evidence is needed.

---

### 10. Starter Learning Resources

Use these resources to understand the methods. Select methods based on your actual questions and data.

**Statistics and exploratory analysis**
- NIST/SEMATECH e-Handbook of Statistical Methods — Exploratory Data Analysis: https://www.itl.nist.gov/div898/handbook/eda/eda.htm
- OpenStax, *Introductory Statistics*: https://openstax.org/details/books/introductory-statistics
- Penn State, STAT 200: https://online.stat.psu.edu/stat200/

**Correlation and interpretation**
- Penn State, STAT 200 — Correlation and regression topics: https://online.stat.psu.edu/stat200/
- NIST/SEMATECH e-Handbook — Regression and correlation: https://www.itl.nist.gov/div898/handbook/

**Agricultural and Nepal context**
- Urfels et al. (2020), “Drivers of groundwater utilization in water-limited rice production systems in Nepal”: https://pmc.ncbi.nlm.nih.gov/articles/PMC7077347/
- Integrated assessment of irrigation and agriculture management challenges in Nepal (2024): https://pmc.ncbi.nlm.nih.gov/articles/PMC11064071/
- Department of Hydrology and Meteorology, Nepal: https://www.dhm.gov.np/
- Ministry of Agriculture and Livestock Development, Nepal: https://moald.gov.np/
- FAO AQUASTAT: https://www.fao.org/aquastat/

When using a source, record its location, period, methods, units, and limitations. A published study can provide context, but it does not automatically establish what is happening in your selected locality.

---

### 11. Module Completion Criteria

Your group is ready to move to Module 4 when it can:

- [ ] Select important, verified observations from Module 2.
- [ ] Formulate clear diagnostic questions.
- [ ] Compare relevant groups or conditions appropriately.
- [ ] Examine at least one relevant association, if suitable data are available.
- [ ] Use a structured method to organize possible contributing factors.
- [ ] Separate observations, associations, hypotheses, and supported explanations.
- [ ] Discuss alternative explanations and evidence limitations.
- [ ] Produce traceable Markdown artifacts and a clear diagnostic report.

If the available evidence cannot answer a question, document the gap rather than forcing a conclusion.

---

### 12. Connection to Module 4 — Predictive Analytics

Module 2 asked:

**What is happening?**

Module 3 asks:

**Why might it be happening?**

Module 4 will ask:

**What is likely to happen next, or what future condition can be estimated?**

The diagnostic findings may help identify useful variables and questions for prediction. However, a factor should not be used as a predictive feature merely because it appears in a diagnostic analysis. Its availability, quality, timing, and predictive value must be evaluated separately.

**PBL principle:** Encounter the pattern → Understand the question → Investigate possible explanations → Generalize and communicate what the evidence supports.
