#!/usr/bin/env python3
"""
Setup script for RAG-enhanced Domain Expert Agent

This script indexes the ReScript Euler Dashboard repository
and creates a persistent vector database for the Domain Expert.
"""

import os
import sys
from pathlib import Path
from typing import List, Dict, Any
import json

# Check if required packages are installed
try:
    import chromadb
except ImportError:
    print("❌ chromadb not installed. Run: pip install chromadb")
    sys.exit(1)

try:
    from sentence_transformers import SentenceTransformer
except ImportError:
    print("❌ sentence-transformers not installed. Run: pip install sentence-transformers")
    sys.exit(1)

# Configuration
REPO_PATH = Path(os.getenv('FRONTEND_REPO_PATH', '/Users/abhishek.kumar.004/Desktop/Rscript_Euler_Dashboard/rescript-euler-dashboard'))
CHROMA_DIR = Path('./final/chroma_db')
FEEDBACK_DIR = Path('./final/feedback_db')
CHROMA_COLLECTION = 'rescript_euler_dashboard'

# File extensions to index
EXTENSIONS = {'.res', '.resi', '.js', '.ts', '.tsx', '.json', '.md'}

def list_source_files(root: Path) -> List[Path]:
    """Find all source files in the repository"""
    files = []
    exclude_dirs = {'node_modules', '.git', 'build', 'dist', '__pycache__'}

    for path in root.rglob('*'):
        # Skip excluded directories
        if any(ex in path.parts for ex in exclude_dirs):
            continue

        if path.is_file() and path.suffix.lower() in EXTENSIONS:
            files.append(path)

    return files

def extract_metadata(file_path: Path, repo_root: Path) -> Dict[str, Any]:
    """Extract metadata from file"""
    relative_path = file_path.relative_to(repo_root)

    # Determine module from path
    parts = relative_path.parts
    module = parts[0] if len(parts) > 0 else 'root'

    # Determine file type
    file_type = 'code'
    if 'component' in str(file_path).lower():
        file_type = 'component'
    elif 'page' in str(file_path).lower() or 'screen' in str(file_path).lower():
        file_type = 'page'
    elif 'util' in str(file_path).lower() or 'helper' in str(file_path).lower():
        file_type = 'utility'
    elif file_path.suffix == '.md':
        file_type = 'documentation'

    return {
        'path': str(relative_path),
        'module': module,
        'file_type': file_type,
        'language': file_path.suffix[1:],  # Remove dot
        'filename': file_path.name
    }

def chunk_code(content: str, file_path: Path, metadata: Dict[str, Any]) -> List[Dict[str, Any]]:
    """
    Chunk code into meaningful segments

    For ReScript/JS/TS: chunk by functions, components, or ~500 line chunks
    """
    chunks = []
    lines = content.split('\n')

    # Simple chunking: 50 lines with 10 line overlap
    chunk_size = 50
    overlap = 10

    for i in range(0, len(lines), chunk_size - overlap):
        chunk_lines = lines[i:i + chunk_size]
        chunk_text = '\n'.join(chunk_lines)

        if chunk_text.strip():
            chunk_metadata = metadata.copy()
            chunk_metadata['chunk_index'] = i // (chunk_size - overlap)
            chunk_metadata['start_line'] = i + 1
            chunk_metadata['end_line'] = min(i + chunk_size, len(lines))

            chunks.append({
                'content': chunk_text,
                'metadata': chunk_metadata
            })

    return chunks

