class QueryProcessor:

    async def expand_query(self, query: str):
        return [
            query,
            f"explain {query}",
            f"{query} details"
        ]

    def extract_metadata_filters(self, query: str):
        filters = {}
        if "2023" in query:
            filters["year"] = 2023
        return filters

    def classify_query(self, query: str):
        if "how" in query:
            return "procedural"
        return "factual"
    