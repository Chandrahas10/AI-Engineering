```markdown
# Text Similarity with Sentence Embeddings

This project demonstrates what **embeddings** are and how they measure semantic similarity between two strings using `SentenceTransformer` (`all-MiniLM-L6-v2`) and cosine similarity.

## What Is an Embedding?

An **embedding** is a numerical representation of real-world data—such as text, images, audio, or user behavior—compressed into a list of numbers called a **vector** (for example, `[0.12, -0.84, 0.45, ...]`).

Instead of storing raw words or pixels, an embedding maps underlying **meaning and context** into coordinates inside a multi-dimensional mathematical space.

### Why Embeddings Are Used

Computers process numbers rather than raw language or visual nuance. Exact keyword or character matching often misses synonyms (like *"dog"* and *"puppy"*) or context differences (like *"river bank"* vs. *"savings bank"*).

* **Semantic Understanding:** Texts with similar meanings sit closer together in vector space; unrelated texts sit farther apart.
* **Dimensionality Reduction:** Rich inputs are compressed into a fixed-size numerical vector (such as `384` dimensions in `all-MiniLM-L6-v2`) that is compact and fast to compare.
* **Mathematical Reasoning:** Because meaning is represented geometrically, systems can measure closeness using math such as **cosine similarity**.

### Where Embeddings Are Used

* **Semantic Search & RAG:** Retrieving relevant passages by meaning rather than exact keywords.
* **Recommendation Systems:** Matching users and items (movies, music, products) with similar vector profiles.
* **Classification & Clustering:** Grouping documents, tickets, or articles by topic.
* **Anomaly & Fraud Detection:** Spotting outliers that fall far from normal behavior clusters.
* **Multimodal & Image Search:** Aligning text and images in a shared vector space for cross-modal search.

---

## How the Code Works

```python
from sentence_transformers import SentenceTransformer, util

# Load a lightweight local embedding model (384 dimensions)
model = SentenceTransformer("all-MiniLM-L6-v2")

t1 = "I love you"
t2 = "cat eat fish"

# Generate normalized embeddings (unit length = 1.0)
embeddings = model.encode([t1, t2], normalize_embeddings=True)
similarity = util.cos_sim(embeddings[0], embeddings[1]).item()

print("Shape:", embeddings.shape)
# print("First 10 values:", embedding[:10])
print(f"Text 1: {t1}")
print(f"Text 2: {t2}")
print(f"Cosine Similarity: {similarity:.4f}")
```

### Step-by-Step Breakdown

1. **Import `SentenceTransformer` and `util`:** Loads the embedding model class and `util.cos_sim` for computing cosine similarity.
2. **Load `all-MiniLM-L6-v2`:** Initializes a compact sentence-embedding model that outputs `384`-dimensional vectors per input string.
3. **Define Input Strings (`t1` and `t2`):** Sets `"I love you"` and `"cat eat fish"` as the two texts to compare.
4. **Encode with `normalize_embeddings=True`:** Converts `[t1, t2]` into a `2 x 384` NumPy array (`embeddings`), scaling each vector to unit length (`1.0`).
5. **Compute Cosine Similarity:** `util.cos_sim(embeddings[0], embeddings[1])` compares the angle between both vectors, and `.item()` extracts the scalar similarity score as a standard Python float.
6. **Print Results:** Outputs `embeddings.shape` (`(2, 384)`), both strings, and the formatted cosine similarity score (`:.4f`).

### Expected Behavior

Because `"I love you"` and `"cat eat fish"` address completely different topics, their cosine similarity score is low (close to `0`). Similar sentences produce scores closer to `1`.

```