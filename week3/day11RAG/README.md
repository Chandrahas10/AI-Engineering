Minimal Rule-Based RAG with Groq

A lightweight Python script demonstrating **Retrieval-Augmented Generation (RAG)** using a local Python dictionary as a knowledge base, keyword matching for retrieval, and the **Groq** chat completions API to generate a grounded response.

## How It Works

1. **Environment Setup:** Loads `GROQ_API_KEY` from a `.env` file via `python-dotenv` and initializes the `Groq` client using model `openai/gpt-oss-120b`.
2. **Knowledge Base (`knowledge_base`):** Stores structured facts keyed by topic (`"age"` and `"skill"`).
3. **Retrieval (`retrival_info`):** Lowercases the user question and checks for keywords (`"age"`, `"skill"`) to assemble matching context strings.
4. **Generation (`ask_llm`):** Passes the retrieved context inside the system prompt with instructions to stay concise, avoid hallucination, and rely only on the provided context.

## WHat is RAG
Retrieval-Augmented Generation (RAG) gives a Large Language Model (LLM) external, up-to-date, or private facts at query time instead of forcing it to rely only on training weights.

Instead of asking a model to guess from memory, RAG runs two stages:

Retrieval: Fetch relevant snippets from a knowledge source (documents, databases, dictionaries, or vector indexes) matching the user's question.

Augmentation & Generation: Inject those retrieved snippets into the system/user prompt and instruct the LLM to answer grounded in that context.

## Why RAG Matters (and How Your Script Relates)
Reduces hallucinations: Grounding responses in explicit context keeps the model tied to provided facts.

Keeps data fresh without retraining: Updating a knowledge base takes seconds compared to fine-tuning a model.

Your script is a minimal rule-based RAG prototype: knowledge_base acts as the data store, retrival_info(question) acts as a keyword-based retriever, and ask_llm(question) injects that context into a Groq chat completion call.


# about this code 
In this RAG is implementing on the rigid logic . 
when it search the specific keywords its shows the output. 
if there is meaning of sentence is same but using different words its not showing the answer. 
to achieve this we have to learn the embedding system 
