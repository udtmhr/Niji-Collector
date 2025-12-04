from difflib import SequenceMatcher

class Deduplicator:
    def __init__(self, similarity_threshold=0.8):
        self.similarity_threshold = similarity_threshold

    def is_similar(self, text1, text2):
        return SequenceMatcher(None, text1, text2).ratio() > self.similarity_threshold

    def deduplicate(self, items, key='title'):
        """
        Deduplicate a list of dictionaries based on a specific key.
        """
        unique_items = []
        seen_texts = []

        for item in items:
            text = item.get(key, "")
            is_duplicate = False
            for seen_text in seen_texts:
                if self.is_similar(text, seen_text):
                    is_duplicate = True
                    break
            
            if not is_duplicate:
                unique_items.append(item)
                seen_texts.append(text)
        
        return unique_items
