from typing_extensions import TypedDict, List
from langchain_core.documents import Document
from langchain_openai import OpenAI
from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings
from langchain.tools.retriever import create_retriever_tool
from langgraph.graph import StateGraph, START, END
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Initialize LLM and vector store using environment variables
# The .env file should contain OPENAI_API_KEY
try:
    # Get configuration from environment variables
    openai_api_key = os.getenv('OPENAI_API_KEY')
    model_name = os.getenv('OPENAI_MODEL', 'gpt-3.5-turbo')
    temperature = float(os.getenv('TEMPERATURE', '0.0'))
    
    if not openai_api_key:
        raise ValueError("OPENAI_API_KEY not found in environment variables or .env file")
    
    llm = OpenAI(
        temperature=temperature,
        openai_api_key=openai_api_key
    )
    embeddings = OpenAIEmbeddings(openai_api_key=openai_api_key)
    
    print(f"✅ Successfully initialized OpenAI LLM (model: {model_name}, temperature: {temperature})")
except Exception as e:
    print(f"❌ Warning: Could not initialize OpenAI LLM/Embeddings. Error: {e}")
    print("📝 Please check your .env file and ensure OPENAI_API_KEY is set correctly")
    llm = None
    embeddings = None

try:
    if embeddings is not None:
        persist_directory = os.getenv('CHROMA_PERSIST_DIR', './chroma_db')
        vector_store = Chroma(persist_directory=persist_directory, embedding_function=embeddings)
        print(f"✅ Successfully initialized Chroma vector store at: {persist_directory}")
    else:
        vector_store = None
        print("⚠️  Vector store not initialized due to missing embeddings")
except Exception as e:
    print(f"❌ Warning: Could not initialize Chroma vector store: {e}")
    vector_store = None

# 1. Define state (question, context, answer, fallback flag)
class State(TypedDict):
    question: str
    context: List[Document]
    answer: str
    fallback: bool

# 2. Nodes

def retrieve(state: State):
    if vector_store is None:
        print("⚠️  Vector store not initialized. Skipping local retrieval...")
        return {"context": [], "fallback": True}
    
    print("🔍 Searching local vector database...")
    docs = vector_store.similarity_search(state["question"])
    
    if docs:
        print(f"✅ Found {len(docs)} relevant document(s) in local database")
    else:
        print("📭 No relevant documents found in local database - will use web search")
    
    return {"context": docs, "fallback": not bool(docs)}  # fallback is True if empty

def generate(state: State):
    if llm is None:
        return {"answer": "Error: OpenAI LLM not initialized. Please set OPENAI_API_KEY environment variable."}
    
    print("🧠 Generating answer using local context...")
    try:
        docs_content = "\n\n".join([f"Source {i+1}: {doc.page_content[:500]}..." if len(doc.page_content) > 500 
                                   else f"Source {i+1}: {doc.page_content}" 
                                   for i, doc in enumerate(state["context"])])
        
        prompt = f"""Based on the context from my knowledge base below, please answer the user's question.

Question: {state['question']}

Context from Knowledge Base:
{docs_content}

Please provide a helpful and accurate answer based on the provided context. At the end of your response, include:
- **Sources Used**: Mention which sources were most relevant
- **Confidence**: Rate your confidence (High/Medium/Low) based on context quality
- **Context Coverage**: Note if the question is fully or partially covered by available information

Answer:"""
        
        response = llm.invoke(prompt)
        
        # Add source information
        source_info = f"\n\n---\n**📚 Source Information:**\n"
        source_info += f"• **Documents Retrieved**: {len(state['context'])}\n"
        source_info += f"• **Search Type**: Local Knowledge Base\n"
        source_info += f"• **Context Quality**: {'High' if len(state['context']) > 0 else 'Low'}\n"
        
        full_response = str(response) + source_info
        
        print(f"✅ Generated response with sources - Length: {len(full_response)} characters")
        return {"answer": full_response}
    except Exception as e:
        error_msg = f"Error generating answer: {str(e)}"
        print(f"❌ {error_msg}")
        return {"answer": error_msg}

