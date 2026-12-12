# Module 6 Workshop — Build Your Agricultural RAG System

## From Prediction to Knowledge-Grounded Answers

### Workshop challenge

In Module 4, you used data to estimate what may happen in an agricultural situation. In Module 5, you built a Smart Irrigation Agent that plans an irrigation assessment and uses tools built from your earlier work. But a prediction, or an agent that depends on knowledge written into its prompts, code, and predefined tools, may not answer the questions that farmers and agricultural extension officers ask.

Imagine that your group's predictive model indicates a high risk of irrigation delay. An agricultural extension officer asks:

- What evidence do we have about irrigation delays in this area?
- What have previous studies found under similar conditions?
- Which agricultural factors are relevant?
- Which sources support the information in the answer?
- What should we not conclude from the available evidence?

Your model's prediction does not automatically give an AI system access to your group's research papers, reports, field observations, and analytical findings.

**Your challenge is to build an AI assistant that can search your group's agricultural documents, retrieve relevant information, and use that information to answer questions with supporting sources.**

The 78% risk sometimes used in this activity is only a hypothetical example, not a real prediction or research finding.

---

## 1. Your goal

Build and demonstrate a basic Retrieval-Augmented Generation (RAG) system for your group's agricultural problem.

When a user asks a question, your system should:

1. Read information from a collection of agricultural documents.
2. Divide long documents into smaller text sections.
3. Convert those sections into numerical embeddings.
4. Store the embeddings so they can be searched.
5. Retrieve relevant sections for a user's question.
6. Provide the retrieved information to a language model.
7. Generate an answer grounded in the retrieved information.
8. Show the source documents used to produce the answer.

**The objective is not simply to build a chatbot. It is to build a knowledge-grounded question-answering system.**

## 2. What you will build

Your RAG system will follow this pipeline:

```text
Agricultural Documents
        |
        v
Document Loading
        |
        v
Text Chunking
        |
        v
Embedding Generation
        |
        v
Vector Store
        |
        v
User Question
        |
        v
Question Embedding
        |
        v
Similarity Search / Retrieval
        |
        v
Retrieved Text + User Question
        |
        v
Language Model
        |
        v
Grounded Answer + Source References
```

---

## 3. Workshop implementation tasks

Complete the tasks in sequence. Each task has an implementation checkpoint. Demonstrate that the checkpoint works before moving to the next task.

### Task 1 — Load agricultural documents

**Problem:** Your group has useful agricultural knowledge in different files. How can a Python program read these documents?

**Your work:**

1. Create a folder named `documents/`.
2. Add at least five relevant documents. Use your group's Markdown files, research summaries, reports, or text documents.
3. Write a Python program to load Markdown and text files.
4. Extract the text from each document.
5. Retain the document name and other useful source information.

**Implementation file:** `load_documents.py`

**Checkpoint — demonstrate that:**
- Your program finds the documents.
- It extracts and displays their text.
- It identifies which document each text came from.

**Record your work in:** `Task1_Document_Loading.md`

### Task 2 — Split documents into chunks

**Problem:** A research paper or long report may contain more information than is useful to retrieve as one piece. How can you divide it into manageable sections without losing important context?

**Your work:**

1. Take the text extracted in Task 1.
2. Divide it into smaller text sections called *chunks*.
3. Experiment with different chunk sizes.
4. Try overlapping chunks.
5. Preserve the original document name and source information for every chunk.

**Implementation file:** `chunk_documents.py`

**Checkpoint — demonstrate that:**
- Your program produces multiple chunks from a document.
- You can display at least five chunks.
- Every chunk can be traced to its source document.
- You can compare the results of different chunk sizes.

**Record your work in:** `Task2_Chunking.md`

### Task 3 — Generate embeddings

**Problem:** A user may ask a question using different words from those used in a document. How can a computer find text with a similar meaning?

**Your work:**

1. Select a pretrained text-embedding model.
2. Convert each chunk into a numerical vector.
3. Convert a sample user question into a vector.
4. Inspect the dimensions of the generated vectors.
5. Compare the similarity of related and unrelated text.

**Suggested starting model:** `sentence-transformers/all-MiniLM-L6-v2`

**Implementation file:** `create_embeddings.py`

**Checkpoint — demonstrate that:**
- Your program generates embeddings for document chunks.
- It generates an embedding for a question.
- It compares at least two text examples and discusses the similarity results.

**Record your work in:** `Task3_Embeddings.md`

### Task 4 — Store and retrieve relevant information

**Problem:** Your documents are now represented by vectors. How can the system find the most relevant information when a user asks a question?

**Your work:**

1. Select a vector store, such as FAISS.
2. Store the document embeddings.
3. Store or associate each vector with its original text and source metadata.
4. Convert a user's question into an embedding.
5. Search for the most relevant chunks.
6. Display the retrieved text and its source.

**Implementation file:** `retrieve_documents.py`

**Checkpoint — demonstrate that:**
- Your system stores and searches document embeddings.
- You can ask at least three different questions.
- It retrieves relevant passages and displays their source documents.
- You can inspect the retrieved passages before generating an answer.

**Record your work in:** `Task4_Retrieval.md`

### Task 5 — Connect the language model and complete the RAG pipeline

**Problem:** Your system can retrieve relevant information, but how can it use that information to answer the user's question?

**Your work:**

1. Connect to an available language model.
2. Construct a prompt containing the user's question and the retrieved text.
3. Instruct the model to answer using the supplied context.
4. Ask it to acknowledge when the retrieved information is insufficient.
5. Require source references in the answer.
6. Display the answer and its supporting sources.

