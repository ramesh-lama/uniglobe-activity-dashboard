# Module 4 — Predictive Analytics
## Project: Smart Irrigation in Nepal's Terai


---

## 1. Problem brief



### 1.3 Initial problem statement to investigate

Farmers in the selected study area need to decide when irrigation may be required and how much water may be needed. These decisions are influenced by changing weather conditions, rainfall, soil moisture, crop growth stages, field characteristics, and water availability.

However, future irrigation requirements and potential water-stress conditions are not always known with certainty when decisions must be made.

**The problem to investigate:**

How can available historical and current agricultural information be used to predict future irrigation requirements or identify the likelihood of water-stress conditions in the selected study area?

Students must investigate whether the available data is suitable for the prediction question they select. They must not assume that a prediction is possible simply because a machine-learning technique is available. They must identify what is being predicted, when it is being predicted, which information is available at prediction time, and how the prediction can be evaluated.

### 1.4 Goal of Module 4

Develop students' ability to formulate prediction problems, select suitable predictive approaches, use historical data to build or examine prediction models, evaluate prediction performance, and interpret predictions in the context of agricultural decisions.

The three basic components of this module are:

1. **Regression** — Predict a numerical value.
2. **Classification** — Predict a category or class.
3. **Time-series forecasting** — Predict future values or patterns using observations recorded over time.

Students will encounter these components through the Smart Irrigation problem, understand why and how they are used, apply them where suitable data is available, and generalize the underlying predictive reasoning to other domains.

### 1.5 Scope and boundary

This module focuses on the foundations of predictive analytics. Students are not expected to master every machine-learning algorithm or build a production-ready agricultural prediction system.

The purpose is to understand:

- What exactly needs to be predicted.
- Which information may help predict it.
- Whether the available data is suitable for the prediction task.
- Which basic predictive approach is appropriate.
- How to train or examine a model using historical data.
- How to evaluate predictions on data not used for model training.
- How prediction errors and uncertainty affect interpretation.
- How a prediction may inform, but should not automatically determine, an irrigation decision.

Advanced techniques are introduced as extensions for future AI applications. They are not required for basic mastery.

---

## 2. Guided exploration: three basic components

Students should encounter the need for each component through a specific question arising from the Smart Irrigation problem and the findings from Modules 1–3. The questions below guide investigation; they are not answers to copy.

### 2.1 Regression — Predicting numerical values

**Problem to encounter:** Farmers may need an estimate of a future numerical condition, such as soil moisture, irrigation water requirement, or expected water demand. How can historical observations and relevant input variables be used to estimate a numerical value?

**Focus:** Predict a numerical outcome using relevant information about the field, crop, weather, soil, or irrigation conditions.

Explore:

- What numerical value would be useful to predict for the selected irrigation problem?
- Is the intended prediction soil moisture, irrigation water requirement, water demand, or another measurable quantity?
- How is the target value measured, and in what unit?
- Which variables might help estimate the target value?
- Are historical observations available for both the target and the proposed input variables?
- Are the input variables available at the time the prediction would need to be made?
- Does the relationship between the inputs and target appear consistent across locations, crop stages, or periods?
- How close are predicted values to actual observed values?
- What happens when the model predicts values that are much higher or lower than the observed values?

**Concepts and techniques to encounter:**

- Prediction target and input features.
- Numerical target variables.
- Training data and testing data.
- Simple baseline prediction.
- Linear regression as an introductory predictive model.
- Multiple input variables and multiple linear regression.
- Predicted values versus actual values.
- Prediction errors and residuals.
- Mean Absolute Error (MAE), Mean Squared Error (MSE), and Root Mean Squared Error (RMSE), as appropriate.
- Limits of prediction and uncertainty.

**Student investigation task:**

Select one numerical outcome relevant to Smart Irrigation. Define the target variable, its unit, prediction time, and possible input features. Examine whether suitable historical data is available. Establish a simple baseline and, where the data permits, apply an introductory regression model. Compare predicted values with actual observations and explain the prediction errors.

**Expected understanding:**

Students should understand that regression estimates a numerical value from input information. A model can produce a prediction even when it is inaccurate. Its usefulness must be assessed by comparing predictions with actual values on data not used to train the model.

**Generalization beyond agriculture:**

- Predict student examination scores from relevant learning indicators.
- Predict hospital patient waiting time.
- Predict product demand or monthly sales.
- Predict electricity consumption from historical usage and weather.

