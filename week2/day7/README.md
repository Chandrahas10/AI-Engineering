# ReAct (Reason + Act) in AI Engineering

**ReAct** stands for **Reason + Act**. It is an agentic prompting and execution pattern where an LLM alternates between **reasoning** (deciding what it knows, what is missing, and what to do next) and **acting** (calling an external tool, API, database, or code function, observing the output, and reasoning again until it can give a final answer).

---

## Why ReAct Matters in AI Engineering

A standard LLM call (`prompt -> response`) relies only on weights learned during training and whatever context you put in the prompt. That causes two common problems:
1. **Hallucination:** Guessing facts, live data, or calculations instead of looking them up.
2. **No external execution:** Unable to query an API, search files, run code, or check a database on its own.

**Chain-of-Thought (CoT)** helps the model reason step-by-step, while **Tool Calling** lets the model invoke functions. **ReAct combines both into a closed feedback loop**:

```text
User Prompt
   │
   ▼
┌──────────────────────────────┐
│ 1. Thought (Reason)          │◄──────────────────┐
│    What do I need to check?  │                   │
└──────────────┬───────────────┘                   │
               │                                   │
               ▼                                   │
┌──────────────────────────────┐                   │
│ 2. Action (Tool Call)        │                   │
│    e.g., search_docs(query)  │                   │
└──────────────┬───────────────┘                   │
               │                                   │
               ▼                                   │
┌──────────────────────────────┐                   │
│ 3. Observation (Tool Output) │───────────────────┘
│    Real data returned by app │   (Loop until ready)
└──────────────┬───────────────┘
               │
               ▼
┌──────────────────────────────┐
│ 4. Final Answer              │
│    Grounded in observations  │
└──────────────────────────────┘