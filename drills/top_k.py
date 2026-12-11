def top_k(values: list, k: int):
    return sorted(range(len(values)), key=lambda i: values[i], reverse=True)[:k]