**Important limitation:** A numerical prediction is an estimate, not a guaranteed future measurement. Good performance on training data does not establish that a model will perform well on new data.

### 2.2 Classification — Predicting categories

**Problem to encounter:** Some irrigation decisions are not about predicting an exact numerical value. Farmers may need to know whether a field is likely to experience water stress or whether irrigation may be required within a defined period. How can available information be used to predict a category?

**Focus:** Predict a defined class or category from relevant input information.

Explore:

- What category or condition would be useful to predict?
- Could the target be defined as irrigation required/not required, or low/moderate/high water-stress risk?
- How should each category be defined using measurable criteria or a credible source?
- Are the categories mutually exclusive and sufficiently clear?
- Which input variables may help distinguish the categories?
- Are examples available for each category?
- Are some categories much more common than others?
- What are the consequences of a false warning or a missed warning?
- How can students assess whether the predicted categories are reliable?

**Concepts and techniques to encounter:**

- Classification problem and class labels.
- Binary and multi-class classification.
- Features and target labels.
- Training and testing data.
- Simple baseline classifier.
- Decision tree classification as an introductory model.
- Predicted class and predicted probability.
- Confusion matrix.
- Accuracy, precision, recall, and F1-score, where appropriate.
- False positives and false negatives.
- Class imbalance and its effect on evaluation.

**Student investigation task:**

Define a meaningful irrigation-related category that can be supported by available evidence. Explain how each class is determined and identify the input features that may help predict it. Examine the distribution of the classes, establish a baseline, and, where suitable data is available, apply an introductory classification model. Evaluate the results and discuss the consequences of different types of prediction errors.

**Expected understanding:**

Students should understand that classification predicts a category rather than an exact numerical value. Evaluation must consider more than overall accuracy, especially when some classes are uncommon or when different prediction errors have different consequences.

**Generalization beyond agriculture:**

- Predict whether a student may need additional academic support.
- Classify a medical screening result into defined risk categories.
- Predict whether a customer may leave a service.
- Classify a software transaction as normal or potentially fraudulent.

**Important limitation:** A predicted class or probability is not a confirmed condition. Class definitions, data quality, class balance, and the consequences of errors must be considered.

### 2.3 Time-series forecasting — Predicting future values over time

**Problem to encounter:** Rainfall, soil moisture, temperature, and irrigation demand change over time. A single observation may not be enough to understand what could happen in the coming days or weeks. How can a sequence of past observations help estimate future values?

**Focus:** Use observations recorded over time to forecast future values or patterns.

Explore:

- Which irrigation-related variable changes over time and would be useful to forecast?
- What is the time interval of the observations: hourly, daily, weekly, or seasonal?
- Are the observations recorded at consistent intervals?
- Are there missing periods, irregular measurements, or changes in measurement methods?
- Do the observations show a trend, seasonality, repeated patterns, or irregular variation?
- How far into the future does the forecast need to extend?
- Does a simple forecast based on recent observations provide a useful baseline?
- How do forecast errors change as the forecast horizon becomes longer?
- Are rainfall, temperature, crop stage, or other external variables relevant to the forecast?
- Does the model perform differently across seasons or locations?

**Concepts and techniques to encounter:**

- Time-series observations and time intervals.
- Time ordering and chronological data.
- Trend and seasonality.
- Lagged observations.
- Forecast horizon.
- Naive and seasonal-naive baseline forecasts.
- Moving averages as a simple forecasting approach.
- Train-test split based on time order.
- Forecast versus actual value.
- MAE and RMSE for forecast evaluation.
- Forecast errors and uncertainty.

**Student investigation task:**

Select one time-dependent variable relevant to Smart Irrigation, such as rainfall, soil moisture, or irrigation demand. Inspect its historical observations and document the time interval, missing periods, trend, and possible seasonal patterns. Define a forecast horizon, establish a simple baseline forecast, and compare it with an appropriate introductory forecasting approach where the data permits. Evaluate the forecast on a later time period that was not used to develop the model.

**Expected understanding:**

Students should understand that time-series forecasting uses the order and historical pattern of observations to estimate future values. Randomly mixing past and future observations can produce misleading evaluation. Forecasts should be tested on later observations, and uncertainty generally increases as the forecast horizon extends.

