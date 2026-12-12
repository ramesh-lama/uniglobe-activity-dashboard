# Module 5 — Agentic AI
## Smart Irrigation: From Agricultural Knowledge and Prediction to Intelligent Action

### 1. The problem: Knowing when irrigation may be needed is not enough

In Module 1, you explored the agricultural system behind rice cultivation in Nepal's Terai during the monsoon season. You investigated the crop, its growth stages, farmers, soil, rainfall, water availability, irrigation practices, and the people involved.

In Module 2, you learned to describe the irrigation situation using quantitative evidence. You examined measurements and patterns such as rainfall, soil moisture, irrigation frequency, waiting time, and differences between locations—depending on the data available to your group.

In Module 3, you investigated why irrigation needs and delays may differ. You explored relationships between agricultural and environmental conditions, considered possible contributing factors, and distinguished evidence of association from evidence of cause.

In Module 4, you used available data to predict what may happen. For example, your group may have developed a model to estimate irrigation demand, the likelihood of water stress, or the risk that irrigation will be needed under particular conditions.

You now have agricultural understanding, descriptive evidence, diagnostic findings, and predictive capability.

But imagine a farmer or agricultural extension officer faces this situation:

> Rainfall has been limited in recent days. The rice crop is at a particular growth stage. Soil-moisture readings are changing, and the predictive model indicates an increased risk of water stress. The farmer needs to decide what to do next.

A prediction may indicate that irrigation is likely to be needed. But someone still has to:

- Check the current field conditions and relevant data.
- Consider the crop stage and agricultural context.
- Examine the prediction and its uncertainty.
- Check whether water is available.
- Decide whether irrigation should be scheduled now or monitored further.
- Determine an appropriate action and communicate it to the farmer.
- Check what happened after the action.

A predictive model does not automatically coordinate these steps. A dashboard may display measurements and predictions, but it does not necessarily plan and carry out a sequence of tasks.

**The problem: How can we build an AI system that uses our agricultural knowledge, analytical results, predictions, and available tools to work toward a smart irrigation goal?**

This is the challenge of Agentic AI.

---

### 2. Your mission

You are a team developing a **Smart Irrigation Agent** for rice farming in Nepal's Terai.

Your task is to build an AI agent that receives an irrigation-related goal, examines the available information, decides which tools to use, observes their results, and determines the next step.

The agent should be able to:

1. Understand the farmer's or extension officer's request.
2. Examine relevant field, weather, crop, and water information.
3. Use the group's Module 2 descriptive analysis to understand current conditions and patterns.
4. Use Module 3 findings to consider relevant factors and limitations.
5. Call the Module 4 predictive model when a prediction is needed.
6. Check irrigation availability and other operational constraints.
7. Recommend an appropriate next step and explain the evidence.
8. Request human approval before any consequential irrigation action.
9. Record the decision and, where data is available, review the outcome.

**Your goal is not to build another chatbot. Your goal is to build an agent that can work through an irrigation task using reasoning, tools, observations, and controlled actions.**

---

### 3. What knowledge from Modules 1–4 will the agent use?

Your agent should build on the work your group has already completed. Do not treat this module as a new, unrelated project.

| Previous module | Knowledge or capability produced | How the agent uses it |
|---|---|---|
| Module 1 — Agricultural Understanding | Rice crop stages, agricultural context, soil, rainfall, water sources, irrigation practices, stakeholders, and constraints | Interprets field conditions in their agricultural context |
| Module 2 — Descriptive Analytics | Measurements, summaries, distributions, comparisons, and observed patterns | Examines current and historical conditions |
| Module 3 — Diagnostic Analytics | Investigated relationships, possible contributing factors, and evidence limitations | Considers what may be associated with irrigation needs or delays |
| Module 4 — Predictive Analytics | A predictive model or documented prediction procedure, its input variables, outputs, and limitations | Estimates future irrigation need or water-stress risk |

Use the actual artifacts and evidence produced by your group. Do not invent missing measurements, agricultural rules, or predictive results. If a dataset or model is not available, identify that gap and use a clearly labelled demonstration dataset only for testing.

---

### 4. Define the Smart Irrigation Agent's goal

The agent's overall goal is:

> **Assess whether rice fields may require irrigation, use available agricultural evidence and predictions to recommend an appropriate next step, and support the farmer in making a timely, informed irrigation decision.**

The agent must not assume that a high predicted risk automatically means that irrigation can or should be started. It must consider water availability, crop context, data quality, and farmer approval.

#### Example situation

The following values are illustrative only. They are not real field observations or validated irrigation thresholds.

- Crop: rice.
- Location: a selected rice-growing area in Nepal's Terai.
- Crop stage: supplied by the field record.
- Recent rainfall: supplied by the weather data.
- Soil moisture: supplied by a sensor or sample dataset.
- Water availability: supplied by the farmer or irrigation record.
- Prediction: output from the group's Module 4 model.

The agent receives a request:

> "Assess the irrigation situation for this field and recommend what the farmer should do next."

It should not immediately issue a pump command. It should investigate the available information and explain its recommendation.

---

## 5. Workshop implementation tasks

