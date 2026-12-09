# AI Engineer Learning Roadmap — 

**Duration:** 8 weeks of technical learning + 2 weeks of interview and career preparation  
**Target roles:** AI Engineer, Generative AI Engineer, LLM Engineer, Applied AI Engineer  
**Learning commitment:** 5–7 hours per week  
**Approach:** Hands-on implementation, production engineering, project development and interview preparation.

## Course Overview

| Week | Module | Project |
|---|---|---|
| 1 | LLM Fundamentals & API Mastery | Multi-provider LLM chatbot |
| 2 | Prompt Engineering & Structured Outputs | Intelligent data extraction pipeline |
| 3 | RAG Foundations | Document Q&A system v1 |
| 4 | Advanced RAG & Evaluation | Document Q&A system v2 |
| 5 | AI Agents & Tool Calling | Autonomous research agent |
| 6 | LangGraph, MCP & Multi-Agent Systems | Multi-agent workflow |
| 7 | Observability, Guardrails & Security | Production-ready AI agent |
| 8 | Deployment, Fine-Tuning & Capstone | Deployed full-stack AI application |
| 9 | Interview Preparation | AI system design and technical interviews |
| 10 | Portfolio & Career Preparation | Job-ready AI engineering portfolio |

**Total:** 44 lessons · 50–70 planned learning hours

## Prerequisites

- Python: functions, classes, dictionaries, list comprehensions and virtual environments
- Git and GitHub
- REST APIs and HTTP fundamentals
- JSON and data handling
- Basic command-line knowledge

---

## Week 1 — LLM Fundamentals & API Mastery

**Objective:** Understand LLM fundamentals and build reliable applications using multiple LLM providers.

### 1.1 — Understanding Large Language Models

- [ ] Tokens and tokenization
- [ ] Context window
- [ ] Temperature and top_p
- [ ] System, user and assistant roles
- [ ] Hallucinations and their causes
- [ ] Understanding different LLM model families

### 1.2 — Working with LLM APIs

- [ ] API keys and environment variables
- [ ] OpenAI SDK
- [ ] Anthropic SDK
- [ ] Groq SDK
- [ ] Google Gemini SDK
- [ ] Multi-provider API integration
- [ ] Comparing model responses

### 1.3 — Streaming, Async & Error Handling

- [ ] Streaming LLM responses
- [ ] Python async and await
- [ ] Synchronous vs asynchronous requests
- [ ] Retry mechanisms using Tenacity
- [ ] Rate limiting and exponential backoff
- [ ] Timeout and exception handling

### 1.4 — Structured Outputs with Pydantic

- [ ] JSON mode
- [ ] Pydantic models
- [ ] Response format and JSON Schema
- [ ] Output validation
- [ ] Structured information extraction

### 1.5 — Model Selection & Cost Optimization

- [ ] Frontier vs open-source models
- [ ] Local vs cloud-hosted models
- [ ] Token-based pricing
- [ ] Latency and performance comparison
- [ ] Model routing
- [ ] Automatic provider failover
- [ ] Ollama fundamentals

**Weekly project:** Multi-provider chatbot with streaming, structured outputs, retries and provider failover.

**Technologies:** Python, Groq, OpenAI, Anthropic, Gemini, Pydantic, Tenacity, Ollama.

---

## Week 2 — Prompt Engineering for Production

**Objective:** Design reliable, reusable and testable prompts for production AI applications.

### 2.1 — Anatomy of a Production Prompt

- [ ] System prompt design
- [ ] Role assignment
- [ ] Instructions and constraints
- [ ] Output format specification
- [ ] XML vs Markdown prompt formatting
- [ ] Common prompt failure modes

### 2.2 — Advanced Prompting Techniques

- [ ] Zero-shot prompting
- [ ] Few-shot prompting
- [ ] Chain-of-thought concepts
- [ ] ReAct prompting
- [ ] Self-consistency
- [ ] Selecting effective examples

### 2.3 — Prompt Chaining & Meta-Prompting

- [ ] Task decomposition
- [ ] Multi-step LLM pipelines
- [ ] Prompt chaining
- [ ] Meta-prompting
- [ ] Prompt caching