**Implementation file:** `rag_pipeline.py`

**Suggested LLM options:** An available Ollama model running locally, or an approved hosted language-model API.

**Checkpoint — demonstrate that:**
- A user can enter an agricultural question.
- Your system retrieves relevant passages.
- The language model receives those passages as context.
- The generated answer is supported by the retrieved information.
- The answer identifies its source documents.

**Record your work in:** `Task5_RAG_Pipeline.md`

### Task 6 — Test and evaluate your RAG system

**Problem:** A system that produces fluent answers is not necessarily retrieving the right information or answering correctly.

Test your system using these question types:

1. **Direct question:** The answer is clearly available in one document.
2. **Multi-document question:** The answer requires information from more than one document.
3. **Different wording:** The question uses different words from the source.
4. **Missing information:** The knowledge base does not contain the answer.
5. **False assumption:** The question includes an assumption that the documents do not support.
6. **Specific evidence:** The question asks for a number, date, location, or comparison.

For each test, record:

- User question.
- Retrieved passages.
- Retrieved source documents.
- Generated answer.
- Whether the retrieved information was relevant.
- Whether the answer was supported by the sources.
- Errors or limitations observed.

**Implementation / evaluation files:**
- `rag_evaluation.csv`
- `Task6_Evaluation_Findings.md`

**Checkpoint — demonstrate that:**
- The system can retrieve relevant evidence for answerable questions.
- It does not invent unsupported numbers or findings.
- It acknowledges when information is missing or insufficient.
- You can identify at least one retrieval or answer-generation limitation.

---

## 4. Suggested technology stack

Use a simple stack so that you can focus on implementing and understanding the RAG pipeline.

| Component | Suggested technology |
|---|---|
| Programming language | Python |
| Initial document formats | Markdown and TXT |
| Embedding model | Sentence Transformers — `all-MiniLM-L6-v2` |
| Vector store | FAISS |
| Language model | Ollama local model or an approved API |
| Initial interface | Python command line |

You may use a framework such as LangChain if it helps, but you must be able to explain and demonstrate each stage of the pipeline. Do not hide the complete implementation inside a single prebuilt RAG function.

---

## 5. What is provided and what you must implement?

| Provided guidance or resources | Your implementation |
|---|---|
| Agricultural problem and project documents | Document loading |
| Development environment instructions | Text chunking |
| Suggested embedding model | Embedding generation |
| Suggested vector store | Vector storage and similarity search |
| Example questions | Retrieval |
| LLM connection guidance | Prompt construction and generation |
| Evaluation criteria | Testing and evaluation |

You may receive help with installation and troubleshooting. However, your group must implement the pipeline and understand what each component does.

---

## 6. Final workshop demonstration

Present your working system as an agricultural knowledge assistant for an extension officer.

Demonstrate this interaction:

**User question**

> What evidence do we have about irrigation delays in the districts investigated by our group?

**Your system should show:**

1. The question entered by the user.
2. The passages retrieved from the knowledge base.
3. The source documents for those passages.
4. The generated answer.
5. The evidence supporting the answer.

Also demonstrate one question that your knowledge base cannot answer. The system should acknowledge the limitation rather than invent an answer.

**Final deliverable:** A working RAG application, its source code, a small knowledge base, and an evaluation record.

---

## 7. Expected GitHub repository structure

```text
Module6_RAG/
├── README.md
├── documents/
│   ├── agricultural_context.md
│   ├── descriptive_findings.md
│   ├── diagnostic_findings.md
│   └── research_paper_notes.md
├── load_documents.py
├── chunk_documents.py
├── create_embeddings.py
├── retrieve_documents.py
├── rag_pipeline.py
├── rag_evaluation.csv
├── Task1_Document_Loading.md
├── Task2_Chunking.md
├── Task3_Embeddings.md
├── Task4_Retrieval.md
├── Task5_RAG_Pipeline.md
└── Task6_Evaluation_Findings.md
```

Adapt the file names and structure when necessary. Do not include private credentials, API keys, or secrets in your repository.

Keep verified source documents separate from simulated examples and AI-generated material. Clearly label any simulated data. Preserve the original source details for research findings.

---

## 8. Success criteria

Your group has completed the workshop when you can demonstrate:

- [ ] The program loads agricultural documents.
- [ ] The documents are divided into traceable chunks.
- [ ] The system generates embeddings.
- [ ] The embeddings are stored and searched in a vector store.
- [ ] A user question retrieves relevant passages.
- [ ] An LLM generates an answer using retrieved context.
- [ ] The answer includes supporting source references.
- [ ] The system acknowledges when evidence is insufficient.
- [ ] Your group has tested and documented its limitations.

A chatbot that simply answers questions is not the expected outcome. Your system must demonstrate the complete retrieval-and-generation process.

---

## 9. Bringing it together — connect RAG to your Smart Irrigation Agent

Your RAG system can now retrieve traceable evidence from your group's documents. In Module 5, your Smart Irrigation Agent planned tasks and used tools, but it could only draw on the knowledge included in its prompts, code, or predefined tools.

To bring the two together, expose your retrieval pipeline as one more tool the agent can call, for example `search_knowledge_base(question)`, which returns the retrieved passages and their source documents. The agent can then check relevant research, guidelines, and project findings before it recommends an irrigation step, and cite those sources in its recommendation.

The same rules still apply: the agent must not invent evidence, must say when the knowledge base cannot answer a question, and must request human approval before any consequential action.

**Module 5 — Agentic AI:** How can AI work toward an agricultural goal using tools and actions?

**Module 6 — RAG:** How can the agent retrieve relevant, traceable knowledge to ground its responses?
