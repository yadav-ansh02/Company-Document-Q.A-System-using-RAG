# this project logic is same as 'mini_project.py' 
from google import genai
import numpy as np 

client = genai.Client()

# 1.Load company document
file_path = "company_document.txt"    # (OR) file_path = "documents/company_document.txt  

question = "What is the process for resignation from the comapany"

with open(file_path, "r", encoding="utf-8") as file:
    company_document = file.read()

print("Document loaded successfully!")
print(company_document[:1000])

# 2.Convert the document into chunks 
def chunk_text(text, chunk_size=500, overlap=50):

    words = text.split()
    chunks = []
    step = chunk_size - overlap
    for i in range(0, len(words), step):

        chunk = " ".join(words[i:i + chunk_size])

        if chunk:
            chunks.append(chunk)

    return chunks


all_chunks = chunk_text(
    company_document,
    chunk_size=500,
    overlap=50
)

print("Total chunks:", len(all_chunks))

# 3.Generate embeddings
docs_vectors = []

for chunk in all_chunks:

    result = client.models.embed_content(
        model="gemini-embedding-001",
        contents=chunk
    )
    docs_vectors.append(result.embeddings[0].values)

print("Total embeddings:", len(docs_vectors))

# 4. Generate question embeddings
result2 = client.models.embed_content(
    model="gemini-embedding-001",
    contents=question
)
question_vector = result2.embeddings[0].values

# 5. Cosine similarity 
def cosine_similarity(a,b): 
    a = np.array(a)
    b = np.array(b)
    return np.dot(a,b)/(np.linalg.norm(a)*np.linalg.norm(b))

scores =[]
for i in docs_vectors: 
    score = cosine_similarity(i,question_vector)
    scores.append(score)

# 6. Retrieve best document
best_index = np.argmax(scores)
best_document = all_chunks[best_index]
#print("Best doument\n",best_document)

prompt = f"""generate answer based on best document,
best document{best_document},
question{question}"""

# 7. Send prompt to LLM
response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents=prompt
)
print(response.text)