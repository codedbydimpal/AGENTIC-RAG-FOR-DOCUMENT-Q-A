"""Enhanced Streamlit UI for Agentic RAG System"""

import streamlit as st
from pathlib import Path
import sys
import time
from datetime import datetime
import logging

sys.path.append(str(Path(__file__).parent))

from src.config.config import config
from src.document_ingestion.document_processor import DocumentProcessor
from src.vectorstore.vectorstore import VectorStore
from src.graph_builder.graph_builder import GraphBuilder

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Page configuration
st.set_page_config(
    page_title="🤖 Document RAG System",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main { padding: 2rem; }
    .stButton > button {
        width: 100%;
        background: linear-gradient(90deg, #4CAF50, #45a049);
        color: white;
        font-weight: bold;
        border: none;
        padding: 0.75rem;
        border-radius: 8px;
        transition: all 0.3s ease;
    }
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 8px rgba(0,0,0,0.2);
    }
    .answer-box {
        background: #f0f8ff;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 4px solid #4CAF50;
        margin: 1rem 0;
    }
    .metric-card {
        background: white;
        padding: 1rem;
        border-radius: 8px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    </style>
""", unsafe_allow_html=True)

def init_session_state():
    """Initialize session state variables"""
    defaults = {
        'rag_system': None,
        'initialized': False,
        'history': [],
        'num_chunks': 0,
        'last_updated': None,
        'total_queries': 0
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value

@st.cache_resource
def initialize_rag(use_cache: bool = True):
    """Initialize RAG system with optional caching"""
    try:
        with st.spinner("🔄 Initializing system..."):
            doc_processor = DocumentProcessor(
                chunk_size=config.CHUNK_SIZE,
                chunk_overlap=config.CHUNK_OVERLAP
            )
            vector_store = VectorStore()
            
            # Try loading cached vectorstore
            if use_cache and vector_store.load():
                st.info("📦 Loaded cached vector store")
                num_chunks = "cached"
            else:
                # Process documents
                urls = config.DEFAULT_URLS
                st.info(f"📄 Processing {len(urls)} URLs...")
                documents = doc_processor.process_urls(urls)
                vector_store.create_vectorstore(documents)
                vector_store.save()
                num_chunks = len(documents)
                st.success(f"✅ Created {num_chunks} document chunks")
            
            # Build graph
            llm = config.get_llm()
            graph_builder = GraphBuilder(
                retriever=vector_store.get_retriever(k=config.TOP_K_DOCS),
                llm=llm
            )
            graph_builder.build()
            
            logger.info("RAG system initialized successfully")
            return graph_builder, num_chunks
    except Exception as e:
        logger.error(f"Initialization failed: {str(e)}")
        st.error(f"❌ Initialization failed: {str(e)}")
        return None, 0

def main():
    """Main application"""
    init_session_state()
    
    # Sidebar
    with st.sidebar:
        st.title("⚙️ Settings")
        
        st.markdown("### 📊 System Status")
        if st.session_state.initialized:
            st.success("✅ System Ready")
            col1, col2 = st.columns(2)
            with col1:
                st.metric("Chunks", st.session_state.num_chunks)
            with col2:
                st.metric("Queries", st.session_state.total_queries)
            
            if st.session_state.last_updated:
                st.caption(f"Updated: {st.session_state.last_updated}")
        else:
            st.warning("⏳ Initializing...")
        
        st.markdown("---")
        
        st.markdown("### 🔧 Options")
        use_cache = st.checkbox("Use Cached Data", value=True, 
                                help="Load previously processed documents")
        
        if st.button("🔄 Reinitialize System", help="Clear cache and reload"):
            st.cache_resource.clear()
            st.session_state.initialized = False
            st.session_state.history = []
            st.session_state.total_queries = 0
            st.rerun()
        
        if st.session_state.history:
            if st.button("🗑️ Clear History"):
                st.session_state.history = []
                st.rerun()
        
        st.markdown("---")
        st.markdown("### 📚 About")
        st.info(
            "**Document RAG System**\n\n"
            "This RAG system combines:\n"
            "- 📄 Document retrieval (FAISS)\n"
            "- 🤖 ReAct agent\n"
            "- 🌐 Wikipedia integration\n"
            "- 🔀 LangGraph workflow"
        )
        
        st.markdown("---")
        st.markdown("### ⚙️ Configuration")
        with st.expander("View Settings"):
            st.code(f"""
Model: {config.LLM_MODEL}
Chunk Size: {config.CHUNK_SIZE}
Chunk Overlap: {config.CHUNK_OVERLAP}
Top K Docs: {config.TOP_K_DOCS}
Temperature: {config.TEMPERATURE}
            """)
    
    # Main content
    st.title("🔍 Document RAG System")
    st.markdown("Ask questions about the loaded documents using an intelligent ReAct agent")
    
    # Initialize
    if not st.session_state.initialized:
        rag_system, num_chunks = initialize_rag(use_cache)
        if rag_system:
            st.session_state.rag_system = rag_system
            st.session_state.num_chunks = num_chunks
            st.session_state.initialized = True
            st.session_state.last_updated = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            st.balloons()
            st.rerun()
    
    # Search interface
    st.markdown("---")
    col1, col2 = st.columns([5, 1])
    
    with col1:
        question = st.text_input(
            "Your Question:",
            placeholder="What would you like to know?",
            label_visibility="collapsed",
            key="question_input"
        )
    
    with col2:
        search_clicked = st.button("🔍 Search", use_container_width=True, type="primary")
    
    # Example questions
    with st.expander("💡 Try These Example Questions"):
        examples = [
            "What is the concept of agent loop in autonomous agents?",
            "What are the key components of LLM-powered agents?",
            "Explain diffusion models for video generation.",
            "How does memory work in LLM agents?",
            "What is ReAct prompting?"
        ]
        cols = st.columns(2)
        for idx, ex in enumerate(examples):
            with cols[idx % 2]:
                if st.button(ex, key=f"ex_{idx}", use_container_width=True):
                    st.session_state.question_input = ex
                    st.rerun()
    
    # Process search
    if search_clicked and question:
        if st.session_state.rag_system:
            with st.spinner("🤔 Thinking... The agent is analyzing your question..."):
                try:
                    start_time = time.time()
                    result = st.session_state.rag_system.run(question)
                    elapsed_time = time.time() - start_time
                    
                    # Add to history
                    st.session_state.history.insert(0, {
                        'question': question,
                        'answer': result['answer'],
                        'docs': result.get('retrieved_docs', []),
                        'time': elapsed_time,
                        'timestamp': datetime.now()
                    })
                    
                    st.session_state.total_queries += 1
                    
                    # Keep only last 20
                    st.session_state.history = st.session_state.history[:20]
                    
                except Exception as e:
                    st.error(f"❌ Error processing query: {str(e)}")
                    logger.error(f"Query error: {str(e)}")
        else:
            st.error("❌ System not initialized. Please wait or reinitialize.")
    
    # Display current answer
    if st.session_state.history:
        current = st.session_state.history[0]
        
        st.markdown("---")
        st.markdown("### 💡 Answer")
        st.markdown(f'<div class="answer-box">{current["answer"]}</div>', 
                   unsafe_allow_html=True)
        
        # Metrics
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("⏱️ Response Time", f"{current['time']:.2f}s")
        with col2:
            st.metric("📄 Sources", len(current.get('docs', [])))
        with col3:
            st.metric("🕐 Time", current['timestamp'].strftime("%H:%M:%S"))
        
        # Sources
        if current.get('docs'):
            st.markdown("---")
            with st.expander(f"📄 View Source Documents ({len(current['docs'])} found)", expanded=False):
                for i, doc in enumerate(current['docs'], 1):
                    st.markdown(f"**📄 Document {i}**")
                    
                    # Show metadata if available
                    if hasattr(doc, 'metadata') and doc.metadata:
                        meta_str = " | ".join([f"{k}: {v}" for k, v in list(doc.metadata.items())[:3]])
                        if meta_str:
                            st.caption(meta_str)
                    
                    content = doc.page_content
                    preview = content[:500] + ("..." if len(content) > 500 else "")
                    st.text_area(
                        label=f"doc_{i}",
                        value=preview,
                        height=150,
                        disabled=True,
                        label_visibility="collapsed"
                    )
                    st.markdown("")
    
    # History
    if len(st.session_state.history) > 1:
        st.markdown("---")
        st.markdown("### 📜 Search History")
        
        # Show last 5 in history
        for i, item in enumerate(st.session_state.history[1:6], 1):
            with st.expander(f"🔍 {item['question'][:80]}{'...' if len(item['question']) > 80 else ''}"):
                st.markdown(f"**Question:** {item['question']}")
                st.markdown(f"**Answer:** {item['answer'][:400]}{'...' if len(item['answer']) > 400 else ''}")
                
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.caption(f"⏱️ {item['time']:.2f}s")
                with col2:
                    st.caption(f"📄 {len(item.get('docs', []))} docs")
                with col3:
                    st.caption(f"🕐 {item['timestamp'].strftime('%H:%M:%S')}")
    
    # Footer
    st.markdown("---")
    st.markdown(
        "<div style='text-align: center; color: #888;'>"
        "Built with ❤️ using LangChain, LangGraph, and Streamlit"
        "</div>",
        unsafe_allow_html=True
    )

if __name__ == "__main__":
    main()