from openai import OpenAI
import numpy as np


client = OpenAI()


def get_embedding(text: str):
    response = client.embeddings.create(
        model="text-embedding-3-small",
        input=text,
    )
    return np.array(response.data[0].embedding)


def anonymize_resume(text: str):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a parsing assistant that anonymizes resumes. Remove personal identifiers such as name, gender, school, email, phone, address, but keep skills and experience."},
            {"role": "user", "content": text},
        ],
    )
    return response.choices[0].message.content


def execute(description: str, files: list):
    description_embedding = get_embedding(description)
    results = []

    for i, file in enumerate(files):
        text = file.read().decode("utf-8")
        anonymized_data = anonymize_resume(text) 
        anonymized_embedding = get_embedding(anonymized_data)

        similarity = np.dot(description_embedding, anonymized_embedding)
        normalizer = np.linalg.norm(description_embedding) * np.linalg.norm(anonymized_embedding)

        cosine_similarity_score = similarity / normalizer
        results.append({
            "name": f"Candidate {i + 1}",
            "score": cosine_similarity_score,
            "file_content": text,
        })

    return results
