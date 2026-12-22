# Module 4 — Predictive Analytics
## Student Guide: Learn Relationships from Data and Use Them to Make Predictions

### 1. The Problem

In Module 2, you used data to describe what was happening in the selected agricultural locality.

In Module 3, you investigated differences and relationships in the data to understand why some conditions may occur.

Now we take the next step.

Farmers and agricultural support workers may want to estimate what could happen next. For example:

- What might the soil-moisture level be tomorrow?
- Could soil moisture fall below a selected level in the next three days?
- How much irrigation water might a field need?
- Is an irrigation delay likely?

To make an estimate, we first need to learn from existing data. We look for relationships between information we already have and an outcome we want to estimate. We then build a model that represents the relationship and check whether it works on data it has not seen before.

**Challenge question**

> Can we learn useful relationships from existing agricultural data and use them to estimate an unknown or future condition in the selected locality?

Not every dataset is suitable for prediction. If the data are insufficient or unreliable, explain what is missing instead of forcing a model.

---

### 2. Module Goal

Learn how to use existing data to build, test, and use a simple predictive model for an agricultural question.

**Predictive analytics means learning relationships from existing data and using those learned relationships to estimate unknown or future outcomes.**

A prediction is an estimate. It is not a guaranteed fact.

### 3. Learning Outcomes

By the end of this module, you should be able to:

1. Identify a practical agricultural question that needs an estimate.
2. Identify the information (input variables) and the outcome (target) in a dataset.
3. Explore how input variables relate to the target.
4. Build a simple model that represents a relationship in the data.
5. Use the model to estimate an unknown or future outcome.
6. Compare model estimates with actual values and measure prediction errors.
7. Test the model using data that were not used to build it.
8. Explain when a prediction may be unreliable and what additional data may be needed.

---

### 4. Your Learning Journey

Follow this progression:

**Start with Data → Explore Relationships → Build a Model → Test the Model → Make Predictions → Explain the Results**

#### Step 1 — Start with Data: What Do We Have?

Revisit the data and findings from Modules 1, 2, and 3.

Possible agricultural data include:
- Rainfall measurements.
- Soil-moisture readings.
- Irrigation records.
- Crop growth stage.
- Field and soil information.
- Weather observations.
- Historical irrigation delays.

For example, imagine that a group has collected rainfall and soil-moisture measurements from a rice field.

| Rainfall (mm) | Soil moisture (%) |
|---:|---:|
| 10 | 18 |
| 20 | 23 |
| 30 | 29 |
| 40 | 34 |
| 50 | 40 |

These values are illustrative examples for learning. They are not real measurements from a particular locality.

**Your task:**
- Identify the available variables.
- Identify which variable you want to estimate.
- Check the units, dates, sources, and number of observations.
- Check for missing or unreliable records.

#### Step 2 — Explore Relationships: What Is Connected?

Look at how the variables change together.

In the example above, higher rainfall values are generally associated with higher soil-moisture values.

Ask:
- When rainfall increases, does soil moisture also tend to increase?
- Is the relationship strong, weak, or unclear?
- Do all observations follow the same pattern?
- Could other factors also affect soil moisture?

Use a table, scatter plot, or other suitable visualization to explore the relationship.

At this stage, you are learning from existing observations. You are not yet making a future prediction.

**Important:** A relationship does not automatically mean that one variable causes the other. Soil type, irrigation, evaporation, crop stage, and other conditions may also affect soil moisture.

#### Step 3 — Build a Model: Represent the Relationship

A model is a mathematical representation of a relationship found in the data.

For example, a simple linear regression model represents a relationship using a straight line:

\[
y = a + bx
\]

Where:

- \(x\) is the input variable, such as rainfall.
- \(y\) is the outcome, such as soil moisture.
- \(a\) is the intercept.
- \(b\) is the slope.

The model uses existing observations to estimate the line that best represents the relationship.

