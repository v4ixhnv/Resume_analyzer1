import fitz  # PyMuPDF
import io

def extract_text_from_pdf(content: bytes) -> str:
    """
    Extracts text from a given PDF byte stream.
    
    Args:
        content (bytes): The bytes content of the PDF file.
        
    Returns:
        str: The extracted plain text from the PDF.
    """
    text_content = []
    
    # Process the PDF using PyMuPDF from the raw byte stream
    try:
        with fitz.open(stream=content, filetype="pdf") as doc:
            for page_num in range(len(doc)):
                page = doc.load_page(page_num)
                # We use generic text extraction logic
                page_text = page.get_text("text") 
                text_content.append(page_text)
                
        return "\n".join(text_content)
        
    except Exception as e:
        raise ValueError(f"Failed to process PDF file: {str(e)}")