### 2.4 — Defensive Prompt Engineering

- [ ] Prompt injection
- [ ] Jailbreak resistance
- [ ] Output validation
- [ ] Retry-on-invalid patterns
- [ ] Testing prompt reliability

**Weekly project:** Structured data extraction pipeline for unstructured PDFs, emails and customer messages.

**Technologies:** Python, Pydantic, LLM APIs.

---

## Week 3 — Retrieval-Augmented Generation (RAG)

**Objective:** Build a complete RAG pipeline and understand how LLMs interact with external knowledge.

### 3.1 — RAG Fundamentals

- [ ] Retrieval-augmented generation
- [ ] Retrieve-then-generate architecture
- [ ] External knowledge integration
- [ ] RAG use cases and limitations
- [ ] RAG vs conventional LLM applications

### 3.2 — Embeddings

- [ ] Vector representations
- [ ] Semantic similarity
- [ ] Embedding dimensions
- [ ] Cosine similarity fundamentals
- [ ] OpenAI and Cohere embeddings
- [ ] BGE and Nomic embedding models
- [ ] Local embedding generation

### 3.3 — Vector Databases

- [ ] Vector storage and indexing
- [ ] Similarity search
- [ ] ChromaDB
- [ ] Qdrant
- [ ] Pinecone
- [ ] PostgreSQL with pgvector
- [ ] FAISS
- [ ] Vector database selection

### 3.4 — Document Chunking Strategies

- [ ] Fixed-size chunking
- [ ] Recursive character chunking
- [ ] Semantic chunking
- [ ] Sentence-based chunking
- [ ] Markdown-aware chunking
- [ ] Parent-child chunking
- [ ] Chunk size and overlap optimization

### 3.5 — Building an End-to-End RAG System

- [ ] Document ingestion
- [ ] Document parsing
- [ ] Chunking pipeline
- [ ] Embedding generation
- [ ] Vector storage
- [ ] Query processing
- [ ] Context retrieval
- [ ] Answer generation with citations
- [ ] Streamlit interface

**Weekly project:** Document Q&A application supporting PDF uploads and citation-based answers.

**Technologies:** LangChain, ChromaDB, Qdrant, FAISS, pgvector, BGE, Streamlit.

---

## Week 4 — Advanced RAG & Evaluation

**Objective:** Improve retrieval accuracy and systematically measure AI application quality.

### 4.1 — Hybrid Search

- [ ] Dense retrieval
- [ ] Sparse retrieval
- [ ] Keyword search
- [ ] BM25 algorithm
- [ ] Hybrid search architecture
- [ ] Reciprocal Rank Fusion (RRF)

### 4.2 — Reranking

- [ ] Bi-encoders vs cross-encoders
- [ ] Cohere Rerank
- [ ] BGE rerankers
- [ ] Relevance scoring
- [ ] Accuracy vs latency trade-offs

### 4.3 — Contextual Retrieval & Query Optimization

- [ ] Contextual retrieval
- [ ] Query rewriting
- [ ] HyDE (Hypothetical Document Embeddings)
- [ ] Query decomposition
- [ ] Multi-query retrieval

### 4.4 — RAG Evaluation

- [ ] RAGAS framework
- [ ] DeepEval
- [ ] Faithfulness
- [ ] Answer relevancy
- [ ] Context precision and recall
- [ ] Recall@K
- [ ] Golden datasets
- [ ] LLM-as-a-judge

### 4.5 — Building Advanced RAG v2

- [ ] Hybrid retrieval implementation
- [ ] Reranking integration
- [ ] Contextual retrieval
- [ ] Evaluation pipelines
- [ ] Baseline vs optimized performance
- [ ] Preparing an evaluation report

**Weekly project:** Advanced document Q&A system with hybrid search, reranking and measurable evaluation results. Publish an evaluation report with actual baseline and improved metrics.

**Technologies:** RAGAS, DeepEval, Qdrant, LangChain, BGE, Cohere.

---

## Week 5 — AI Agents & Tool Use