**Generalization beyond agriculture:**

- Forecast hospital patient arrivals.
- Forecast daily electricity demand.
- Forecast monthly product sales.
- Forecast website traffic or software service requests.

**Important limitation:** Past patterns may change because of unusual weather, new practices, infrastructure changes, or other events. A forecast based on historical patterns may become unreliable when conditions change.

---

## 3. Learning progression: encounter, understand, generalize

The teaching sequence for each basic component must move from a specific instance to a general concept.

### Stage 1 — Encounter the instance

Present students with an actual or clearly identified Smart Irrigation problem, observation, dataset, or finding.

Students should first ask:

- What future condition would be useful to estimate?
- What exactly needs to be predicted?
- When would the prediction be needed?
- What information is available now?
- What historical observations are available for learning from the past?

### Stage 2 — Recognize the predictive need

Students identify why describing existing data or investigating past relationships is not sufficient for the selected decision.

Examples:

- Estimating a future numerical soil-moisture value creates a need for regression.
- Predicting whether irrigation may be required creates a need for classification.
- Estimating future rainfall, soil moisture, or irrigation demand from observations over time creates a need for time-series forecasting.

### Stage 3 — Understand the concept

Introduce the relevant predictive approach after students have encountered the problem.

Students should understand:

- What the approach predicts.
- What type of target it requires.
- What input information it uses.
- What data is needed to develop and evaluate it.
- How predictions are generated and interpreted.
- How prediction performance is evaluated.
- What the approach cannot establish.

### Stage 4 — Apply to the agricultural problem

Students use suitable historical data, observations, or credible datasets to investigate their selected prediction question.

They should define the prediction target, input features, prediction time, and forecast horizon where relevant. They should establish a simple baseline and evaluate the model on data that was not used for training.

### Stage 5 — Generalize the concept

Ask students to explain the underlying predictive approach without relying on the irrigation example.

They should identify:

- The general problem type the approach helps address.
- When the approach is appropriate.
- What target and input information it needs.
- How its predictions should be evaluated.
- Its assumptions and limitations.
- How it could be used in another domain.

### Stage 6 — Preserve the knowledge

Students document both the agricultural prediction problem and the generalized predictive concept. The resulting knowledge should be understandable and reusable by people and future AI systems.

**Core learning principle:**

> Prediction Problem → Analytical Need → Conceptual Understanding → Model Application → Evaluation → Generalization → Knowledge

Do not teach predictive algorithms as isolated definitions or code examples before students encounter the problem that makes prediction necessary.

---

## 4. Advanced predictive techniques: future-facing extensions

The following techniques are important for more advanced predictive systems, Agentic AI, and future AI applications. Students should understand their purpose and potential use, but they are not part of the three basic competencies required for this module.

| Advanced technique | Purpose | Possible Smart Irrigation application |
|---|---|---|
| Random Forest and ensemble models | Combine multiple models or decision structures to improve predictive performance | Predict irrigation demand using weather, soil, crop, and farm characteristics |
| Gradient boosting | Build predictive models sequentially to improve performance | Predict water-stress risk from multiple interacting variables |
| Support Vector Machines | Learn decision boundaries or regression functions from data | Classify potential water-stress conditions |
| Neural networks and deep learning | Learn complex patterns from larger or more complex datasets | Predict soil moisture from sensor and weather sequences |
| LSTM and other recurrent neural networks | Model sequential dependencies in time-series data | Forecast soil moisture or irrigation demand from historical sequences |
| Transformer-based time-series models | Learn relationships across longer sequences and multiple variables | Forecast irrigation demand from multivariate agricultural time series |
| Probabilistic forecasting | Represent a range of possible future outcomes rather than one estimate | Estimate a range of likely irrigation requirements |
| Quantile regression | Predict conditional quantiles of a target variable | Estimate lower, typical, and upper irrigation-demand values |
| Spatiotemporal prediction | Model patterns that vary across both locations and time | Forecast soil moisture or water demand across multiple fields |
| Hybrid physical and data-driven models | Combine domain or physical knowledge with data-driven prediction | Combine crop-water relationships with learned soil-moisture predictions |
| Transfer learning and domain adaptation | Adapt a model developed in one context to another | Adapt a model trained in one irrigation area to another area with limited data |
| Online and continual learning | Update models as new observations become available | Update irrigation predictions as new sensor and weather observations arrive |

