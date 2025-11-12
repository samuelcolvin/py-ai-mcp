from typing import cast

import logfire
from fastmcp import FastMCP
from rank_bm25 import BM25Okapi

import faqs

mcp = FastMCP('Py AI FAQs')
logfire.configure(service_name='pyai-mcp')
logfire.instrument_mcp()


bm25 = BM25Okapi([doc.split(' ') for doc in faqs.faqs])


@mcp.tool
def search_faqs(query: str) -> str:
    tokenized_query = query.split(' ')
    logfire.info(f'{tokenized_query=}')
    docs = cast(
        str,
        bm25.get_top_n(tokenized_query, faqs.faqs, n=2),  # pyright: ignore[reportUnknownMemberType]
    )
    return '\n\n'.join(docs)


if __name__ == '__main__':
    mcp.run(transport='streamable-http', port=8001)