**Objective:** Build AI agents capable of interacting with external tools and executing multi-step tasks.

### 5.1 — Function Calling

- [ ] Tool calling fundamentals
- [ ] JSON Schema for tool definitions
- [ ] Function execution
- [ ] Parallel tool calls
- [ ] Handling tool responses
- [ ] External API integration

### 5.2 — ReAct Agent Pattern

- [ ] Reasoning and acting architecture
- [ ] Action-observation loops
- [ ] Tool selection
- [ ] Termination conditions
- [ ] Preventing infinite loops
- [ ] Agent failure handling

### 5.3 — Introduction to LangGraph

- [ ] LangChain vs LangGraph
- [ ] State graphs
- [ ] Nodes and edges
- [ ] Conditional routing
- [ ] Workflow execution
- [ ] Human-in-the-loop

### 5.4 — Agent Memory & State Management

- [ ] Short-term memory
- [ ] Long-term memory
- [ ] Conversation memory
- [ ] Entity memory
- [ ] Persistent state
- [ ] Checkpointers

### 5.5 — Building an Autonomous Research Agent

- [ ] Task planning
- [ ] Web search integration
- [ ] Information extraction
- [ ] Summarization
- [ ] Citation tracking
- [ ] Multi-step agent execution

**Weekly project:** Autonomous research agent that plans, searches, synthesizes information and produces cited answers.

**Technologies:** LangGraph, LangChain, LLM tool APIs.

---

## Week 6 — Multi-Agent Systems & MCP

**Objective:** Build coordinated agent workflows and standardized external tool integrations.

### 6.1 — Multi-Agent Architecture

- [ ] Single-agent vs multi-agent systems
- [ ] Supervisor pattern
- [ ] Swarm pattern
- [ ] Hierarchical agents
- [ ] Agent delegation and handoffs
- [ ] Agent coordination
- [ ] Multi-agent cost considerations
- [ ] CrewAI comparison

### 6.2 — Model Context Protocol (MCP)

- [ ] MCP architecture
- [ ] MCP hosts, clients and servers
- [ ] Tools, resources and prompts
- [ ] External system integration
- [ ] Connecting MCP servers to AI applications

### 6.3 — Building a Custom MCP Server

- [ ] MCP Python SDK
- [ ] Exposing APIs as tools
- [ ] Database integration
- [ ] Tool schemas
- [ ] Connecting and testing MCP clients

### 6.4 — Multi-Agent Workflow with MCP

- [ ] Planner agent
- [ ] Executor agent
- [ ] Reviewer agent
- [ ] Supervisor architecture
- [ ] MCP-based tool integration
- [ ] Inter-agent communication

**Weekly project:** Multi-agent system with a custom MCP server connected to an external API or database.

**Technologies:** LangGraph, MCP Python SDK, CrewAI.

---

## Week 7 — Observability, Guardrails & AI Security

**Objective:** Make AI systems reliable, secure, measurable and maintainable.

### 7.1 — AI Observability & Tracing

- [ ] LLM application tracing
- [ ] LangSmith
- [ ] Langfuse
- [ ] Logging prompts and responses safely
- [ ] Token usage monitoring
- [ ] Latency tracking
- [ ] Agent execution debugging

### 7.2 — Continuous Evaluation

- [ ] Custom evaluation harnesses
- [ ] LLM-as-a-judge patterns
- [ ] Automated regression testing
- [ ] Evaluation in CI/CD
- [ ] Quality monitoring

### 7.3 — Guardrails & Security

- [ ] OWASP Top 10 for LLM Applications
- [ ] Prompt injection prevention and mitigation
- [ ] PII detection and protection
- [ ] Output moderation
- [ ] Guardrails AI
- [ ] NeMo Guardrails
- [ ] Tool permission boundaries

### 7.4 — Cost & Latency Optimization

- [ ] Prompt caching
- [ ] Semantic caching
- [ ] Redis integration
- [ ] Model routing
- [ ] Request batching
- [ ] Streaming and perceived latency

**Weekly project:** Upgrade an existing AI agent with observability, automated evaluations, guardrails and cost monitoring.