These techniques should be introduced as extensions, not as a long list of compulsory implementations. More complex models do not automatically provide better or more reliable predictions. Data suitability, baseline performance, validation, interpretability, uncertainty, and changing conditions remain important.

---

## 5. Student investigation method

Use the problem understanding and evidence developed in Modules 1–3 as the starting point. Students should not restart the project or select a prediction target without explaining its relevance to the agricultural problem.

1. **Revisit the problem:** Review the Module 1 problem statement and the descriptive and diagnostic findings from Modules 2 and 3.
2. **Identify a future question:** Determine what future condition or outcome would help address the irrigation problem.
3. **Define the prediction target:** Specify exactly what is to be predicted, including its meaning, unit or class definition, and prediction time.
4. **Identify relevant information:** Determine the input variables, data sources, location, time period, and historical observations required.
5. **Check data suitability:** Examine data quality, missing values, measurement consistency, sample size, class balance where relevant, and whether inputs are available at prediction time.
6. **Select a basic component:** Decide whether regression, classification, or time-series forecasting is appropriate.
7. **Establish a baseline:** Create a simple reference prediction against which a model can be compared.
8. **Develop or examine a model:** Apply an appropriate introductory technique when the data permits.
9. **Evaluate:** Compare predictions with actual observations using suitable evaluation measures and data not used for model training.
10. **Interpret:** Explain what the predictions and evaluation results indicate, including their uncertainty and limitations.
11. **Generalize:** Explain the predictive concept using an example from another domain.
12. **Document:** Record the prediction problem, data, method, evaluation, interpretation, general concept, and evidence in Markdown artifacts.

Use more than one source where practical. Distinguish measured data, published findings, stakeholder reports, model predictions, student interpretations, assumptions, and unknowns.

**Important data and evaluation principles:**

- Do not use information that would not be available at the time the prediction is supposed to be made.
- Keep training and testing data separate.
- For time-series forecasting, preserve chronological order; evaluate on later observations.
- Do not report training performance as evidence of performance on new data.
- Compare a model with a simple baseline.
- Select evaluation measures appropriate to the target and the decision context.
- Document prediction errors and the consequences of incorrect predictions.
- Do not treat a prediction as a recommendation or an automated irrigation action.

---

## 6. Predictive knowledge base

The main output of Module 4 is a structured predictive knowledge base. It should preserve the prediction problem, data requirements, model approach, evaluation, and interpretation—not just a model file or a performance score.

Suggested repository structure:

```text
Module-4-Predictive-Analytics/
│
├── README.md
├── Predictive_Problem.md
├── Prediction_Questions.md
├── Module2_Descriptive_Findings.md
├── Module3_Diagnostic_Findings.md
│
├── 01_Regression/
│   ├── Problem_Instance.md
│   ├── Prediction_Target.md
│   ├── Input_Features.md
│   ├── Data_Requirements.md
│   ├── Regression_Model.md
│   ├── Prediction_Evaluation.md
│   ├── Interpretation_and_Limitations.md
│   └── Generalized_Concept.md
│
├── 02_Classification/
│   ├── Problem_Instance.md
│   ├── Class_Definitions.md
│   ├── Input_Features.md
│   ├── Data_Requirements.md
│   ├── Classification_Model.md
│   ├── Confusion_Matrix.md
│   ├── Classification_Evaluation.md
│   ├── Interpretation_and_Limitations.md
│   └── Generalized_Concept.md
│
├── 03_Time_Series_Forecasting/
│   ├── Problem_Instance.md
│   ├── Forecast_Target_and_Horizon.md
│   ├── Time_Series_Data.md
│   ├── Trend_and_Seasonality.md
│   ├── Baseline_Forecast.md
│   ├── Forecasting_Model.md
│   ├── Forecast_Evaluation.md
│   ├── Interpretation_and_Limitations.md
│   └── Generalized_Concept.md
│
├── Predictive_Findings/
│   ├── Model_Comparison.md
│   ├── Prediction_Results.md
│   ├── Prediction_Errors.md
│   ├── Uncertainty_and_Limitations.md
│   └── Knowledge_Gaps.md
│
├── Predictive_Knowledge_Base/
│   ├── README.md
│   ├── Agricultural_Prediction_Knowledge.md
│   └── General_Predictive_Concepts.md
│
└── References.md
```

