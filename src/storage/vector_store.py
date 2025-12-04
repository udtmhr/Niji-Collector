import chromadb
import logging
import os

logger = logging.getLogger(__name__)

class VectorStore:
    def __init__(self, collection_name="nijisanji_news"):
        self.client = chromadb.PersistentClient(path="chroma_db")
        self.collection = self.client.get_or_create_collection(name=collection_name)

    def add_item(self, item):
        """
        Add a news item to the vector store.
        """
        try:
            # Create a rich document string
            document = f"Title: {item['title']}\nDate: {item['date']}\nSource: {item['source']}\nContent: {item.get('content', '')}"
            
            self.collection.add(
                documents=[document],
                metadatas=[{
                    "title": item['title'],
                    "date": item['date'],
                    "url": item['url'],
                    "source": item['source']
                }],
                ids=[item['url']] # Use URL as unique ID
            )
            logger.info(f"Added item to vector store: {item['title']}")
        except Exception as e:
            logger.error(f"Error adding item to vector store: {e}")

    def query(self, query_text, n_results=3):
        """
        Query the vector store for relevant items.
        """
        try:
            results = self.collection.query(
                query_texts=[query_text],
                n_results=n_results
            )
            return results
        except Exception as e:
            logger.error(f"Error querying vector store: {e}")
            return None
