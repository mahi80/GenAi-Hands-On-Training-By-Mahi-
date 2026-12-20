# Week 2: RAG and knowledge graphs

**By Friday:** the Copilot answers from the support knowledge base, cites the chunks it used, and says so when it has no evidence.

| Day | Learn | Build | Break-it demo |
| --- | --- | --- | --- |
| 6 | Loading, chunking strategies, embeddings, pgvector | Ingest the knowledge base into PostgreSQL | A chunk boundary that splits the answer in two |
| 7 | Hybrid search (keyword plus vector), metadata filters, reranking | Hybrid retriever with a reranker | Vector search missing an exact error code |
| 8 | Context assembly, citations, refusing without evidence, caching | `/answer` endpoint with citations | A confident answer with no supporting chunk |
| 9 | GraphRAG: entities, relations, graph plus vector retrieval | Product and issue graph in GraphBuilder; multi-hop questions | A two-hop question flat RAG cannot answer |
| 10 | Golden sets, hit rate and MRR, faithfulness checks, evals in CI | Eval suite that runs in GitHub Actions | A prompt tweak that silently lowers retrieval quality |

## Learning outcomes

- Choose a chunking strategy and defend it with numbers.
- Combine keyword and vector search, then rerank.
- Cite sources and refuse when the evidence is missing.
- Use a knowledge graph where flat retrieval fails.
- Measure retrieval and faithfulness, and block regressions in CI.

## Tools this week

- Docker Compose runs PostgreSQL with pgvector from Day 6.
- GraphBuilder on Day 9.

## Friday

- **Scoreboard:** retrieval hit rate on a shared golden set, updated by the pipeline.
- **Quiz 2** and **interview round 2:** design a RAG assistant for a large document set.