**Technologies:** LangSmith, Langfuse, Redis, Guardrails AI, NeMo Guardrails, GitHub Actions.

---

## Week 8 — Deployment, Fine-Tuning & Capstone

**Objective:** Deploy a complete AI product and understand model customization techniques.

### 8.1 — FastAPI for AI Applications

- [ ] FastAPI architecture
- [ ] REST API development
- [ ] Asynchronous endpoints
- [ ] Streaming responses
- [ ] WebSocket integration
- [ ] Dependency injection
- [ ] LLM service abstraction

### 8.2 — Docker & Cloud Deployment

- [ ] Dockerfile creation
- [ ] Containerizing AI applications
- [ ] Environment variable management
- [ ] Hugging Face Spaces
- [ ] Render
- [ ] Railway
- [ ] Application deployment

### 8.3 — Fine-Tuning Fundamentals

- [ ] What fine-tuning does
- [ ] When to fine-tune
- [ ] Prompt engineering vs RAG vs fine-tuning
- [ ] Dataset preparation
- [ ] Model customization trade-offs

### 8.4 — LoRA Fine-Tuning

- [ ] Parameter-efficient fine-tuning (PEFT)
- [ ] LoRA fundamentals
- [ ] Unsloth
- [ ] Google Colab GPU environment
- [ ] Fine-tuning a small open-source model
- [ ] Comparing base and fine-tuned models

### 8.5 — Final Capstone Development

- [ ] End-to-end system integration
- [ ] React frontend or Streamlit UI
- [ ] FastAPI backend
- [ ] LLM integration
- [ ] Evaluation and monitoring
- [ ] Docker deployment
- [ ] Technical documentation

**Weekly project:** Fully deployed AI product with a working frontend, backend, evaluation pipeline and observability.

**Technologies:** FastAPI, React, Docker, Unsloth, Hugging Face, Google Colab, Render.

---

## Week 9 — AI Engineer Interview Preparation

**Objective:** Prepare for technical interviews and AI system design rounds.

### 9.1 — AI Engineer Interview Structure

- [ ] Technical screening
- [ ] Coding interviews
- [ ] Generative AI fundamentals
- [ ] Classical machine learning awareness
- [ ] Software engineering fundamentals
- [ ] Behavioural interviews

### 9.2 — Technical Interview Questions

- [ ] 10 LLM fundamentals questions
- [ ] 10 RAG and retrieval questions
- [ ] 10 agents and system design questions

### 9.3 — AI System Design

- [ ] Functional and non-functional requirements
- [ ] Architecture design
- [ ] Data flow
- [ ] Scalability
- [ ] Cost and latency constraints
- [ ] Component selection
- [ ] Engineering trade-offs
- [ ] Design a customer support RAG chatbot
- [ ] Design an AI code review agent

### 9.4 — Behavioural Interviews

- [ ] STAR framework
- [ ] Explaining AI engineering projects
- [ ] Discussing technical decisions
- [ ] Salary negotiation

**Weekly deliverable:** Complete technical interview question bank and two AI system design case studies.

---

## Week 10 — Portfolio & Career Preparation

**Objective:** Present AI engineering skills through demonstrable projects and technical documentation.

### 10.1 — AI Engineering Resume

- [ ] AI Engineer skill mapping
- [ ] Project descriptions
- [ ] Measurable engineering achievements
- [ ] GitHub README documentation

### 10.2 — Professional Portfolio

- [ ] LinkedIn profile optimization
- [ ] Technical portfolio development
- [ ] Publishing project demonstrations
- [ ] Writing technical articles
- [ ] Building in public

### 10.3 — Mock Interviews & Job Preparation

- [ ] Technical mock interview
- [ ] AI system design mock interview
- [ ] Project walkthrough
- [ ] Job search strategy
- [ ] 30-day application plan

**Weekly deliverable:** Complete AI engineering portfolio with deployed projects, documentation and interview preparation.

---

## AI Engineering Reference Architecture

