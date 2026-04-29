import tiktoken

enc = tiktoken.get_encoding("cl100k_base")


def assemble_context(chunks, max_tokens=4000):
    context = ""
    total = 0

    for c in chunks:
        tokens = len(enc.encode(c.content))

        if total + tokens > max_tokens:
            break

        context += c.content + "\n"
        total += tokens

    return context
