import hashlib

from .extractors.pdf_extractor import extract_pdf


def compute_hash(file_bytes):
    return hashlib.sha256(file_bytes).hexdigest()


async def run_pipeline(file_path: str, source_type: str):
    print(f"Running pipeline for: {file_path}, type: {source_type}")

    # 🔹 Route based on type
    if source_type == "pdf":
        pages = extract_pdf(file_path)
    else:
        raise ValueError(f"Unsupported source type: {source_type}")

    # 🔹 Chunking (simple for now)
    all_chunks = []

    for page in pages:
        text = page.content

        chunks = [
            text[i:i+500]
            for i in range(0, len(text), 500)
        ]

        all_chunks.extend(chunks)

    print(f"Total chunks created: {len(all_chunks)}")

    return all_chunks
