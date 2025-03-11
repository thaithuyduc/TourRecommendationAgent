import streamlit as st
from datetime import datetime
import uuid

# Set page configuration
st.set_page_config(
    page_title="AI Agent TourRecommendation",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for styling
st.markdown("""
<style>
    .sidebar .sidebar-content {
        background-color: #f8f9fa;
    }
    .block-container {
        padding-top: 1rem;
        padding-bottom: 1rem;
    }
    .stButton>button {
        width: 100%;
        text-align: left;
        background-color: transparent;
        border: none;
        padding: 0.5rem;
        font-size: 0.9rem;
        color: #333;
    }
    .stButton>button:hover {
        background-color: #e9ecef;
    }
    .new-chat-button {
        width: 100%;
        text-align: left;
        background-color: #4CAF50 !important;
        color: white !important;
        padding: 0.5rem;
        border-radius: 4px;
        margin-bottom: 1rem;
    }
    .history-chat-button {
        width: 100%;
        text-align: left;
        background-color: transparent;
        border: 1px solid #ddd;
        padding: 0.5rem;
        border-radius: 4px;
        margin-bottom: 0.5rem;
        overflow: hidden;
        white-space: nowrap;
        text-overflow: ellipsis;
    }
    .history-chat-button:hover {
        background-color: #e9ecef;
    }
    .user-message {
        background-color: #1e88e5;
        color: white;
        padding: 0.8rem;
        border-radius: 0.5rem;
        margin: 0.5rem 0 0.5rem auto;
        max-width: 80%;
        text-align: right;
    }
    .bot-message {
        background-color: #212529;
        color: white;
        padding: 0.8rem;
        border-radius: 0.5rem;
        margin: 0.5rem auto 0.5rem 0;
        max-width: 80%;
        text-align: left;
    }
    .chat-container {
        margin-bottom: 70px;
        padding: 10px;
        overflow-y: auto;
        max-height: 500px;
    }
    .chat-input-container {
        position: fixed;
        bottom: 20px;
        width: 60%;
        margin-left: 20%;
        background-color: #fff;
        padding: 10px;
        border-radius: 10px;
        box-shadow: 0 0 10px rgba(0,0,0,0.1);
        display: flex;
        align-items: center;
    }
    .input-field {
        flex-grow: 1;
        margin-right: 10px;
    }
    .send-button {
        flex-shrink: 0;
    }
    footer {
        visibility: hidden;
    }
    /* Hide the default Streamlit elements that cause misalignment */
    .stHorizontalBlock {
        flex-wrap: nowrap !important;
        gap: 0 !important;
    }
    .st-emotion-cache-1n76uvr {
        padding-right: 0 !important;
    }
    /* Make send button properly aligned */
    .send-button .stButton>button {
        height: 40px;
        margin-top: 0;
        padding: 0 20px;
        text-align: center;
        background-color: #1e88e5;
        color: white;
        border-radius: 4px;
    }
    /* Search results count */
    .search-results {
        font-size: 0.8rem;
        color: #6c757d;
        margin-top: 5px;
        margin-bottom: 10px;
    }
    /* No results message */
    .no-results {
        font-size: 0.9rem;
        color: #dc3545;
        margin-top: 10px;
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state variables
if 'chats' not in st.session_state:
    # Dictionary to store all chats: {chat_id: {'title': title, 'messages': [messages]}}
    st.session_state.chats = {}

if 'current_chat_id' not in st.session_state:
    # Create a new chat and set it as current
    new_chat_id = str(uuid.uuid4())
    st.session_state.chats[new_chat_id] = {
        'title': f"New Chat {datetime.now().strftime('%H:%M')}",
        'messages': []
    }
    st.session_state.current_chat_id = new_chat_id

# Initialize search state
if 'search_term' not in st.session_state:
    st.session_state.search_term = ""

# Function to create a new chat
def create_new_chat():
    new_chat_id = str(uuid.uuid4())
    st.session_state.chats[new_chat_id] = {
        'title': f"New Chat {datetime.now().strftime('%H:%M')}",
        'messages': []
    }
    st.session_state.current_chat_id = new_chat_id
    # Clear search when creating a new chat
    st.session_state.search_term = ""
    # Force rerun to update UI
    st.experimental_rerun()

# Function to switch to a specific chat
def switch_to_chat(chat_id):
    st.session_state.current_chat_id = chat_id
    # Force rerun to update UI
    st.experimental_rerun()

# Function to update chat title based on first message
def update_chat_title(chat_id, message):
    if not st.session_state.chats[chat_id]['title'].startswith("Chat about"):
        # Truncate message to create a title
        title_text = message[:20] + "..." if len(message) > 20 else message
        st.session_state.chats[chat_id]['title'] = f"Chat about {title_text}"

# Function to handle message submission
def handle_message(user_input):
    if user_input and user_input.strip():
        # Add user message to current chat
        st.session_state.chats[st.session_state.current_chat_id]['messages'].append({
            "role": "user", 
            "content": user_input
        })
        
        # Update chat title based on first message
        if len(st.session_state.chats[st.session_state.current_chat_id]['messages']) == 1:
            update_chat_title(st.session_state.current_chat_id, user_input)
        
        # Generate bot response
        bot_response = f"You asked: {user_input}\n\nThis is a sample response from AI Agent TourRecommendation. In a real application, this would be connected to an AI backend."
        
        # Add bot response to current chat
        st.session_state.chats[st.session_state.current_chat_id]['messages'].append({
            "role": "bot", 
            "content": bot_response
        })
        
        # Clear input field
        st.session_state.user_input = ""
        
        # Rerun the app to update the chat immediately
        st.experimental_rerun()

# Function to handle search submission
def handle_search():
    # Update the search term in session state
    st.session_state.search_term = st.session_state.search_input.lower().strip()
    # Rerun the app to update the chat history display
    st.experimental_rerun()

# Sidebar
with st.sidebar:
    # Search box with Enter key handling
    search_col1, search_col2 = st.columns([5, 1])
    
    with search_col1:
        st.text_input("Search", placeholder="Search chats", 
                     key="search_input", 
                     on_change=handle_search,
                     value=st.session_state.search_term)
    
    # New Chat button
    if st.button("+ New Chat", key="new_chat_button", help="Start a new chat"):
        create_new_chat()
    
    # Chat History section
    st.markdown("### Chat History")
    
    # Filter chats based on search term
    search_term = st.session_state.search_term.lower()
    filtered_chats = {}
    
    for chat_id, chat_data in st.session_state.chats.items():
        # Skip current chat in the history list
        if chat_id == st.session_state.current_chat_id:
            continue
        
        # Check if search term is in chat title
        if not search_term or search_term in chat_data['title'].lower():
            filtered_chats[chat_id] = chat_data
    
    # Display search results count if searching
    if search_term:
        st.markdown(f"<div class='search-results'>Found {len(filtered_chats)} result(s)</div>", unsafe_allow_html=True)
        
        # Clear search button
        if st.button("Clear Search", key="clear_search"):
            st.session_state.search_term = ""
            st.session_state.search_input = ""
            st.experimental_rerun()
    
    # Display filtered chats as buttons
    if filtered_chats:
        for chat_id, chat_data in filtered_chats.items():
            if st.button(chat_data['title'], key=f"chat_{chat_id}", 
                        help=f"Switch to {chat_data['title']}"):
                switch_to_chat(chat_id)
    elif search_term:  # If no results found and we are searching
        st.markdown("<div class='no-results'>No matching chats found</div>", unsafe_allow_html=True)
    
    # User section at the bottom
    st.markdown('<div style="position: fixed; bottom: 20px; width: 85%; display: flex; align-items: center;">'
                '<img src="https://via.placeholder.com/30" style="border-radius: 50%; margin-right: 10px;">'
                '<span>Duc Thuy</span></div>', unsafe_allow_html=True)

# Main content
# Current chat title
current_chat_title = st.session_state.chats[st.session_state.current_chat_id]['title']
st.markdown(f"## {current_chat_title}")

# Get current chat messages
current_chat = st.session_state.chats[st.session_state.current_chat_id]
messages = current_chat['messages']

# Display welcome message if chat is empty
if not messages:
    st.markdown("""
    <div style="text-align: center; padding: 2rem;">
        <h3>Welcome to AI Agent TourRecommendation</h3>
        <p>Start a new conversation by typing a message below.</p>
    </div>
    """, unsafe_allow_html=True)

# Chat container
chat_container = st.container()

# Display chat messages
with chat_container:
    for message in messages:
        if message["role"] == "user":
            st.markdown(f'<div class="user-message">{message["content"]}</div>', unsafe_allow_html=True)
        else:
            st.markdown(f'<div class="bot-message">{message["content"]}</div>', unsafe_allow_html=True)

# Input box at the bottom for chat
with st.container():
    st.markdown('<div class="chat-input-container">', unsafe_allow_html=True)
    
    # Use HTML-based layout instead of Streamlit columns
    st.markdown("""
    <div style="display: flex; width: 100%;">
        <div class="input-field" style="flex-grow: 1; margin-right: 10px;">
            <div id="input_placeholder"></div>
        </div>
        <div class="send-button" style="flex-shrink: 0;">
            <div id="button_placeholder"></div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Insert Streamlit elements into the placeholder divs
    input_placeholder = st.empty()
    button_placeholder = st.empty()
    
    with input_placeholder:
        user_input = st.text_input("", placeholder="Message AI Agent TourRecommendation", 
                                   key="user_input", on_change=lambda: handle_message(st.session_state.user_input))
    
    with button_placeholder:
        send_button = st.button("Send", key="send_button")
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Process message when send button is clicked
    if send_button and st.session_state.user_input:
        handle_message(st.session_state.user_input)

# Display the current datetime in the footer
now = datetime.now()
st.markdown(f'<div style="position: fixed; bottom: 5px; right: 10px; font-size: 0.8rem; color: #6c757d;">'
            f'{now.strftime("%Y-%m-%d %H:%M:%S")}</div>', unsafe_allow_html=True)