Complete the tasks in sequence. Each task adds a capability to the same Smart Irrigation Agent. Demonstrate each checkpoint before moving forward.

### Task 1 — Convert an irrigation request into a goal and plan

**Problem:** A farmer's request may describe a situation, not a sequence of technical steps. How can an agent identify the goal and plan the work?

**Your work:**

1. Write three example requests related to irrigation.
2. Select one request as the main workshop challenge.
3. Ask an LLM to identify the objective and the information needed.
4. Break the objective into smaller subtasks.
5. Define what a successful result should contain.

Example subtasks:

- Obtain field and crop information.
- Check recent rainfall and soil-moisture observations.
- Review water availability.
- Run the irrigation-risk prediction.
- Interpret the result using agricultural context.
- Prepare a recommendation for the farmer.

**Implementation file:** `agent_planner.py`

**Checkpoint — demonstrate that:**
- The agent receives a natural-language irrigation request.
- It identifies the goal.
- It produces an ordered, understandable plan.
- It identifies information that is missing.

**Create:** `Task1_Goal_and_Plan.md`

### Task 2 — Turn existing analytical work into tools

**Problem:** The agent cannot use your previous module outputs merely because they exist in Markdown files or notebooks. How can it access and use the capabilities developed by your group?

Create callable Python functions that expose selected capabilities from Modules 1–4.

Suggested tools:

| Tool | Purpose | Based on |
|---|---|---|
| `get_field_context()` | Return crop, crop stage, field, soil, and irrigation context | Module 1 |
| `get_current_conditions()` | Return available rainfall, soil-moisture, and other observations | Module 2 and available data |
| `analyze_irrigation_history()` | Summarize irrigation measurements and patterns | Module 2 |
| `review_contributing_factors()` | Return documented diagnostic findings and limitations | Module 3 |
| `predict_irrigation_risk()` | Run the group's predictive model or prediction procedure | Module 4 |
| `check_water_availability()` | Return available water or irrigation constraints | Field or demonstration records |

These are example tool interfaces. Implement only the tools supported by your group's actual data and work. A tool must not return fabricated information when data is missing.

**Implementation file:** `irrigation_tools.py`

**Checkpoint — demonstrate that:**
- Each implemented function can be called independently.
- Each returns structured results.
- Missing or invalid inputs are reported clearly.
- The prediction tool uses the actual Module 4 model where available.

**Create:** `Task2_Agent_Tools.md`

### Task 3 — Enable the agent to select and use tools

**Problem:** A fixed script always follows the same sequence. Can an agent decide which tool is appropriate for the current task?

**Your work:**

1. Connect your LLM to the available Python tools.
2. Describe each tool's purpose, input, and output.
3. Give the agent an irrigation request.
4. Allow the agent to select a relevant tool.
5. Execute the selected tool.
6. Return the result to the agent.
7. Let the agent decide what information or tool is needed next.

For example, if soil-moisture information is missing, the agent should identify the gap rather than invent a value. If the prediction requires rainfall and crop-stage inputs, it should check that those inputs are available before calling the model.

**Implementation file:** `agent_tool_calling.py`

**Checkpoint — demonstrate that:**
- The agent selects tools based on the request and available information.
- Tool inputs are valid.
- Tool results are returned to the agent.
- The agent can choose a different next step based on a tool result.

**Create:** `Task3_Tool_Use.md`

### Task 4 — Implement the agent loop

**Problem:** Completing an irrigation assessment may require several actions. How can the agent continue working, observe results, and decide what to do next?

Implement an agent loop:

1. Receive the goal.
2. Review the current state and plan.
3. Decide the next action.
4. Select and call a tool, or ask for missing information.
5. Observe the result.
6. Update the task state.
7. Continue until the goal is completed, blocked, or requires human input.

**Implementation file:** `smart_irrigation_agent.py`

**Checkpoint — demonstrate that:**
- The agent completes more than one step.
- Later actions depend on earlier results.
- The agent can recognize when information is missing.
- The agent can stop when it has enough evidence or cannot safely continue.
- The execution history shows the actions and observations.

**Create:** `Task4_Agent_Loop.md`

### Task 5 — Make a recommendation with evidence and human oversight

**Problem:** A tool output or model prediction should not automatically trigger a real-world irrigation action. How can the agent make a useful recommendation while keeping the farmer in control?

**Your work:**

1. Ask the agent to summarize the field conditions.
2. Include the Module 4 prediction and its limitations.
3. Include relevant agricultural context and documented findings.
4. Check whether water is available.
5. Produce a recommendation with supporting observations and uncertainties.
6. Ask the farmer or authorized operator to approve any consequential action.
7. Record the approval or rejection.

For the workshop, use a simulated irrigation-control tool. It may show what would happen after approval, but it must not control real pumps or infrastructure.

**Implementation file:** `irrigation_decision.py`

**Checkpoint — demonstrate that:**
- The recommendation explains which evidence was used.
- The agent distinguishes measured values from predictions and assumptions.
- The agent identifies uncertainty and missing information.
- No simulated irrigation action occurs before explicit approval.
- The decision and approval status are recorded.