Students should understand:
- The input variable is also called an independent variable or feature.
- The outcome being estimated is called the dependent variable or target.
- The model's estimates will not usually match every observed value exactly.
- A useful model should make reasonably accurate estimates on data it did not use during model building.

Start with a simple model. Do not begin by choosing the most complicated algorithm.

#### Step 4 — Test the Model: How Good Is It?

A model may fit the data used to build it but perform poorly on new data.

To check its usefulness:
1. Keep some observations separate from model building.
2. Build the model using the training data.
3. Use the model to estimate outcomes for the held-out test data.
4. Compare estimated values with actual values.
5. Calculate and interpret the prediction errors.

For data collected over time, use earlier observations for training and later observations for testing. Do not randomly mix future records into the training data.

**Simple example**

| Actual soil moisture (%) | Model estimate (%) | Error (%) |
|---:|---:|---:|
| 32 | 30 | 2 |
| 35 | 37 | 2 |
| 39 | 36 | 3 |

These are illustrative values. They show that a model's estimate can differ from the actual measurement.

A simple error measure is Mean Absolute Error (MAE): the average size of the prediction errors, without considering whether the estimates are too high or too low.

Also compare the model with a simple baseline, such as using the latest available soil-moisture value as the next estimate. A more complex model is useful only if it improves meaningfully on a reasonable baseline.

#### Step 5 — Make Predictions: Estimate an Unknown or Future Outcome

After checking the model, use it with new input information.

For example:

- The model learned a relationship between rainfall and soil moisture from historical data.
- A new rainfall value becomes available.
- The model uses that input to estimate soil moisture.

The new input might be:
- A newly observed value, when estimating an unknown outcome.
- A weather forecast, when estimating a future outcome.

This distinction matters. A future prediction is only practical if the required input information will be available at the time the prediction is made.

**Your task:** Use your tested model to make an estimate. State the input values, prediction time or horizon, estimated outcome, and limitations.

#### Step 6 — Explain the Results: Can We Trust the Estimate?

Discuss:
- What did the model estimate?
- How accurate was it on the test data?
- When did it make larger errors?
- Does it work equally well across fields or crop stages?
- Are the new input values within the range of the data used to build the model?
- What important information is missing?
- When should a farmer or agricultural worker avoid relying on the estimate?

A model is not automatically reliable just because it produces a number.

---

### 5. Two Main Types of Predictive Problems

Supervised learning uses examples where the outcome is already known. The model learns from these examples and then estimates an outcome for new input data.

There are two common types.

#### A. Regression — Predict a Number

Use regression when the outcome is a numerical value.

Examples:
- Estimate soil moisture (%) tomorrow.
- Estimate rainfall (mm) over the next three days.
- Estimate irrigation water demand.
- Estimate crop yield.

The output is a number.

#### B. Classification — Predict a Category

Use classification when the outcome belongs to a category.

Examples:
- Will soil moisture fall below a defined threshold in the next three days? Yes or No.
- Is irrigation delay risk Low, Medium, or High?
- Is a field likely to experience a specified condition? Yes or No.

The output is a category or class. A classification model may also produce probabilities for the possible classes.

**Important:** A threshold such as “low soil moisture” must have a defensible basis, such as an agronomic guideline or a locally validated definition. Do not invent a threshold and present it as an established crop-stress limit.

---

### 6. Suggested Agricultural Prediction Projects

Choose one project that matches the data available to your group.

#### Project A — Estimate Future Soil Moisture

- **Target:** Soil-moisture value at a specified future time.
- **Possible inputs:** Previous soil-moisture readings, rainfall, irrigation history, and field information.
- **Possible horizon:** Next day or next three days.
- **Question:** How accurately can the model estimate future soil moisture?

#### Project B — Identify Low Soil-Moisture Risk