def web_search(state: State):
    print("🌐 Performing web search fallback...")
    question = state['question']
    
    # Enhanced web search simulation with more realistic responses
    search_results = f"""Based on your question "{question}", here are simulated web search results:

🔍 **Search Results for: {question}**

**Result 1:** Recent information about your query would typically come from sources like:
- Official websites and documentation
- News articles and press releases  
- Academic papers and research
- Social media and forums

**Result 2:** For questions about specific events, weather, or real-time information:
- Weather services (for weather queries)
- Sports websites and official team pages (for game schedules)
- News outlets (for current events)
- Official government or organization websites

**Result 3:** To get actual real-time results, this system would integrate with:
- Google Search API
- Bing Search API
- DuckDuckGo API
- Specialized APIs (weather, sports, news)

**Note:** This is a demonstration. In production, replace this with actual web search API calls for real-time information."""
    
    docs = [Document(page_content=search_results)]
    print("🔍 Web search completed (enhanced simulation)")
    return {"context": docs}

def answer_on_web_context(state: State):
    if llm is None:
        return {"answer": "Error: OpenAI LLM not initialized. Please set OPENAI_API_KEY environment variable."}
    
    print("🧠 Generating answer using web search context...")
    try:
        docs_content = "\n\n".join(doc.page_content for doc in state["context"])
        prompt = f"""Based on the web search context below, please answer the user's question.

Question: {state['question']}

Web Search Context:
{docs_content}

Please provide a helpful answer based on the available information. Include:
- **Confidence Level**: Rate your confidence in the answer
- **Information Source**: Indicate this came from web search
- **Limitations**: Note any limitations in the simulated search results

Answer:"""
        
        response = llm.invoke(prompt)
        
        # Add web search source information
        source_info = f"\n\n---\n**🌐 Web Search Information:**\n"
        source_info += f"• **Search Type**: Web Fallback (Simulated)\n"
        source_info += f"• **Results Found**: {len(state['context'])}\n"
        source_info += f"• **Note**: For real-time data, integrate with live search APIs\n"
        source_info += f"• **Confidence**: Medium (simulation mode)\n"
        
        full_response = str(response) + source_info
        
        print(f"✅ Generated web-based response - Length: {len(full_response)} characters")
        return {"answer": full_response}
    except Exception as e:
        error_msg = f"Error generating answer: {str(e)}"
        print(f"❌ {error_msg}")
        return {"answer": error_msg}

# 3. Build graph
graph_builder = StateGraph(State)
graph_builder.add_node("retrieve", retrieve)
graph_builder.add_node("generate", generate)
graph_builder.add_node("web_search", web_search)
graph_builder.add_node("answer_on_web", answer_on_web_context)

# 4. Edges and conditional logic
graph_builder.add_edge(START, "retrieve")
# After retrieval, decide whether to use local context or web search
graph_builder.add_conditional_edges(
    "retrieve",
    lambda state: "generate" if not state.get("fallback") else "web_search"
)
graph_builder.add_edge("generate", END)
graph_builder.add_edge("web_search", "answer_on_web")
graph_builder.add_edge("answer_on_web", END)

# 5. Compile and run
graph = graph_builder.compile()

def run_gpt_rag_app(question):
    """Run the GPT-RAG app with a single question"""
    result = graph.invoke({"question": question})
    return result["answer"]

