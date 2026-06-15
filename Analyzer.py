def analyze_text(text):
    """Performs a foundational linguistic analysis on the provided text."""
    if not text.strip():
        return {"words": 0, "unique_words": 0, "characters": 0}

    # Clean and split the text into individual words
    words = text.lower().split()
    unique_words = set(words)
    char_count = len(text)

    return {
        "words": len(words),
        "unique_words": len(unique_words),
        "characters": char_count
    }

if __name__ == "__main__":
    print("--- Text Analysis Engine Initialized ---")
    
    # A sample linguistic passage for demonstration
    sample_passage = "The study of syntax and language structure reveals fascinating patterns in data."
    
    print(f"\nAnalyzing Sample Passage:\n\"{sample_passage}\"")
    
    results = analyze_text(sample_passage)
    
    print("\n--- Analysis Results ---")
    print(f"Total Word Count: {results['words']}")
    print(f"Unique Vocabulary Count: {results['unique_words']}")
    print(f"Total Character Count (including spaces): {results['characters']}")
