
import os
from pathlib import Path
import re

def get_book_content(docs_path: str):
    """
    Reads all markdown files from the docusaurus docs directory,
    chunks the text, and returns a list of dictionaries with metadata.
    """
    chunks = []
    for root, _, files in os.walk(docs_path):
        for file in files:
            if file.endswith(".md") or file.endswith(".mdx"):
                file_path = Path(root) / file
                with open(file_path, "r", encoding="utf-8") as f:
                    content = f.read()
                    
                # Extract title from frontmatter
                frontmatter_match = re.search(r"---(.*?)---", content, re.DOTALL)
                title = ""
                if frontmatter_match:
                    frontmatter = frontmatter_match.group(1)
                    title_match = re.search(r"title:\s*'(.*?)'", frontmatter)
                    if title_match:
                        title = title_match.group(1)

                # Simple chunking by paragraph
                paragraphs = content.split("\n\n")
                for i, para in enumerate(paragraphs):
                    if para.strip():
                        chunks.append({
                            "id": f"{file_path}-{i}",
                            "text": para,
                            "metadata": {
                                "source": str(file_path),
                                "title": title,
                            }
                        })
    return chunks