- **Target:** Whether soil moisture will fall below a defined threshold within a specified period.
- **Possible inputs:** Recent soil-moisture readings, rainfall, irrigation history, and field information.
- **Question:** Can the model identify potential low-moisture conditions early enough to be useful?
- **Note:** Define and justify the threshold before developing and evaluating the model.

#### Project C — Estimate Short-Term Rainfall

- **Target:** Rainfall over a defined future period and location.
- **Possible inputs:** Historical weather observations and, if available, weather forecast information.
- **Question:** How does the selected method compare with a simple baseline?
- **Note:** Historical rainfall averages are not the same as a weather forecast. Be clear about what the model can estimate.

#### Project D — Estimate Irrigation-Delay Risk

- **Target:** Whether an irrigation request will exceed a documented waiting-time threshold.
- **Possible inputs:** Information available when the request is made, such as water-source type, queue status, pump availability, and location.
- **Question:** Can the available records estimate the likelihood of a delay?
- **Note:** This project requires consistent historical records and a defensible definition of delay.

---

### 7. Required Project Artifacts

Create the following Markdown files in your group's repository.

```text
M4_Predictive_Analytics/
├── Prediction_Problem.md
├── Dataset_and_Variables.md
├── Relationship_Exploration.md
├── Model_Development.md
├── Model_Testing.md
├── Prediction_Results.md
├── Prediction_Limitations.md
├── Predictive_Analytics_Report.md
└── References.md
```

| File | What to document |
|---|---|
| `Prediction_Problem.md` | The practical question, intended user, target, prediction unit, and time horizon. |
| `Dataset_and_Variables.md` | Data sources, available variables, units, dates, data quality, input features, and target. |
| `Relationship_Exploration.md` | Tables, charts, and observations showing how input variables relate to the target. |
| `Model_Development.md` | The selected model, how it represents the relationship, training data, and baseline. |
| `Model_Testing.md` | Training/test approach, actual versus estimated values, error measures, and model comparison. |
| `Prediction_Results.md` | New inputs, estimates, prediction horizon, and interpretation. |
| `Prediction_Limitations.md` | Uncertainty, data gaps, weak performance, and conditions where the model should not be used. |
| `Predictive_Analytics_Report.md` | A clear summary of the full prediction project and its practical meaning. |
| `References.md` | Datasets, research, technical documentation, and other sources. |

You may include notebooks, scripts, CSV files, charts, and model files as supporting materials. However, code alone is not the deliverable. Explain the process and results in Markdown.

---

### 8. Advanced Predictive Analytics Challenges

After completing the basic project, choose two or three challenges that suit your data and skills.

1. **Multiple input variables**
   - Explore whether rainfall, previous soil moisture, irrigation history, and crop stage together provide better estimates than one input alone.
   - Explain why each input may be useful.
   - Use only information that would be available at prediction time.

2. **Compare different models**
   - Compare a simple model with one alternative.
   - Use the same training and test periods.
   - Compare accuracy, complexity, and interpretability.

3. **Prediction error analysis**
   - Identify where the model makes large errors.
   - Compare errors across fields, locations, or crop stages where enough data exist.
   - Explain possible reasons without assuming a cause.

4. **Time-based testing**
   - Test the model on more than one later time period, if sufficient data are available.
   - Examine whether performance changes across periods or seasons.

5. **Classification threshold**
   - For a classification task, explore how changing the model's decision threshold affects missed cases and false alarms.
   - Explain the practical consequences of each type of error.

6. **Uncertainty**
   - Explore a suitable way to communicate uncertainty around predictions.
   - Explain why the estimate should not be treated as certain.

---

### 9. Important Rules

- Start with a practical question, not an algorithm.
- Use real, traceable data where possible.
- Clearly label illustrative or simulated data. Never present them as real field measurements.
- Define the target and prediction horizon before building a model.
- Explore the relationship before fitting the model.
- A relationship found in M3 is a starting point, not proof that a variable will predict well.
- Use only inputs that would be available at prediction time.
- Keep future observations out of model training.
- Compare model performance with a simple baseline.
- Report results on held-out test data, not only training data.
- Do not interpret predictive relationships as proof of cause and effect.
- Do not claim that a model works in other locations or seasons without testing it there.
- If the data are insufficient, document the problem and propose what data should be collected.