def interactive_chat():
    """Interactive chat interface for the GPT-RAG app"""
    print("🤖 Welcome to GPT-RAG Interactive Chat!")
    print("=" * 50)
    print("💡 Ask me anything! I'll search my knowledge base first,")
    print("   and fall back to web search if needed.")
    print("📝 Type 'quit', 'exit', or 'bye' to end the conversation.")
    print("🔄 Type 'clear' to clear the screen.")
    print("=" * 50)
    
    if llm is None:
        print("❌ Error: OpenAI API not configured properly.")
        print("   Please check your .env file and ensure OPENAI_API_KEY is set.")
        return
    
    conversation_count = 0
    
    while True:
        try:
            # Get user input
            print(f"\n💭 Question #{conversation_count + 1}:")
            question = input("You: ").strip()
            
            # Handle special commands
            if question.lower() in ['quit', 'exit', 'bye', 'q']:
                print("\n👋 Thanks for using GPT-RAG! Goodbye!")
                break
            elif question.lower() == 'clear':
                os.system('clear' if os.name == 'posix' else 'cls')
                continue
            elif question.lower() in ['help', '?']:
                print("\n🆘 Available commands:")
                print("   • quit/exit/bye - End the conversation")
                print("   • clear - Clear the screen")
                print("   • help/? - Show this help message")
                print("   • Just ask any question!")
                continue
            elif not question:
                print("❓ Please enter a question or type 'help' for commands.")
                continue
            
            print(f"\n🔍 Processing your question...")
            
            # Process the question
            answer = run_gpt_rag_app(question)
            conversation_count += 1
            
            # Display the answer
            print(f"\n🤖 Assistant:")
            print("-" * 40)
            print(answer)
            print("-" * 40)
            
        except KeyboardInterrupt:
            print("\n\n👋 Chat interrupted. Goodbye!")
            break
        except Exception as e:
            print(f"\n❌ Error processing your question: {e}")
            print("   Please try again or type 'quit' to exit.")

def batch_questions():
    """Run predefined questions for demonstration"""
    demo_questions = [
        "What is agentic RAG in LangGraph?",
        "How does vector search work?",
        "What are the benefits of using RAG systems?",
        "Explain the difference between retrieval and generation in AI"
    ]
    
    print("🚀 Running Demo Questions...")
    print("=" * 50)
    
    for i, question in enumerate(demo_questions, 1):
        print(f"\n📝 Demo Question {i}: {question}")
        print("🔍 Processing...")
        try:
            answer = run_gpt_rag_app(question)
            print(f"🤖 Answer: {answer}")
        except Exception as e:
            print(f"❌ Error: {e}")
        print("-" * 50)

# Example usage (commented out to prevent automatic execution)
# run_gpt_rag_app("What is agentic RAG in LangGraph?")

if __name__ == "__main__":
    import sys
    
    # Check for command line arguments
    if len(sys.argv) > 1:
        mode = sys.argv[1].lower()
        
        if mode in ['demo', '-d', '--demo']:
            # Run demo questions
            batch_questions()
        elif mode in ['single', '-s', '--single']:
            # Single question mode
            if len(sys.argv) > 2:
                question = ' '.join(sys.argv[2:])
                print(f"Question: {question}")
                answer = run_gpt_rag_app(question)
                print(f"Answer: {answer}")
            else:
                print("Please provide a question after 'single' mode")
        elif mode in ['web', '-w', '--web', 'ui']:
            # Launch web UI
            print("🌐 Starting web interface...")
            from web_ui import main as launch_web_ui
            launch_web_ui()
        elif mode in ['simple', '--simple', 'simple-ui']:
            # Launch simple web UI
            print("🌐 Starting simple web interface...")
            from simple_ui import main as launch_simple_ui
            launch_simple_ui()
        elif mode in ['beautiful', '--beautiful', 'modern', '--modern']:
            # Launch beautiful modern UI
            print("🎨 Starting beautiful web interface...")
            from beautiful_ui import main as launch_beautiful_ui
            launch_beautiful_ui()
        elif mode in ['advanced', '--advanced', 'pro', '--pro']:
            # Launch advanced UI with all features
            print("🚀 Starting advanced interface with full features...")
            from advanced_ui import main as launch_advanced_ui
            launch_advanced_ui()
        elif mode in ['help', '-h', '--help']:
            print("🤖 GPT-RAG Usage:")
            print("  python app.py                    - Interactive chat mode")
            print("  python app.py web                - Launch web UI (advanced)")
            print("  python app.py simple             - Launch simple web UI")
            print("  python app.py beautiful          - Launch beautiful modern UI")
            print("  python app.py advanced           - Launch advanced UI (full features)")
            print("  python app.py demo               - Run demo questions")
            print("  python app.py single 'question'  - Ask single question")
            print("  python app.py help               - Show this help")
        else:
            print(f"Unknown mode: {mode}")
            print("Use 'python app.py help' for usage information")
    else:
        # Default: Interactive mode
        interactive_chat()