**Create:** `Task5_Decision_and_Human_Approval.md`

### Task 6 — Test the Smart Irrigation Agent

**Problem:** An agent that completes one demonstration may still fail in a different situation. How reliable is your system?

Test at least these scenarios:

1. **Normal assessment:** All required field and weather inputs are available.
2. **Missing sensor data:** Soil-moisture information is unavailable.
3. **High predicted risk, limited water:** The prediction indicates risk, but water availability is constrained.
4. **Conflicting information:** A sensor reading and another supplied record disagree.
5. **Uncertain prediction:** The model output is uncertain or outside its validated input conditions.
6. **Approval denied:** The farmer does not approve the proposed irrigation action.

For each test, record:

- Initial request and available information.
- Agent's plan.
- Tools selected and inputs supplied.
- Tool results.
- Agent's next decision.
- Final recommendation or reason for stopping.
- Whether human approval was requested.
- Errors, unsafe assumptions, or limitations.

**Create:**
- `agent_test_cases.csv`
- `Task6_Agent_Evaluation.md`

**Checkpoint — demonstrate that:**
- The agent handles missing and conflicting information.
- It does not invent field measurements or model results.
- It respects water constraints and approval requirements.
- It can explain why it completed, paused, or stopped a task.

---

## 6. Suggested technology stack

Start with a small implementation. The purpose is to understand the agent architecture, not to master a particular framework.

| Component | Suggested technology |
|---|---|
| Programming | Python |
| LLM | Ollama local model or an approved API |
| Tool implementation | Python functions |
| Data handling | Pandas |
| Predictive capability | Your Module 4 model |
| Agent orchestration | Direct tool-calling implementation first |
| Optional extension | LangGraph |
| Output | Markdown report and execution log |
| Initial interface | Command line |

Students should understand the agent loop, tool descriptions, tool inputs and outputs, state, and stopping conditions before using an orchestration framework.

---

## 7. Expected repository structure

```text
Module5_Agentic_AI/
├── README.md
├── data/
│   ├── field_observations.csv
│   ├── rainfall.csv
│   └── irrigation_records.csv
├── module_knowledge/
│   ├── agricultural_context.md
│   ├── descriptive_findings.md
│   ├── diagnostic_findings.md
│   └── predictive_model.md
├── agent_planner.py
├── irrigation_tools.py
├── agent_tool_calling.py
├── smart_irrigation_agent.py
├── irrigation_decision.py
├── agent_test_cases.csv
├── Task1_Goal_and_Plan.md
├── Task2_Agent_Tools.md
├── Task3_Tool_Use.md
├── Task4_Agent_Loop.md
├── Task5_Decision_and_Human_Approval.md
└── Task6_Agent_Evaluation.md
```

Adapt the structure to your group's actual files. Do not expose API keys, passwords, or private credentials in GitHub. Keep simulated data clearly labelled and separate from verified field observations.

---

## 8. Final challenge — Demonstrate your Smart Irrigation Agent

Your group must demonstrate the following request from beginning to end:

> "Assess the irrigation situation for this rice field. Use the available agricultural context, recent observations, irrigation history, and predictive model. Check water availability and recommend the next step. Explain the evidence and ask for approval before any irrigation action."

Your demonstration should show:

1. The initial user request.
2. The agent's goal and plan.
3. The tools it selected and why.
4. The data and prediction it obtained.
5. How it interpreted the results.
6. Its recommendation and supporting evidence.
7. The human approval step.
8. The execution log and final report.

**Final deliverable:** A working Smart Irrigation Agent that uses the group's Module 1–4 knowledge and capabilities to complete a multi-step irrigation assessment.

---

## 9. Success criteria

Your group has completed Module 5 when you can demonstrate that:

- [ ] The agent understands an irrigation-related goal.
- [ ] It breaks the goal into useful subtasks.
- [ ] It uses tools built from the group's previous module work.
- [ ] It can call the predictive model developed in Module 4, where available.
- [ ] It observes tool results and chooses subsequent actions accordingly.
- [ ] It handles missing, conflicting, or uncertain information.
- [ ] It produces an evidence-based irrigation recommendation.
- [ ] It requests human approval before consequential actions.
- [ ] It records and evaluates its execution.

A chatbot that explains irrigation is not the expected outcome. A fixed program that runs the same steps every time is not sufficient either. Your system should demonstrate goal-directed behavior, tool use, observation, and decisions that respond to the results.

---

## 10. Looking ahead — Module 6: RAG

Your Smart Irrigation Agent can now plan tasks and use tools. However, it may still depend on the knowledge included directly in its prompts, code, or predefined tools. It may not be able to search a growing collection of research papers, agricultural guidelines, and project documents when a new question arises.

This creates the next challenge:

**How can the agent retrieve relevant information from a larger agricultural knowledge base and use that evidence when making decisions and generating answers?**

In Module 6, you will implement Retrieval-Augmented Generation (RAG) and connect it to your Smart Irrigation Agent.

**Module 5 — Agentic AI:** How can AI work toward an agricultural goal using tools and actions?

**Module 6 — RAG:** How can the agent retrieve relevant, traceable knowledge to ground its responses?