def index_repository(repo_path: Path, chroma_dir: Path):
    """Index the entire repository into Chroma vector DB"""

    print(f"\n{'='*80}")
    print(f"INDEXING REPOSITORY: {repo_path}")
    print(f"{'='*80}\n")

    # Create directories
    chroma_dir.mkdir(parents=True, exist_ok=True)

    # Find all source files
    print("📁 Finding source files...")
    files = list_source_files(repo_path)
    print(f"   Found {len(files)} files to index\n")

    # Initialize embedding model (local, no API needed)
    print("🤖 Loading embedding model (sentence-transformers)...")
    model = SentenceTransformer('all-MiniLM-L6-v2')
    print("   ✅ Model loaded\n")

    # Initialize Chroma client (new API)
    print("💾 Initializing vector database...")
    client = chromadb.PersistentClient(path=str(chroma_dir))

    # Create or reset collection
    try:
        client.delete_collection(CHROMA_COLLECTION)
    except:
        pass

    collection = client.create_collection(
        name=CHROMA_COLLECTION,
        metadata={"description": "ReScript Euler Dashboard codebase"}
    )
    print(f"   ✅ Collection '{CHROMA_COLLECTION}' created\n")

    # Process files and create chunks
    print("📝 Processing files and creating embeddings...")
    all_chunks = []
    total_chunks = 0

    for i, file_path in enumerate(files, 1):
        try:
            content = file_path.read_text(encoding='utf-8')
        except Exception as e:
            print(f"   ⚠️  Skipping {file_path.name}: {e}")
            continue

        metadata = extract_metadata(file_path, repo_path)
        chunks = chunk_code(content, file_path, metadata)
        all_chunks.extend(chunks)
        total_chunks += len(chunks)

        if i % 50 == 0:
            print(f"   Processed {i}/{len(files)} files ({total_chunks} chunks)...")

    print(f"\n   ✅ Created {total_chunks} chunks from {len(files)} files\n")

    # Add to vector database in batches
    print("🔄 Adding embeddings to vector database...")
    batch_size = 100

    for i in range(0, len(all_chunks), batch_size):
        batch = all_chunks[i:i + batch_size]

        # Prepare batch data
        ids = [f"chunk_{i+j}" for j in range(len(batch))]
        documents = [chunk['content'] for chunk in batch]
        metadatas = [chunk['metadata'] for chunk in batch]

        # Generate embeddings
        embeddings = model.encode(documents, show_progress_bar=False).tolist()

        # Add to collection
        collection.add(
            ids=ids,
            embeddings=embeddings,
            documents=documents,
            metadatas=metadatas
        )

        print(f"   Added batch {i//batch_size + 1}/{(len(all_chunks) + batch_size - 1)//batch_size}")

    # Data is automatically persisted with PersistentClient
    print("\n💾 Data automatically persisted to disk...")
    print(f"   ✅ Vector database saved to: {chroma_dir}\n")

    # Create summary
    summary = {
        'total_files': len(files),
        'total_chunks': total_chunks,
        'repo_path': str(repo_path),
        'indexed_at': str(Path.ctime(chroma_dir)),
        'collection_name': CHROMA_COLLECTION
    }

    summary_file = chroma_dir / 'index_summary.json'
    summary_file.write_text(json.dumps(summary, indent=2))

    print(f"{'='*80}")
    print(f"✅ INDEXING COMPLETE!")
    print(f"{'='*80}")
    print(f"   Files indexed: {summary['total_files']}")
    print(f"   Code chunks: {summary['total_chunks']}")
    print(f"   Vector DB: {chroma_dir}")
    print(f"   Summary: {summary_file}")
    print(f"{'='*80}\n")

    return summary

def setup_feedback_database(feedback_dir: Path):
    """Create feedback database for storing agent learning"""
    feedback_dir.mkdir(parents=True, exist_ok=True)

    feedback_db = {
        'selector_recommendations': {},
        'flow_validations': {},
        'completeness_checks': {},
        'created_at': str(Path.ctime(feedback_dir))
    }

    feedback_file = feedback_dir / 'feedback.json'
    feedback_file.write_text(json.dumps(feedback_db, indent=2))

    print(f"✅ Feedback database created at: {feedback_file}\n")

    return feedback_db

def main():
    """Main setup function"""
    print("\n" + "="*80)
    print("DOMAIN EXPERT RAG SETUP")
    print("="*80 + "\n")

    # Check if repo exists
    if not REPO_PATH.exists():
        print(f"❌ Repository not found at: {REPO_PATH}")
        print(f"   Please set FRONTEND_REPO_PATH environment variable")
        sys.exit(1)

    print(f"✅ Repository found: {REPO_PATH}\n")

    # Index repository
    summary = index_repository(REPO_PATH, CHROMA_DIR)

    # Setup feedback database
    feedback_db = setup_feedback_database(FEEDBACK_DIR)

    print("="*80)
    print("🎉 SETUP COMPLETE!")
    print("="*80)
    print("\nThe Domain Expert now has:")
    print(f"  ✅ {summary['total_chunks']} indexed code chunks")
    print(f"  ✅ Persistent vector database (survives restarts)")
    print(f"  ✅ Feedback loop database (learns from experience)")
    print("\nNext steps:")
    print("  1. The enhanced Domain Expert will use RAG for consultations")
    print("  2. It will learn from successful/failed recommendations")
    print("  3. Knowledge persists across laptop restarts")
    print("\nTo update the index after repo changes:")
    print("  python3 setup_domain_expert_rag.py")
    print("="*80 + "\n")

if __name__ == '__main__':
    main()
