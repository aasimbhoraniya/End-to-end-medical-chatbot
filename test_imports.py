#!/usr/bin/env python3
"""
Test script to verify that the helper modules can be imported correctly.
"""

try:
    # Test basic imports
    print("Testing basic imports...")
    import os
    from dotenv import load_dotenv
    load_dotenv()
    print("[OK] dotenv import successful")

    # Test environment variables
    openai_key = os.environ.get('OPENAI_API_KEY')
    pinecone_key = os.environ.get('PINECONE_API_KEY')
    print(f"[OK] OpenAI key loaded: {'Yes' if openai_key else 'No'}")
    print(f"[OK] Pinecone key loaded: {'Yes' if pinecone_key else 'No'}")

    # Test helper module import (without actually calling functions)
    print("Testing helper module import...")
    from src.helper import load_pdf_file, text_split, download_hugging_face_embeddings
    print("[OK] Helper module import successful")

    print("\n🎉 All basic imports working correctly!")
    print("The module structure has been fixed.")

except ImportError as e:
    print(f"❌ Import error: {e}")
except Exception as e:
    print(f"❌ Other error: {e}")