### 6.1 Minimum content for each predictive component

For each of the three basic components, students should document:

| Element | What students should record |
|---|---|
| Problem instance | The specific Smart Irrigation prediction question |
| Prediction target | What is being predicted, its definition, unit or class, and prediction time |
| Input features | Variables used as inputs and why they may be relevant |
| Data and evidence | Data sources, observations, location, period, sample size, and quality |
| Technique | The predictive approach selected and why it is appropriate |
| Baseline | The simple reference prediction used for comparison |
| Application | How the model or forecasting method was applied |
| Evaluation | Evaluation data, metrics, and results |
| Interpretation | What the predictions and evaluation indicate |
| Limitations | Errors, uncertainty, assumptions, and what cannot be concluded |
| Generalized concept | The predictive approach explained independently of agriculture |
| Transfer example | How the same approach applies to another domain |

The generalized concept must be the students' own explanation, not simply a copied definition.

---

## 7. Student activities

### Activity 1 — Discover regression

- Review the Smart Irrigation problem and identify a useful numerical outcome to predict.
- Define the prediction target, unit, and time at which the prediction is needed.
- Identify possible input features and check whether historical data is available.
- Establish a simple baseline prediction.
- Apply an introductory regression approach where the data permits.
- Compare predicted and actual values using suitable evaluation measures.
- Explain prediction errors and limitations.
- Give an example of regression in another domain.

### Activity 2 — Discover classification

- Identify a useful irrigation-related condition that can be represented as categories.
- Define the classes using clear and defensible criteria.
- Identify possible input features and available labelled observations.
- Examine the distribution of the classes.
- Establish a simple baseline classifier.
- Apply an introductory classification approach where the data permits.
- Examine the confusion matrix and suitable evaluation measures.
- Explain false positives, false negatives, and limitations.
- Give an example of classification in another domain.

### Activity 3 — Discover time-series forecasting

- Select a time-dependent variable relevant to Smart Irrigation.
- Inspect the historical observations and document their time interval and quality.
- Explore trend, seasonality, missing periods, and possible changes over time.
- Define a forecast horizon.
- Establish a simple baseline forecast.
- Apply an introductory forecasting approach where the data permits.
- Evaluate forecasts against later observations.
- Explain forecast errors and limitations.
- Give an example of forecasting in another domain.

### Activity 4 — From instance to generalization

For each basic component, complete the following:

1. What was the specific prediction problem?
2. Why did the problem require this predictive approach?
3. What target and input information were needed?
4. How did the approach generate a prediction?
5. How was the prediction evaluated?
6. What do the evaluation results tell us?
7. What are the limitations and possible consequences of prediction errors?
8. Where else can this approach be applied?

---

## 8. Required student artifacts

Each group should produce:

- `Predictive_Problem.md`
- `Prediction_Questions.md`
- `Module2_Descriptive_Findings.md`
- `Module3_Diagnostic_Findings.md`
- `01_Regression/`
- `02_Classification/`
- `03_Time_Series_Forecasting/`
- `Predictive_Findings/`
- `Predictive_Knowledge_Base/`
- `References.md`

Each component folder must contain both the agricultural application and a generalized explanation.

Groups may include notebooks, scripts, datasets, model files, or visualizations as supporting artifacts. The Markdown documents must explain the prediction problem, data, approach, evaluation, and interpretation; code or model files alone are not the deliverable.

---

## 9. Completion criteria

Module 4 is complete when the group can demonstrate that it has:

- [ ] Formulated a meaningful prediction question connected to the Smart Irrigation problem.
- [ ] Defined a prediction target, its meaning, unit or class, and prediction time.
- [ ] Identified relevant input features and explained their selection.
- [ ] Examined data suitability, quality, and availability at prediction time.
- [ ] Explained the difference between regression, classification, and time-series forecasting.
- [ ] Selected an appropriate basic predictive component for its question.
- [ ] Established a simple baseline prediction.
- [ ] Applied an introductory predictive approach where suitable data is available.
- [ ] Kept training and testing data separate.
- [ ] Preserved chronological order when evaluating a time-series forecast.
- [ ] Selected suitable evaluation measures and interpreted the results.
- [ ] Explained prediction errors, uncertainty, and limitations.
- [ ] Explained each of the three basic components in generalized terms.
- [ ] Provided at least one non-agricultural transfer example for each component.
- [ ] Produced a traceable predictive knowledge base.

