from sentence_transformers import SentenceTransformer,util

# Load a lightweight local embedding model (384 dimensions)
model = SentenceTransformer("all-MiniLM-L6-v2")

t1 = "I love you"
t2 = "cat eat fish"

# Generate a normalized vector (length = 1.0, good for cosine similarity via dot product)
embeddings = model.encode([t1, t2], normalize_embeddings=True)
similarity = util.cos_sim(embeddings[0], embeddings[1]).item()

print("Shape:", embeddings.shape)        # (384,)
# print("First 10 values:", embedding[:10])
print(f"Text 1: {t1}")
print(f"Text 2: {t2}")
print(f"Cosine Similarity: {similarity:.4f}")