```mermaid
flowchart TD
    A[Frontend: React / Streamlit] --> B[FastAPI Backend]
    B --> C[Validation and Guardrails]
    C --> D[AI Orchestration: LangGraph / LangChain]
    D --> E[RAG Pipeline]
    D --> F[LLM Gateway and Model Routing]
    D --> G[Agent Tools and MCP]
    E --> H[Vector DB: Qdrant / pgvector]
    F --> I[LLM Providers: Groq / Ollama]
    G --> J[Databases and External APIs]
    E -.-> K[Observability and Evaluation]
    F -.-> K
    G -.-> K
    K --> L[Langfuse / RAGAS / DeepEval / CI-CD]
```

## Capstone Projects

### Project 1 — AI Research Assistant

Production-oriented RAG system.

- [ ] Multiple document uploads
- [ ] Semantic and hybrid search
- [ ] Cross-document question answering
- [ ] Citation-based responses
- [ ] Reranking and contextual retrieval
- [ ] RAG evaluation dashboard
- [ ] FastAPI backend and frontend

**Stack:** Python, LangChain, Qdrant, RAGAS, FastAPI, React.

### Project 2 — Autonomous Multi-Agent System

AI-powered research and content generation workflow.

- [ ] Research agent
- [ ] Planning agent
- [ ] Content generation agent
- [ ] Reviewer agent
- [ ] Supervisor architecture
- [ ] Custom MCP server
- [ ] Persistent agent state
- [ ] Execution tracing and evaluation

**Stack:** Python, LangGraph, MCP, Langfuse, Redis.

### Project 3 — AI Interview Preparation Coach

Full-stack AI application for personalized interview preparation.

- [ ] Job description analysis
- [ ] Personalized interview questions
- [ ] Voice-based answers
- [ ] Speech-to-text integration
- [ ] AI-generated feedback
- [ ] Structured evaluation and scoring
- [ ] Streaming responses
- [ ] Cloud deployment

**Stack:** FastAPI, React, PostgreSQL, LLM APIs, Pydantic, Docker.

---

## Complete Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python, TypeScript |
| LLM providers | Groq, OpenAI, Anthropic, Gemini |
| Local LLMs | Ollama |
| Open-source / open-weight models | Hugging Face, Llama, Qwen, Mistral |
| Structured outputs | Pydantic |
| API resilience | Tenacity |
| Embeddings | BGE, Nomic, OpenAI, Cohere |
| Vector databases | ChromaDB, Qdrant, Pinecone, pgvector, FAISS |
| AI frameworks | LangChain, LangGraph, LlamaIndex |
| Multi-agent systems | LangGraph, CrewAI |
| Tool integration | MCP, Function Calling |
| Evaluation | RAGAS, DeepEval |
| Observability | Langfuse, LangSmith |
| Security | OWASP LLM Top 10, Guardrails AI, NeMo Guardrails |
| Caching | Redis |
| Backend | FastAPI |
| Frontend | React, Streamlit, Gradio |
| Fine-tuning | LoRA, Unsloth |
| Containerization | Docker |
| CI/CD | GitHub Actions |
| Deployment | Render, Railway, Hugging Face Spaces |

## Expected Learning Outcomes

- [ ] Build reliable multi-provider LLM applications
- [ ] Implement asynchronous and streaming LLM APIs
- [ ] Design production-grade prompts and structured outputs
- [ ] Build RAG systems from scratch
- [ ] Implement hybrid search and reranking
- [ ] Evaluate AI systems using measurable metrics
- [ ] Build autonomous AI agents
- [ ] Develop custom MCP servers
- [ ] Design multi-agent architectures
- [ ] Implement AI observability and security
- [ ] Perform basic LLM fine-tuning
- [ ] Deploy full-stack AI applications
- [ ] Design scalable AI systems
- [ ] Explain AI engineering concepts in technical interviews

---

**Note:** The roadmap retains all 44 lessons from the supplied syllabus. Creator branding, marketing, YouTube production guidance and unsupported hiring claims have been removed. The suggested technology stack is retained; current model availability and free-tier limits have not been independently verified. The learning-hour estimate is a planning target rather than a guarantee.