**Gate to Module 5 — RAG:** Students have documented the agricultural context, descriptive findings, diagnostic investigation, prediction problems, predictive approaches, evaluation results, and limitations in a structured knowledge base. The knowledge is sufficiently sourced and organized to be retrieved and used as context by a future AI system. A model prediction must remain distinguishable from an observed fact, a source-reported finding, or a verified agricultural recommendation.

---

## 10. Connection to the remaining modules

| Module | Main question | Main learning contribution |
|---|---|---|
| M1 — Agriculture Understanding | What is the agricultural system and problem? | Domain understanding |
| M2 — Descriptive Statistics | What is happening in the available data? | Statistical description and descriptive knowledge |
| M3 — Diagnostic Analytics | Why might it be happening? | Comparative thinking, relationship analysis, and root cause investigation |
| M4 — Predictive Analytics | What is likely to happen? | Prediction, forecasting, and model evaluation |
| M5 — RAG | How can an AI system retrieve and use reliable domain knowledge? | Grounded retrieval over curated knowledge |
| M6 — Agentic AI Implementation | How can an AI system plan, use tools, investigate, and act under appropriate constraints? | Integrated Agentic AI prototype |

---

## 11. Starter references and learning resources

These are starting points. Students should identify resources appropriate to their selected prediction target, variables, data, and study design.

### Regression and predictive modelling

1. **Google — Machine Learning Crash Course.** Introductory learning material on supervised learning, regression, classification, model evaluation, and data preparation.
   - https://developers.google.com/machine-learning/crash-course

2. **scikit-learn — Supervised Learning.** Practical explanations and examples of regression and classification approaches.
   - https://scikit-learn.org/stable/supervised_learning.html

3. **OpenIntro — Introduction to Statistics.** Supporting material for understanding data, relationships, and statistical reasoning.
   - https://www.openintro.org/book/os/

### Classification and model evaluation

4. **Google — Classification: Accuracy, Precision, Recall, and Related Metrics.** Introductory explanations of classification evaluation.
   - https://developers.google.com/machine-learning/crash-course/classification/accuracy-precision-recall

5. **scikit-learn — Model Evaluation.** Reference for evaluation measures, confusion matrices, and model assessment.
   - https://scikit-learn.org/stable/modules/model_evaluation.html

### Time-series forecasting

6. **Forecasting: Principles and Practice (Hyndman and Athanasopoulos).** Freely accessible textbook covering time-series patterns, forecasting methods, and forecast evaluation.
   - https://otexts.com/fpp3/

7. **scikit-learn — Time-related Feature Engineering.** Supporting examples for working with time-related data and forecasting-oriented feature construction.
   - https://scikit-learn.org/stable/auto_examples/applications/plot_cyclical_feature_engineering.html

### Agricultural context and evidence

8. **Urfels et al. (2020) — Drivers of groundwater utilization in water-limited rice production systems in Nepal.** Useful for understanding irrigation decisions, water access, and contextual variables that may inform prediction questions.
   - https://pmc.ncbi.nlm.nih.gov/articles/PMC7077347/

9. **Department of Hydrology and Meteorology, Nepal.** Potential source of rainfall and weather observations. Check station coverage, periods, units, and access conditions.
   - https://www.dhm.gov.np/

10. **Ministry of Agriculture and Livestock Development, Nepal.** Potential source of agricultural information and reports.
    - https://moald.gov.np/

11. **Department of Water Resources and Irrigation, Nepal.** Potential source of irrigation-system and water-resource information.
    - https://dwri.gov.np/

---

## 12. Final teaching principle

**Predictive Analytics is the disciplined use of available data to estimate future or unknown outcomes and evaluate how reliable those estimates are.**

Students should not begin by memorizing machine-learning algorithms or writing model code. They should encounter a real prediction problem, recognize what needs to be predicted and why, understand the relevant predictive approach, apply it to the agricultural instance, evaluate its performance, and then generalize the concept.

The desired progression is:

**Prediction Problem → Analytical Need → Conceptual Understanding → Model Application → Evaluation → Generalization → Transfer to another domain.**

The goal is to develop learners who can formulate meaningful prediction problems, select and evaluate appropriate approaches, interpret model outputs critically, and direct AI agents intelligently—not merely ask an AI tool to train a model or produce a prediction.