**A valid outcome may be a conclusion that the available data are not yet suitable for reliable prediction.** Explaining why is part of good analytical practice.

---

### 10. Starter Learning Resources

**Machine learning and regression/classification**
- Google Machine Learning Crash Course: https://developers.google.com/machine-learning/crash-course
- scikit-learn — Supervised learning: https://scikit-learn.org/stable/supervised_learning.html
- scikit-learn — Linear models: https://scikit-learn.org/stable/modules/linear_model.html
- scikit-learn — Decision trees: https://scikit-learn.org/stable/modules/tree.html

**Model testing and evaluation**
- scikit-learn — Model evaluation: https://scikit-learn.org/stable/modules/model_evaluation.html
- scikit-learn — Time-series cross-validation: https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.TimeSeriesSplit.html
- Forecasting: Principles and Practice (free online textbook): https://otexts.com/fpp3/

**Agricultural and Nepal context**
- Urfels et al. (2020), “Drivers of groundwater utilization in water-limited rice production systems in Nepal”: https://pmc.ncbi.nlm.nih.gov/articles/PMC7077347/
- Integrated assessment of irrigation and agriculture management challenges in Nepal (2024): https://pmc.ncbi.nlm.nih.gov/articles/PMC11064071/
- Department of Hydrology and Meteorology, Nepal: https://www.dhm.gov.np/
- Ministry of Agriculture and Livestock Development, Nepal: https://moald.gov.np/
- FAO AQUASTAT: https://www.fao.org/aquastat/

When using an external dataset or research study, check its location, period, methods, units, and limitations. External data may support learning, but they do not automatically validate a model for your selected locality.

---

### 11. Module Completion Criteria

Your group is ready to move to Module 5 when it can:

- [ ] Define one practical prediction question.
- [ ] Identify the target and possible input variables.
- [ ] Explore and explain a relationship in the available data.
- [ ] Build a simple predictive model, if the data permit.
- [ ] Explain how the model learned the relationship.
- [ ] Test the model on data not used to build it.
- [ ] Compare estimates with actual values and explain prediction errors.
- [ ] Use the model to estimate an unknown or future outcome, if suitable inputs are available.
- [ ] Explain uncertainty and limitations.
- [ ] Produce traceable Markdown artifacts and a clear report.

If the data are insufficient, submit a data-readiness assessment and a realistic plan for collecting the missing data. Do not manufacture a successful model result.

---

### 12. Connection to Module 5 — Agentic AI

The first four modules build the agricultural and analytical foundation.

| Module | Main question | Main output |
|---|---|---|
| M1 — Agricultural Understanding | What is the problem? | Agricultural knowledge base |
| M2 — Descriptive Analytics | What is happening? | Descriptive findings and data summaries |
| M3 — Diagnostic Analytics | Why might it be happening? | Evidence-based diagnostic findings |
| M4 — Predictive Analytics | What may happen next? | Evaluated predictive model or documented data-readiness result |

In Module 5, the group will integrate these capabilities into one conversational agricultural assistant.

The assistant may:
- Retrieve agricultural knowledge from the M1 knowledge base.
- Call descriptive tools to summarize current or historical data.
- Call diagnostic tools to examine patterns and possible contributing factors.
- Call the predictive model to estimate a future condition when the model and its inputs are suitable.

The language model should not invent numerical results. Calculations and predictions must come from the relevant analytical tools or evaluated model. The assistant should explain uncertainty and recognize when human review is needed.

**PBL principle:** Start with data → Explore relationships → Build a model → Test the model → Make predictions → Explain the results responsibly.
