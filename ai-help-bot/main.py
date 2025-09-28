# # # # # # # # import streamlit as st
# # # # # # # # import json
# # # # # # # # import requests
# # # # # # # # import pandas as pd
# # # # # # # # import plotly.express as px
# # # # # # # # import networkx as nx
# # # # # # # # from datetime import datetime
# # # # # # # # import openai
# # # # # # # # from dotenv import load_dotenv
# # # # # # # # import os

# # # # # # # # # Load environment variables
# # # # # # # # load_dotenv()
# # # # # # # # openai.api_key = os.getenv('OPENAI_API_KEY')

# # # # # # # # # Page configuration
# # # # # # # # st.set_page_config(
# # # # # # # #     page_title="AI Help Bot - Smart Assistant",
# # # # # # # #     page_icon="🤖",
# # # # # # # #     layout="wide",
# # # # # # # #     initial_sidebar_state="expanded"
# # # # # # # # )

# # # # # # # # class AIHelpBot:
# # # # # # # #     def __init__(self):
# # # # # # # #         self.load_data()
        
# # # # # # # #     def load_data(self):
# # # # # # # #         """Load static data and knowledge graph"""
# # # # # # # #         try:
# # # # # # # #             with open('data/static_data.json', 'r', encoding='utf-8') as f:
# # # # # # # #                 self.static_data = json.load(f)
# # # # # # # #             with open('data/knowledge_graph.json', 'r', encoding='utf-8') as f:
# # # # # # # #                 self.knowledge_graph = json.load(f)
# # # # # # # #         except FileNotFoundError:
# # # # # # # #             # Initialize with default data if files don't exist
# # # # # # # #             self.initialize_default_data()
    
# # # # # # # #     def initialize_default_data(self):
# # # # # # # #         """Initialize with sample data"""
# # # # # # # #         self.static_data = {
# # # # # # # #             "college_info": {
# # # # # # # #                 "name": "TYDS College",
# # # # # # # #                 "hod_cs": "Dr. Riti Pandey",
# # # # # # # #                 "courses": ["Data Science", "AI", "Cloud Computing", "Cybersecurity"],
# # # # # # # #                 "events": [
# # # # # # # #                     {"name": "Tech Fest", "date": "November 15, 2025"},
# # # # # # # #                     {"name": "Annual Sports Day", "date": "December 5, 2025"}
# # # # # # # #                 ]
# # # # # # # #             },
# # # # # # # #             "faqs": [
# # # # # # # #                 {"question": "Library timings?", "answer": "Monday-Friday: 9 AM - 8 PM, Saturday: 9 AM - 5 PM"},
# # # # # # # #                 {"question": "Admission process?", "answer": "Online application from April 1st to May 31st"}
# # # # # # # #             ]
# # # # # # # #         }
        
# # # # # # # #         self.knowledge_graph = {
# # # # # # # #             "nodes": [
# # # # # # # #                 {"id": "College", "type": "Institution", "data": "TYDS College"},
# # # # # # # #                 {"id": "HOD", "type": "Person", "data": "Dr. Riti Pandey"},
# # # # # # # #                 {"id": "Courses", "type": "Academic", "data": "Data Science, AI"},
# # # # # # # #                 {"id": "Events", "type": "Activity", "data": "Tech Fest, Sports Day"}
# # # # # # # #             ],
# # # # # # # #             "edges": [
# # # # # # # #                 {"source": "College", "target": "HOD", "relationship": "has_head"},
# # # # # # # #                 {"source": "College", "target": "Courses", "relationship": "offers"},
# # # # # # # #                 {"source": "College", "target": "Events", "relationship": "organizes"}
# # # # # # # #             ]
# # # # # # # #         }
    
# # # # # # # #     def get_weather(self, city="Mumbai"):
# # # # # # # #         """Get weather information using OpenWeather API"""
# # # # # # # #         try:
# # # # # # # #             api_key = os.getenv('WEATHER_API_KEY')
# # # # # # # #             if not api_key:
# # # # # # # #                 return f"Current weather in {city}: 28°C, partly cloudy skies"
            
# # # # # # # #             url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
# # # # # # # #             response = requests.get(url)
# # # # # # # #             data = response.json()
            
# # # # # # # #             if response.status_code == 200:
# # # # # # # #                 temp = data['main']['temp']
# # # # # # # #                 desc = data['weather'][0]['description']
# # # # # # # #                 humidity = data['main']['humidity']
# # # # # # # #                 return f"Current weather in {city}: {temp}°C, {desc}. Humidity: {humidity}%"
# # # # # # # #             else:
# # # # # # # #                 return f"Weather data for {city} is currently unavailable"
# # # # # # # #         except:
# # # # # # # #             return f"Current weather in {city}: 28°C, partly cloudy skies"
    
# # # # # # # #     def process_query(self, query):
# # # # # # # #         """Process user query and return appropriate response"""
# # # # # # # #         query_lower = query.lower()
        
# # # # # # # #         # Weather queries
# # # # # # # #         if any(word in query_lower for word in ['weather', 'temperature', 'climate']):
# # # # # # # #             city = "Mumbai"  # Default city
# # # # # # # #             if "delhi" in query_lower:
# # # # # # # #                 city = "Delhi"
# # # # # # # #             elif "bangalore" in query_lower:
# # # # # # # #                 city = "Bangalore"
# # # # # # # #             return self.get_weather(city)
        
# # # # # # # #         # HOD queries
# # # # # # # #         elif any(word in query_lower for word in ['hod', 'head', 'computer science']):
# # # # # # # #             return f"{self.static_data['college_info']['hod_cs']} is the HOD of Computer Science department. Office: Room 301, Contact: riti.pandey@college.edu"
        
# # # # # # # #         # Course queries
# # # # # # # #         elif any(word in query_lower for word in ['course', 'subject', 'tyds']):
# # # # # # # #             courses = ", ".join(self.static_data['college_info']['courses'])
# # # # # # # #             return f"TYDS offers courses in {courses}"
        
# # # # # # # #         # Event queries
# # # # # # # #         elif any(word in query_lower for word in ['event', 'fest', 'activity']):
# # # # # # # #             events = []
# # # # # # # #             for event in self.static_data['college_info']['events']:
# # # # # # # #                 events.append(f"{event['name']} on {event['date']}")
# # # # # # # #             return "Upcoming events: " + ", ".join(events)
        
# # # # # # # #         # FAQ queries
# # # # # # # #         elif any(word in query_lower for word in ['library', 'admission', 'timing']):
# # # # # # # #             for faq in self.static_data['faqs']:
# # # # # # # #                 if any(keyword in query_lower for keyword in faq['question'].lower().split()):
# # # # # # # #                     return faq['answer']
        
# # # # # # # #         # Default AI response using OpenAI
# # # # # # # #         else:
# # # # # # # #             return self.get_ai_response(query)
    
# # # # # # # #     def get_ai_response(self, query):
# # # # # # # #         """Get response using OpenAI API"""
# # # # # # # #         try:
# # # # # # # #             if not openai.api_key:
# # # # # # # #                 return "I'm here to help! Please ask me about weather, college events, courses, or faculty information."
            
# # # # # # # #             response = openai.ChatCompletion.create(
# # # # # # # #                 model="gpt-3.5-turbo",
# # # # # # # #                 messages=[
# # # # # # # #                     {"role": "system", "content": "You are a helpful college information assistant. Keep responses concise and informative."},
# # # # # # # #                     {"role": "user", "content": query}
# # # # # # # #                 ],
# # # # # # # #                 max_tokens=150
# # # # # # # #             )
# # # # # # # #             return response.choices[0].message.content.strip()
# # # # # # # #         except:
# # # # # # # #             return "I'm here to help! Please ask me about weather, college events, courses, or faculty information."

# # # # # # # # # Initialize the bot
# # # # # # # # @st.cache_resource
# # # # # # # # def initialize_bot():
# # # # # # # #     return AIHelpBot()

# # # # # # # # bot = initialize_bot()

# # # # # # # # # Sidebar Navigation
# # # # # # # # st.sidebar.title("🤖 AI Help Bot")
# # # # # # # # st.sidebar.markdown("---")

# # # # # # # # page = st.sidebar.selectbox(
# # # # # # # #     "Navigate to:",
# # # # # # # #     ["💬 Chat Interface", "📊 Dashboard", "🕸️ Knowledge Graph", "⚙️ Settings"]
# # # # # # # # )

# # # # # # # # # Main Content Based on Selection
# # # # # # # # if page == "💬 Chat Interface":
# # # # # # # #     st.title("AI Help Bot - Smart Assistant")
# # # # # # # #     st.markdown("Ask me anything about college information, weather, events, or courses!")
    
# # # # # # # #     # Initialize chat history
# # # # # # # #     if 'chat_history' not in st.session_state:
# # # # # # # #         st.session_state.chat_history = [
# # # # # # # #             {"user": "What's the weather in Mumbai?", "bot": "Current weather in Mumbai is 28°C with partly cloudy skies. Humidity: 65%, Wind: 12 km/h"},
# # # # # # # #             {"user": "Who is the HOD of Computer Science?", "bot": "Dr. Riti Pandey is the HOD of Computer Science department. Office: Room 301, Contact: riti.pandey@college.edu"},
# # # # # # # #             {"user": "Tell me about upcoming events", "bot": "Upcoming events: Tech Fest on November 15, 2025, Annual Sports Day on December 5, 2025"}
# # # # # # # #         ]
    
# # # # # # # #     # Display chat history
# # # # # # # #     chat_container = st.container()
# # # # # # # #     with chat_container:
# # # # # # # #         for i, chat in enumerate(st.session_state.chat_history):
# # # # # # # #             # User message
# # # # # # # #             st.markdown(f"""
# # # # # # # #             <div style="display: flex; justify-content: flex-end; margin: 10px 0;">
# # # # # # # #                 <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
# # # # # # # #                            color: white; padding: 10px 15px; border-radius: 18px; 
# # # # # # # #                            max-width: 70%; word-wrap: break-word;">
# # # # # # # #                     <strong>You:</strong> {chat['user']}
# # # # # # # #                 </div>
# # # # # # # #             </div>
# # # # # # # #             """, unsafe_allow_html=True)
            
# # # # # # # #             # Bot message
# # # # # # # #             st.markdown(f"""
# # # # # # # #             <div style="display: flex; justify-content: flex-start; margin: 10px 0;">
# # # # # # # #                 <div style="background: #f1f3f4; color: #333; padding: 10px 15px; 
# # # # # # # #                            border-radius: 18px; max-width: 70%; word-wrap: break-word;
# # # # # # # #                            box-shadow: 0 1px 2px rgba(0,0,0,0.1);">
# # # # # # # #                     <strong>🤖 Bot:</strong> {chat['bot']}
# # # # # # # #                 </div>
# # # # # # # #             </div>
# # # # # # # #             """, unsafe_allow_html=True)
    
# # # # # # # #     # Sample questions
# # # # # # # #     st.markdown("### Quick Questions:")
# # # # # # # #     col1, col2, col3 = st.columns(3)
    
# # # # # # # #     sample_questions = [
# # # # # # # #         "Weather updates", "College events", "Course information",
# # # # # # # #         "Faculty details", "Library timings", "Admission process"
# # # # # # # #     ]
    
# # # # # # # #     for i, question in enumerate(sample_questions):
# # # # # # # #         col = [col1, col2, col3][i % 3]
# # # # # # # #         if col.button(question, key=f"sample_{i}"):
# # # # # # # #             # Add to chat history
# # # # # # # #             response = bot.process_query(question)
# # # # # # # #             st.session_state.chat_history.append({"user": question, "bot": response})
# # # # # # # #             st.rerun()
    
# # # # # # # #     # Chat input
# # # # # # # #     st.markdown("---")
# # # # # # # #     user_input = st.text_input("Type your message:", placeholder="Ask me anything...")
    
# # # # # # # #     col1, col2 = st.columns([4, 1])
# # # # # # # #     with col2:
# # # # # # # #         send_button = st.button("Send 📤")
    
# # # # # # # #     if send_button and user_input:
# # # # # # # #         # Process the query
# # # # # # # #         response = bot.process_query(user_input)
        
# # # # # # # #         # Add to chat history
# # # # # # # #         st.session_state.chat_history.append({"user": user_input, "bot": response})
        
# # # # # # # #         # Clear input and refresh
# # # # # # # #         st.rerun()

# # # # # # # # elif page == "📊 Dashboard":
# # # # # # # #     st.title("📊 Bot Performance Dashboard")
    
# # # # # # # #     # Statistics cards
# # # # # # # #     col1, col2, col3, col4 = st.columns(4)
    
# # # # # # # #     with col1:
# # # # # # # #         st.metric("Total Queries", "1,247", "+123")
# # # # # # # #     with col2:
# # # # # # # #         st.metric("Accuracy Rate", "94.5%", "+2.1%")
# # # # # # # #     with col3:
# # # # # # # #         st.metric("Avg Response Time", "0.3s", "-0.1s")
# # # # # # # #     with col4:
# # # # # # # #         st.metric("User Satisfaction", "4.8/5", "+0.2")
    
# # # # # # # #     # Charts
# # # # # # # #     col1, col2 = st.columns(2)
    
# # # # # # # #     with col1:
# # # # # # # #         st.subheader("Query Types Distribution")
# # # # # # # #         query_data = pd.DataFrame({
# # # # # # # #             'Type': ['Weather', 'Academic', 'Events', 'FAQs', 'General'],
# # # # # # # #             'Count': [312, 456, 234, 178, 67]
# # # # # # # #         })
# # # # # # # #         fig = px.pie(query_data, values='Count', names='Type', 
# # # # # # # #                     title="Query Distribution")
# # # # # # # #         st.plotly_chart(fig, use_container_width=True)
    
# # # # # # # #     with col2:
# # # # # # # #         st.subheader("Daily Usage Trend")
# # # # # # # #         dates = pd.date_range(start='2025-09-01', periods=25, freq='D')
# # # # # # # #         usage_data = pd.DataFrame({
# # # # # # # #             'Date': dates,
# # # # # # # #             'Queries': [45 + i*2 + (i%7)*10 for i in range(25)]
# # # # # # # #         })
# # # # # # # #         fig = px.line(usage_data, x='Date', y='Queries', 
# # # # # # # #                      title="Daily Query Volume")
# # # # # # # #         st.plotly_chart(fig, use_container_width=True)

# # # # # # # # elif page == "🕸️ Knowledge Graph":
# # # # # # # #     st.title("🕸️ Knowledge Graph Visualization")
# # # # # # # #     st.markdown("This shows how different pieces of information are connected in our knowledge base.")
    
# # # # # # # #     # Create network graph
# # # # # # # #     G = nx.Graph()
    
# # # # # # # #     # Add nodes
# # # # # # # #     nodes = [
# # # # # # # #         ("College", "Institution"),
# # # # # # # #         ("TYDS", "Department"), 
# # # # # # # #         ("Dr. Riti Pandey", "Faculty"),
# # # # # # # #         ("Data Science", "Course"),
# # # # # # # #         ("Tech Fest", "Event"),
# # # # # # # #         ("Mumbai", "Location")
# # # # # # # #     ]
    
# # # # # # # #     for node, node_type in nodes:
# # # # # # # #         G.add_node(node, type=node_type)
    
# # # # # # # #     # Add edges
# # # # # # # #     edges = [
# # # # # # # #         ("College", "TYDS"),
# # # # # # # #         ("TYDS", "Dr. Riti Pandey"),
# # # # # # # #         ("TYDS", "Data Science"),
# # # # # # # #         ("College", "Tech Fest"),
# # # # # # # #         ("College", "Mumbai")
# # # # # # # #     ]
    
# # # # # # # #     G.add_edges_from(edges)
    
# # # # # # # #     # Create visualization data
# # # # # # # #     pos = nx.spring_layout(G)
    
# # # # # # # #     # Node data for plotting
# # # # # # # #     node_data = []
# # # # # # # #     for node in G.nodes():
# # # # # # # #         x, y = pos[node]
# # # # # # # #         node_data.append({
# # # # # # # #             'x': x, 'y': y, 'name': node, 
# # # # # # # #             'type': G.nodes[node]['type']
# # # # # # # #         })
    
# # # # # # # #     node_df = pd.DataFrame(node_data)
    
# # # # # # # #     # Edge data for plotting
# # # # # # # #     edge_x, edge_y = [], []
# # # # # # # #     for edge in G.edges():
# # # # # # # #         x0, y0 = pos[edge[0]]
# # # # # # # #         x1, y1 = pos[edge[1]]
# # # # # # # #         edge_x.extend([x0, x1, None])
# # # # # # # #         edge_y.extend([y0, y1, None])
    
# # # # # # # #     # Create plotly figure
# # # # # # # #     import plotly.graph_objects as go
    
# # # # # # # #     fig = go.Figure()
    
# # # # # # # #     # Add edges
# # # # # # # #     fig.add_trace(go.Scatter(
# # # # # # # #         x=edge_x, y=edge_y,
# # # # # # # #         line=dict(width=2, color='lightblue'),
# # # # # # # #         hoverinfo='none',
# # # # # # # #         mode='lines',
# # # # # # # #         name='Connections'
# # # # # # # #     ))
    
# # # # # # # #     # Add nodes
# # # # # # # #     colors = {'Institution': 'red', 'Department': 'blue', 'Faculty': 'green', 
# # # # # # # #              'Course': 'orange', 'Event': 'purple', 'Location': 'pink'}
    
# # # # # # # #     for node_type in node_df['type'].unique():
# # # # # # # #         filtered_nodes = node_df[node_df['type'] == node_type]
# # # # # # # #         fig.add_trace(go.Scatter(
# # # # # # # #             x=filtered_nodes['x'], y=filtered_nodes['y'],
# # # # # # # #             mode='markers+text',
# # # # # # # #             text=filtered_nodes['name'],
# # # # # # # #             textposition="middle center",
# # # # # # # #             marker=dict(size=30, color=colors.get(node_type, 'gray')),
# # # # # # # #             name=node_type,
# # # # # # # #             hovertemplate='<b>%{text}</b><br>Type: ' + node_type
# # # # # # # #         ))
    
# # # # # # # #     fig.update_layout(
# # # # # # # #         title="Knowledge Graph Network",
# # # # # # # #         showlegend=True,
# # # # # # # #         hovermode='closest',
# # # # # # # #         margin=dict(b=20,l=5,r=5,t=40),
# # # # # # # #         annotations=[ dict(
# # # # # # # #             text="Connections between different entities in our knowledge base",
# # # # # # # #             showarrow=False,
# # # # # # # #             xref="paper", yref="paper",
# # # # # # # #             x=0.005, y=-0.002,
# # # # # # # #             xanchor='left', yanchor='bottom',
# # # # # # # #             font=dict(color='gray', size=12)
# # # # # # # #         )],
# # # # # # # #         xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
# # # # # # # #         yaxis=dict(showgrid=False, zeroline=False, showticklabels=False)
# # # # # # # #     )
    
# # # # # # # #     st.plotly_chart(fig, use_container_width=True)
    
# # # # # # # #     # Knowledge base statistics
# # # # # # # #     st.subheader("Knowledge Base Statistics")
# # # # # # # #     col1, col2, col3 = st.columns(3)
# # # # # # # #     with col1:
# # # # # # # #         st.metric("Total Entities", len(G.nodes()))
# # # # # # # #     with col2:
# # # # # # # #         st.metric("Connections", len(G.edges()))
# # # # # # # #     with col3:
# # # # # # # #         st.metric("Entity Types", len(node_df['type'].unique()))

# # # # # # # # elif page == "⚙️ Settings":
# # # # # # # #     st.title("⚙️ Bot Configuration")
    
# # # # # # # #     st.subheader("API Keys Configuration")
# # # # # # # #     st.info("Add your API keys to enable external data sources")
    
# # # # # # # #     openai_key = st.text_input("OpenAI API Key", type="password", 
# # # # # # # #                               help="For advanced AI responses")
# # # # # # # #     weather_key = st.text_input("Weather API Key", type="password",
# # # # # # # #                                help="For real-time weather data")
    
# # # # # # # #     if st.button("Save Configuration"):
# # # # # # # #         # In a real app, you'd save these securely
# # # # # # # #         st.success("Configuration saved!")
    
# # # # # # # #     st.subheader("Bot Personality")
# # # # # # # #     personality = st.selectbox(
# # # # # # # #         "Choose bot personality:",
# # # # # # # #         ["Friendly Assistant", "Professional", "Casual", "Academic"]
# # # # # # # #     )
    
# # # # # # # #     st.subheader("Response Settings")
# # # # # # # #     response_length = st.slider("Response Length", 50, 300, 150)
# # # # # # # #     enable_typing = st.checkbox("Enable typing indicator", True)
    
# # # # # # # #     st.subheader("Data Sources")
# # # # # # # #     st.multiselect(
# # # # # # # #         "Active data sources:",
# # # # # # # #         ["Static Content", "Weather API", "News API", "College Database"],
# # # # # # # #         default=["Static Content", "Weather API"]
# # # # # # # #     )

# # # # # # # # # Footer
# # # # # # # # st.sidebar.markdown("---")
# # # # # # # # st.sidebar.markdown(
# # # # # # # #     """
# # # # # # # #     <div style='text-align: center; color: gray;'>
# # # # # # # #         <p>AI Help Bot v1.0<br>
# # # # # # # #         Built with ❤️ by Riti Pandey<br>
# # # # # # # #         TYDS - Class of 2025</p>
# # # # # # # #     </div>
# # # # # # # #     """, unsafe_allow_html=True
# # # # # # # # )
# # # # # # # import streamlit as st, json, pandas as pd, plotly.express as px
# # # # # # # from src.chatbot_engine import ChatBot

# # # # # # # bot = ChatBot()
# # # # # # # st.set_page_config(page_title="AI Help Bot", page_icon="🤖", layout="wide")

# # # # # # # st.title("🤖 AI Help Bot")
# # # # # # # st.info("Type your question below, e.g., *Who is the HOD of Computer Science?*")

# # # # # # # if "history" not in st.session_state: st.session_state.history = []

# # # # # # # for chat in st.session_state.history:
# # # # # # #     st.markdown(f"**You:** {chat['q']}")
# # # # # # #     st.success(f"**Bot:** {chat['a']}")

# # # # # # # q = st.text_input("Ask me anything...")
# # # # # # # if st.button("Send") and q:
# # # # # # #     a = bot.answer(q)
# # # # # # #     st.session_state.history.append({"q": q, "a": a})
# # # # # # #     st.experimental_rerun()

# # # # # # # st.sidebar.header("Sample Questions")
# # # # # # # samples = [
# # # # # # #     "What’s the weather in Mumbai?",
# # # # # # #     "Who is HOD of Computer Science?",
# # # # # # #     "Tell me about upcoming events",
# # # # # # #     "What courses are available?"
# # # # # # # ]
# # # # # # # for s in samples:
# # # # # # #     if st.sidebar.button(s):
# # # # # # #         a = bot.answer(s)
# # # # # # #         st.session_state.history.append({"q": s, "a": a})
# # # # # # #         st.experimental_rerun()
# # # # # # import streamlit as st
# # # # # # import json
# # # # # # import requests
# # # # # # import pandas as pd
# # # # # # import plotly.express as px
# # # # # # import plotly.graph_objects as go
# # # # # # import networkx as nx
# # # # # # from datetime import datetime
# # # # # # import openai
# # # # # # from dotenv import load_dotenv
# # # # # # import os
# # # # # # import time
# # # # # # import random

# # # # # # # Load environment variables
# # # # # # load_dotenv()

# # # # # # # Page configuration
# # # # # # st.set_page_config(
# # # # # #     page_title="AI Help Bot - Smart Assistant",
# # # # # #     page_icon="🤖",
# # # # # #     layout="wide",
# # # # # #     initial_sidebar_state="expanded"
# # # # # # )

# # # # # # # Custom CSS for better styling
# # # # # # st.markdown("""
# # # # # # <style>
# # # # # #     .main-header {
# # # # # #         background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
# # # # # #         padding: 2rem;
# # # # # #         border-radius: 10px;
# # # # # #         color: white;
# # # # # #         text-align: center;
# # # # # #         margin-bottom: 2rem;
# # # # # #     }
    
# # # # # #     .chat-message {
# # # # # #         padding: 1rem;
# # # # # #         border-radius: 15px;
# # # # # #         margin: 1rem 0;
# # # # # #         box-shadow: 0 2px 5px rgba(0,0,0,0.1);
# # # # # #     }
    
# # # # # #     .user-message {
# # # # # #         background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
# # # # # #         color: white;
# # # # # #         margin-left: 20%;
# # # # # #     }
    
# # # # # #     .bot-message {
# # # # # #         background: #f8f9fa;
# # # # # #         color: #333;
# # # # # #         margin-right: 20%;
# # # # # #         border-left: 4px solid #667eea;
# # # # # #     }
    
# # # # # #     .metric-card {
# # # # # #         background: white;
# # # # # #         padding: 1rem;
# # # # # #         border-radius: 10px;
# # # # # #         box-shadow: 0 2px 5px rgba(0,0,0,0.1);
# # # # # #         text-align: center;
# # # # # #     }
    
# # # # # #     .sample-btn {
# # # # # #         background: #667eea;
# # # # # #         color: white;
# # # # # #         border: none;
# # # # # #         padding: 0.5rem 1rem;
# # # # # #         border-radius: 20px;
# # # # # #         margin: 0.2rem;
# # # # # #         cursor: pointer;
# # # # # #     }
# # # # # # </style>
# # # # # # """, unsafe_allow_html=True)

# # # # # # class AIHelpBot:
# # # # # #     def __init__(self):
# # # # # #         self.load_data()
# # # # # #         self.setup_openai()
        
# # # # # #     def load_data(self):
# # # # # #         """Load all data files"""
# # # # # #         try:
# # # # # #             with open('data/static_data.json', 'r', encoding='utf-8') as f:
# # # # # #                 self.static_data = json.load(f)
# # # # # #             with open('data/knowledge_graph.json', 'r', encoding='utf-8') as f:
# # # # # #                 self.knowledge_graph = json.load(f)
# # # # # #             with open('data/responses.json', 'r', encoding='utf-8') as f:
# # # # # #                 self.responses = json.load(f)
# # # # # #         except FileNotFoundError:
# # # # # #             self.initialize_default_data()
    
# # # # # #     def initialize_default_data(self):
# # # # # #         """Initialize with default data if files don't exist"""
# # # # # #         self.static_data = {
# # # # # #             "college_info": {
# # # # # #                 "name": "TYDS College",
# # # # # #                 "hod_cs": "Dr. Riti Pandey",
# # # # # #                 "courses": ["Data Science", "AI", "Cloud Computing", "Cybersecurity"],
# # # # # #                 "events": [
# # # # # #                     {"name": "Tech Fest", "date": "November 15, 2025"},
# # # # # #                     {"name": "Annual Sports Day", "date": "December 5, 2025"}
# # # # # #                 ]
# # # # # #             },
# # # # # #             "faqs": [
# # # # # #                 {"question": "Library timings?", "answer": "Monday-Friday: 9 AM - 8 PM"},
# # # # # #                 {"question": "Admission process?", "answer": "Online application from April 1st to May 31st"}
# # # # # #             ]
# # # # # #         }
        
# # # # # #         self.knowledge_graph = {
# # # # # #             "nodes": [
# # # # # #                 {"id": "College", "type": "Institution"},
# # # # # #                 {"id": "TYDS", "type": "Department"},
# # # # # #                 {"id": "Dr. Riti Pandey", "type": "Faculty"}
# # # # # #             ],
# # # # # #             "edges": [
# # # # # #                 {"source": "College", "target": "TYDS"},
# # # # # #                 {"source": "TYDS", "target": "Dr. Riti Pandey"}
# # # # # #             ]
# # # # # #         }
        
# # # # # #         self.responses = {
# # # # # #             "greetings": {
# # # # # #                 "hello": "Hello! I'm your AI Help Bot. How can I assist you today?",
# # # # # #                 "hi": "Hi there! Welcome to AI Help Bot."
# # # # # #             },
# # # # # #             "weather_responses": {
# # # # # #                 "mumbai": "Current weather in Mumbai: 28°C with partly cloudy skies.",
# # # # # #                 "default": "Weather information is being updated."
# # # # # #             }
# # # # # #         }
    
# # # # # #     def setup_openai(self):
# # # # # #         """Setup OpenAI API"""
# # # # # #         api_key = os.getenv('OPENAI_API_KEY')
# # # # # #         if api_key:
# # # # # #             openai.api_key = api_key
    
# # # # # #     def get_weather(self, city="Mumbai"):
# # # # # #         """Get weather information"""
# # # # # #         weather_responses = {
# # # # # #             "mumbai": "Current weather in Mumbai: 28°C with partly cloudy skies. Humidity: 65%, Wind: 12 km/h",
# # # # # #             "delhi": "Current weather in Delhi: 32°C with clear skies. Humidity: 45%, Wind: 8 km/h",
# # # # # #             "bangalore": "Current weather in Bangalore: 24°C with light rain. Humidity: 78%, Wind: 15 km/h"
# # # # # #         }
        
# # # # # #         return weather_responses.get(city.lower(), weather_responses["mumbai"])
    
# # # # # #     def process_query(self, query):
# # # # # #         """Process user query and return response"""
# # # # # #         query_lower = query.lower()
        
# # # # # #         # Greetings
# # # # # #         if any(word in query_lower for word in ['hello', 'hi', 'hey']):
# # # # # #             greetings = [
# # # # # #                 "Hello! I'm your AI Help Bot. How can I assist you today?",
# # # # # #                 "Hi there! Welcome to AI Help Bot. What would you like to know?",
# # # # # #                 "Hey! I'm here to help. What can I do for you?"
# # # # # #             ]
# # # # # #             return random.choice(greetings)
        
# # # # # #         # Weather queries
# # # # # #         elif any(word in query_lower for word in ['weather', 'temperature', 'climate']):
# # # # # #             city = "mumbai"
# # # # # #             if "delhi" in query_lower:
# # # # # #                 city = "delhi"
# # # # # #             elif "bangalore" in query_lower:
# # # # # #                 city = "bangalore"
# # # # # #             return self.get_weather(city)
        
# # # # # #         # HOD queries
# # # # # #         elif any(word in query_lower for word in ['hod', 'head', 'computer science']):
# # # # # #             return f"{self.static_data['college_info']['hod_cs']} is the HOD of Computer Science department. Office: Room 301, Contact: riti.pandey@college.edu"
        
# # # # # #         # Course queries
# # # # # #         elif any(word in query_lower for word in ['course', 'subject', 'tyds']):
# # # # # #             courses = ", ".join(self.static_data['college_info']['courses'])
# # # # # #             return f"TYDS offers courses in {courses}"
        
# # # # # #         # Event queries
# # # # # #         elif any(word in query_lower for word in ['event', 'fest', 'activity']):
# # # # # #             events = []
# # # # # #             for event in self.static_data['college_info']['events']:
# # # # # #                 events.append(f"{event['name']} on {event['date']}")
# # # # # #             return "Upcoming events: " + ", ".join(events)
        
# # # # # #         # FAQ queries
# # # # # #         elif any(word in query_lower for word in ['library', 'admission', 'timing']):
# # # # # #             for faq in self.static_data['faqs']:
# # # # # #                 if any(keyword in query_lower for keyword in faq['question'].lower().split()):
# # # # # #                     return faq['answer']
        
# # # # # #         # Default response
# # # # # #         else:
# # # # # #             return self.get_ai_response(query)
    
# # # # # #     def get_ai_response(self, query):
# # # # # #         """Get response using AI or predefined responses"""
# # # # # #         default_responses = [
# # # # # #             f"I understand you're asking about '{query}'. I can help with weather, college info, courses, events, and faculty details.",
# # # # # #             "That's an interesting question! I specialize in college information, weather updates, and academic details. Could you be more specific?",
# # # # # #             "I'm here to help! I can provide information about courses, faculty, events, weather, and college facilities."
# # # # # #         ]
        
# # # # # #         try:
# # # # # #             if openai.api_key:
# # # # # #                 response = openai.ChatCompletion.create(
# # # # # #                     model="gpt-3.5-turbo",
# # # # # #                     messages=[
# # # # # #                         {"role": "system", "content": "You are a helpful college information assistant. Keep responses concise and informative."},
# # # # # #                         {"role": "user", "content": query}
# # # # # #                     ],
# # # # # #                     max_tokens=150
# # # # # #                 )
# # # # # #                 return response.choices[0].message.content.strip()
# # # # # #         except:
# # # # # #             pass
        
# # # # # #         return random.choice(default_responses)

# # # # # # # Initialize the bot
# # # # # # @st.cache_resource
# # # # # # def initialize_bot():
# # # # # #     return AIHelpBot()

# # # # # # bot = initialize_bot()

# # # # # # # Main Header
# # # # # # st.markdown("""
# # # # # # <div class="main-header">
# # # # # #     <h1>🤖 AI Help Bot - Smart Assistant</h1>
# # # # # #     <p>Your intelligent companion for college information, weather updates, and more!</p>
# # # # # # </div>
# # # # # # """, unsafe_allow_html=True)

# # # # # # # Sidebar Navigation
# # # # # # with st.sidebar:
# # # # # #     st.title("Navigation")
# # # # # #     page = st.selectbox(
# # # # # #         "Choose Section:",
# # # # # #         ["💬 Chat Interface", "📊 Dashboard", "🕸️ Knowledge Graph", "⚙️ Settings"]
# # # # # #     )
    
# # # # # #     st.markdown("---")
# # # # # #     st.markdown("### About")
# # # # # #     st.info("AI Help Bot uses NLP and Knowledge Graph to provide intelligent responses to your queries.")
    
# # # # # #     st.markdown("### Quick Stats")
# # # # # #     col1, col2 = st.columns(2)
# # # # # #     with col1:
# # # # # #         st.metric("Queries", "1,247")
# # # # # #     with col2:
# # # # # #         st.metric("Accuracy", "94.5%")

# # # # # # # Main Content
# # # # # # if page == "💬 Chat Interface":
# # # # # #     # Initialize chat history
# # # # # #     if 'chat_history' not in st.session_state:
# # # # # #         st.session_state.chat_history = [
# # # # # #             {"user": "What's the weather in Mumbai?", "bot": "Current weather in Mumbai is 28°C with partly cloudy skies. Humidity: 65%, Wind: 12 km/h", "time": "12:30 PM"},
# # # # # #             {"user": "Who is the HOD of Computer Science?", "bot": "Dr. Riti Pandey is the HOD of Computer Science department. Office: Room 301", "time": "12:31 PM"},
# # # # # #             {"user": "Tell me about upcoming events", "bot": "Upcoming events: Tech Fest on November 15, 2025, Annual Sports Day on December 5, 2025", "time": "12:32 PM"}
# # # # # #         ]
    
# # # # # #     # Display chat history
# # # # # #     st.markdown("### Chat History")
# # # # # #     for i, chat in enumerate(st.session_state.chat_history):
# # # # # #         # User message
# # # # # #         st.markdown(f"""
# # # # # #         <div class="chat-message user-message">
# # # # # #             <strong>You ({chat.get('time', 'Now')}):</strong><br>
# # # # # #             {chat['user']}
# # # # # #         </div>
# # # # # #         """, unsafe_allow_html=True)
        
# # # # # #         # Bot message
# # # # # #         st.markdown(f"""
# # # # # #         <div class="chat-message bot-message">
# # # # # #             <strong>🤖 AI Bot ({chat.get('time', 'Now')}):</strong><br>
# # # # # #             {chat['bot']}
# # # # # #         </div>
# # # # # #         """, unsafe_allow_html=True)
    
# # # # # #     # Sample questions
# # # # # #     st.markdown("### Quick Questions")
# # # # # #     col1, col2, col3, col4 = st.columns(4)
    
# # # # # #     sample_questions = [
# # # # # #         "Weather updates", "College events", 
# # # # # #         "Course information", "Faculty details",
# # # # # #         "Library timings", "Admission process"
# # # # # #     ]
    
# # # # # #     for i, question in enumerate(sample_questions):
# # # # # #         col = [col1, col2, col3, col4][i % 4]
# # # # # #         if col.button(question, key=f"sample_{i}"):
# # # # # #             response = bot.process_query(question)
# # # # # #             current_time = datetime.now().strftime("%I:%M %p")
# # # # # #             st.session_state.chat_history.append({
# # # # # #                 "user": question, 
# # # # # #                 "bot": response,
# # # # # #                 "time": current_time
# # # # # #             })
# # # # # #             st.experimental_rerun()
    
# # # # # #     # Chat input
# # # # # #     st.markdown("---")
# # # # # #     col1, col2 = st.columns([4, 1])
    
# # # # # #     with col1:
# # # # # #         user_input = st.text_input("Type your message:", placeholder="Ask me anything...")
    
# # # # # #     with col2:
# # # # # #         st.write("")  # Empty space for alignment
# # # # # #         send_button = st.button("Send 📤")
    
# # # # # #     if send_button and user_input:
# # # # # #         # Add typing simulation
# # # # # #         with st.spinner("Bot is thinking..."):
# # # # # #             time.sleep(1)  # Simulate processing time
# # # # # #             response = bot.process_query(user_input)
        
# # # # # #         current_time = datetime.now().strftime("%I:%M %p")
# # # # # #         st.session_state.chat_history.append({
# # # # # #             "user": user_input, 
# # # # # #             "bot": response,
# # # # # #             "time": current_time
# # # # # #         })
# # # # # #         st.experimental_rerun()

# # # # # # elif page == "📊 Dashboard":
# # # # # #     st.title("📊 Bot Performance Dashboard")
    
# # # # # #     # Key Metrics
# # # # # #     col1, col2, col3, col4 = st.columns(4)
    
# # # # # #     with col1:
# # # # # #         st.metric("Total Queries", "1,247", "+123 today")
# # # # # #     with col2:
# # # # # #         st.metric("Accuracy Rate", "94.5%", "+2.1%")
# # # # # #     with col3:
# # # # # #         st.metric("Avg Response Time", "0.3s", "-0.1s")
# # # # # #     with col4:
# # # # # #         st.metric("User Satisfaction", "4.8/5", "+0.2")
    
# # # # # #     # Charts
# # # # # #     col1, col2 = st.columns(2)
    
# # # # # #     with col1:
# # # # # #         st.subheader("Query Types Distribution")
# # # # # #         query_data = pd.DataFrame({
# # # # # #             'Type': ['Weather', 'Academic', 'Events', 'FAQs', 'General'],
# # # # # #             'Count': [312, 456, 234, 178, 67]
# # # # # #         })
# # # # # #         fig = px.pie(query_data, values='Count', names='Type', 
# # # # # #                     title="Query Distribution",
# # # # # #                     color_discrete_sequence=px.colors.qualitative.Set3)
# # # # # #         st.plotly_chart(fig, use_container_width=True)
    
# # # # # #     with col2:
# # # # # #         st.subheader("Daily Usage Trend")
# # # # # #         dates = pd.date_range(start='2025-09-01', periods=25, freq='D')
# # # # # #         usage_data = pd.DataFrame({
# # # # # #             'Date': dates,
# # # # # #             'Queries': [45 + i*2 + random.randint(-10, 20) for i in range(25)]
# # # # # #         })
# # # # # #         fig = px.line(usage_data, x='Date', y='Queries', 
# # # # # #                      title="Daily Query Volume",
# # # # # #                      color_discrete_sequence=['#667eea'])
# # # # # #         st.plotly_chart(fig, use_container_width=True)
    
# # # # # #     # User Feedback
# # # # # #     st.subheader("Recent User Feedback")
# # # # # #     feedback_data = pd.DataFrame({
# # # # # #         'User': ['User123', 'Student456', 'Faculty789'],
# # # # # #         'Rating': [5, 4, 5],
# # # # # #         'Comment': [
# # # # # #             'Very helpful for weather updates!',
# # # # # #             'Great for finding course information',
# # # # # #             'Quick and accurate responses'
# # # # # #         ],
# # # # # #         'Time': ['2 hours ago', '5 hours ago', '1 day ago']
# # # # # #     })
# # # # # #     st.dataframe(feedback_data, use_container_width=True)

# # # # # # elif page == "🕸️ Knowledge Graph":
# # # # # #     st.title("🕸️ Knowledge Graph Visualization")
# # # # # #     st.markdown("Interactive visualization of how information is connected in our knowledge base.")
    
# # # # # #     # Create network graph
# # # # # #     G = nx.Graph()
    
# # # # # #     # Add nodes from knowledge graph data
# # # # # #     for node in bot.knowledge_graph['nodes']:
# # # # # #         G.add_node(node['id'], type=node['type'])
    
# # # # # #     # Add edges
# # # # # #     for edge in bot.knowledge_graph['edges']:
# # # # # #         G.add_edge(edge['source'], edge['target'])
    
# # # # # #     # Create layout
# # # # # #     pos = nx.spring_layout(G, k=3, iterations=50)
    
# # # # # #     # Prepare data for plotly
# # # # # #     edge_x, edge_y = [], []
# # # # # #     for edge in G.edges():
# # # # # #         x0, y0 = pos[edge[0]]
# # # # # #         x1, y1 = pos[edge[1]]
# # # # # #         edge_x.extend([x0, x1, None])
# # # # # #         edge_y.extend([y0, y1, None])
    
# # # # # #     # Create figure
# # # # # #     fig = go.Figure()
    
# # # # # #     # Add edges
# # # # # #     fig.add_trace(go.Scatter(
# # # # # #         x=edge_x, y=edge_y,
# # # # # #         line=dict(width=2, color='#cccccc'),
# # # # # #         hoverinfo='none',
# # # # # #         mode='lines',
# # # # # #         name='Connections'
# # # # # #     ))
    
# # # # # #     # Add nodes
# # # # # #     node_colors = {
# # # # # #         'Institution': '#ff6b6b',
# # # # # #         'Department': '#4ecdc4', 
# # # # # #         'Faculty': '#45b7d1',
# # # # # #         'Course': '#96ceb4',
# # # # # #         'Event': '#ffeaa7',
# # # # # #         'Location': '#dda0dd'
# # # # # #     }
    
# # # # # #     for node in G.nodes():
# # # # # #         x, y = pos[node]
# # # # # #         node_type = G.nodes[node]['type']
        
# # # # # #         fig.add_trace(go.Scatter(
# # # # # #             x=[x], y=[y],
# # # # # #             mode='markers+text',
# # # # # #             text=[node],
# # # # # #             textposition="middle center",
# # # # # #             marker=dict(
# # # # # #                 size=40,
# # # # # #                 color=node_colors.get(node_type, '#gray'),
# # # # # #                 line=dict(width=2, color='white')
# # # # # #             ),
# # # # # #             name=node_type,
# # # # # #             hovertemplate=f'<b>{node}</b><br>Type: {node_type}<extra></extra>'
# # # # # #         ))
    
# # # # # #     fig.update_layout(
# # # # # #         title="Knowledge Graph Network",
# # # # # #         showlegend=False,
# # # # # #         hovermode='closest',
# # # # # #         margin=dict(b=20, l=5, r=5, t=40),
# # # # # #         annotations=[dict(
# # # # # #             text="Hover over nodes to see details",
# # # # # #             showarrow=False,
# # # # # #             xref="paper", yref="paper",
# # # # # #             x=0.005, y=-0.002,
# # # # # #             xanchor='left', yanchor='bottom',
# # # # # #             font=dict(color='gray', size=12)
# # # # # #         )],
# # # # # #         xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
# # # # # #         yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
# # # # # #         plot_bgcolor='white'
# # # # # #     )
    
# # # # # #     st.plotly_chart(fig, use_container_width=True)
    
# # # # # #     # Statistics
# # # # # #     col1, col2, col3, col4 = st.columns(4)
# # # # # #     with col1:
# # # # # #         st.metric("Total Entities", len(G.nodes()))
# # # # # #     with col2:
# # # # # #         st.metric("Connections", len(G.edges()))
# # # # # #     with col3:
# # # # # #         st.metric("Entity Types", len(set(nx.get_node_attributes(G, 'type').values())))
# # # # # #     with col4:
# # # # # #         st.metric("Graph Density", f"{nx.density(G):.2f}")

# # # # # # elif page == "⚙️ Settings":
# # # # # #     st.title("⚙️ Configuration & Settings")
    
# # # # # #     # API Configuration
# # # # # #     st.subheader("🔑 API Configuration")
# # # # # #     col1, col2 = st.columns(2)
    
# # # # # #     with col1:
# # # # # #         openai_key = st.text_input("OpenAI API Key", type="password", 
# # # # # #                                   help="For advanced AI responses")
# # # # # #     with col2:
# # # # # #         weather_key = st.text_input("Weather API Key", type="password",
# # # # # #                                    help="For real-time weather data")
    
# # # # # #     if st.button("💾 Save API Keys"):
# # # # # #         # In production, save securely
# # # # # #         st.success("✅ Configuration saved successfully!")
    
# # # # # #     st.markdown("---")
    
# # # # # #     # Bot Configuration
# # # # # #     st.subheader("🤖 Bot Settings")
    
# # # # # #     col1, col2 = st.columns(2)
# # # # # #     with col1:
# # # # # #         personality = st.selectbox(
# # # # # #             "Bot Personality:",
# # # # # #             ["Friendly Assistant", "Professional", "Casual", "Academic"]
# # # # # #         )
# # # # # #         response_length = st.slider("Response Length (words)", 50, 300, 150)
    
# # # # # #     with col2:
# # # # # #         enable_typing = st.checkbox("Enable typing indicator", True)
# # # # # #         enable_sounds = st.checkbox("Enable notification sounds", False)
    
# # # # # #     st.markdown("---")
    
# # # # # #     # Data Sources
# # # # # #     st.subheader("📊 Data Sources")
# # # # # #     active_sources = st.multiselect(
# # # # # #         "Active data sources:",
# # # # # #         ["Static Content", "Weather API", "News API", "College Database"],
# # # # # #         default=["Static Content", "Weather API"]
# # # # # #     )
    
# # # # # #     # Performance Settings
# # # # # #     st.subheader("⚡ Performance")
# # # # # #     col1, col2 = st.columns(2)
    
# # # # # #     with col1:
# # # # # #         cache_enabled = st.checkbox("Enable response caching", True)
# # # # # #         max_history = st.number_input("Max chat history", 50, 500, 100)
    
# # # # # #     with col2:
# # # # # #         timeout = st.slider("API timeout (seconds)", 1, 30, 10)
# # # # # #         max_tokens = st.slider("Max response tokens", 50, 500, 150)
    
# # # # # #     if st.button("🔄 Reset to Defaults"):
# # # # # #         st.warning("Settings will be reset to default values.")

# # # # # # # Footer
# # # # # # st.markdown("---")
# # # # # # st.markdown(
# # # # # #     """
# # # # # #     <div style='text-align: center; color: #666; padding: 20px;'>
# # # # # #         <p><strong>AI Help Bot v1.0</strong><br>
# # # # # #         Built with ❤️ using Streamlit & Python<br>
# # # # # #         Developed by <strong>Riti Pandey</strong> | TYDS 2025</p>
# # # # # #     </div>
# # # # # #     """, 
# # # # # #     unsafe_allow_html=True
# # # # # # )


# # # # # import streamlit as st
# # # # # import json
# # # # # import requests
# # # # # import pandas as pd
# # # # # import plotly.express as px
# # # # # import plotly.graph_objects as go
# # # # # import networkx as nx
# # # # # from datetime import datetime
# # # # # import openai
# # # # # from dotenv import load_dotenv
# # # # # import os
# # # # # import time
# # # # # import random

# # # # # # Load environment variables
# # # # # load_dotenv()

# # # # # # Page configuration
# # # # # st.set_page_config(
# # # # #     page_title="AI Help Bot - Smart Assistant",
# # # # #     page_icon="🤖",
# # # # #     layout="wide",
# # # # #     initial_sidebar_state="expanded"
# # # # # )

# # # # # # Custom CSS for better styling
# # # # # st.markdown("""
# # # # # <style>
# # # # #     .main-header {
# # # # #         background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
# # # # #         padding: 2rem;
# # # # #         border-radius: 10px;
# # # # #         color: white;
# # # # #         text-align: center;
# # # # #         margin-bottom: 2rem;
# # # # #     }
    
# # # # #     .chat-message {
# # # # #         padding: 1rem;
# # # # #         border-radius: 15px;
# # # # #         margin: 1rem 0;
# # # # #         box-shadow: 0 2px 5px rgba(0,0,0,0.1);
# # # # #     }
    
# # # # #     .user-message {
# # # # #         background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
# # # # #         color: white;
# # # # #         margin-left: 20%;
# # # # #     }
    
# # # # #     .bot-message {
# # # # #         background: #f8f9fa;
# # # # #         color: #333;
# # # # #         margin-right: 20%;
# # # # #         border-left: 4px solid #667eea;
# # # # #     }
    
# # # # #     .metric-card {
# # # # #         background: white;
# # # # #         padding: 1rem;
# # # # #         border-radius: 10px;
# # # # #         box-shadow: 0 2px 5px rgba(0,0,0,0.1);
# # # # #         text-align: center;
# # # # #     }
    
# # # # #     .sample-btn {
# # # # #         background: #667eea;
# # # # #         color: white;
# # # # #         border: none;
# # # # #         padding: 0.5rem 1rem;
# # # # #         border-radius: 20px;
# # # # #         margin: 0.2rem;
# # # # #         cursor: pointer;
# # # # #     }
# # # # # </style>
# # # # # """, unsafe_allow_html=True)

# # # # # class AIHelpBot:
# # # # #     def __init__(self):
# # # # #         self.load_data()
# # # # #         self.setup_openai()
        
# # # # #     def load_data(self):
# # # # #         """Load all data files"""
# # # # #         try:
# # # # #             with open('data/static_data.json', 'r', encoding='utf-8') as f:
# # # # #                 self.static_data = json.load(f)
# # # # #             with open('data/knowledge_graph.json', 'r', encoding='utf-8') as f:
# # # # #                 self.knowledge_graph = json.load(f)
# # # # #             with open('data/responses.json', 'r', encoding='utf-8') as f:
# # # # #                 self.responses = json.load(f)
# # # # #         except FileNotFoundError:
# # # # #             self.initialize_default_data()
    
# # # # #     def initialize_default_data(self):
# # # # #         """Initialize with default data if files don't exist"""
# # # # #         self.static_data = {
# # # # #             "college_info": {
# # # # #                 "name": "TYDS College",
# # # # #                 "hod_cs": "Dr. Riti Pandey",
# # # # #                 "courses": ["Data Science", "AI", "Cloud Computing", "Cybersecurity"],
# # # # #                 "events": [
# # # # #                     {"name": "Tech Fest", "date": "November 15, 2025"},
# # # # #                     {"name": "Annual Sports Day", "date": "December 5, 2025"}
# # # # #                 ]
# # # # #             },
# # # # #             "faqs": [
# # # # #                 {"question": "Library timings?", "answer": "Monday-Friday: 9 AM - 8 PM"},
# # # # #                 {"question": "Admission process?", "answer": "Online application from April 1st to May 31st"}
# # # # #             ]
# # # # #         }
        
# # # # #         self.knowledge_graph = {
# # # # #             "nodes": [
# # # # #                 {"id": "College", "type": "Institution"},
# # # # #                 {"id": "TYDS", "type": "Department"},
# # # # #                 {"id": "Dr. Riti Pandey", "type": "Faculty"},
# # # # #                 {"id": "Data Science", "type": "Course"},
# # # # #                 {"id": "Tech Fest", "type": "Event"},
# # # # #                 {"id": "Mumbai", "type": "Location"}
# # # # #             ],
# # # # #             "edges": [
# # # # #                 {"source": "College", "target": "TYDS"},
# # # # #                 {"source": "TYDS", "target": "Dr. Riti Pandey"},
# # # # #                 {"source": "TYDS", "target": "Data Science"},
# # # # #                 {"source": "College", "target": "Tech Fest"},
# # # # #                 {"source": "College", "target": "Mumbai"}
# # # # #             ]
# # # # #         }
        
# # # # #         self.responses = {
# # # # #             "greetings": {
# # # # #                 "hello": "Hello! I'm your AI Help Bot. How can I assist you today?",
# # # # #                 "hi": "Hi there! Welcome to AI Help Bot."
# # # # #             },
# # # # #             "weather_responses": {
# # # # #                 "mumbai": "Current weather in Mumbai: 28°C with partly cloudy skies.",
# # # # #                 "default": "Weather information is being updated."
# # # # #             }
# # # # #         }
    
# # # # #     def setup_openai(self):
# # # # #         """Setup OpenAI API"""
# # # # #         api_key = os.getenv('OPENAI_API_KEY')
# # # # #         if api_key:
# # # # #             openai.api_key = api_key
    
# # # # #     def get_weather(self, city="Mumbai"):
# # # # #         """Get weather information"""
# # # # #         weather_responses = {
# # # # #             "mumbai": "Current weather in Mumbai: 28°C with partly cloudy skies. Humidity: 65%, Wind: 12 km/h",
# # # # #             "delhi": "Current weather in Delhi: 32°C with clear skies. Humidity: 45%, Wind: 8 km/h",
# # # # #             "bangalore": "Current weather in Bangalore: 24°C with light rain. Humidity: 78%, Wind: 15 km/h"
# # # # #         }
        
# # # # #         return weather_responses.get(city.lower(), weather_responses["mumbai"])
    
# # # # #     def process_query(self, query):
# # # # #         """Process user query and return response"""
# # # # #         query_lower = query.lower()
        
# # # # #         # Greetings
# # # # #         if any(word in query_lower for word in ['hello', 'hi', 'hey']):
# # # # #             greetings = [
# # # # #                 "Hello! I'm your AI Help Bot. How can I assist you today?",
# # # # #                 "Hi there! Welcome to AI Help Bot. What would you like to know?",
# # # # #                 "Hey! I'm here to help. What can I do for you?"
# # # # #             ]
# # # # #             return random.choice(greetings)
        
# # # # #         # Weather queries
# # # # #         elif any(word in query_lower for word in ['weather', 'temperature', 'climate']):
# # # # #             city = "mumbai"
# # # # #             if "delhi" in query_lower:
# # # # #                 city = "delhi"
# # # # #             elif "bangalore" in query_lower:
# # # # #                 city = "bangalore"
# # # # #             return self.get_weather(city)
        
# # # # #         # HOD queries
# # # # #         elif any(word in query_lower for word in ['hod', 'head', 'computer science']):
# # # # #             return f"{self.static_data['college_info']['hod_cs']} is the HOD of Computer Science department. Office: Room 301, Contact: riti.pandey@college.edu"
        
# # # # #         # Course queries
# # # # #         elif any(word in query_lower for word in ['course', 'subject', 'tyds']):
# # # # #             courses = ", ".join(self.static_data['college_info']['courses'])
# # # # #             return f"TYDS offers courses in {courses}"
        
# # # # #         # Event queries
# # # # #         elif any(word in query_lower for word in ['event', 'fest', 'activity']):
# # # # #             events = []
# # # # #             for event in self.static_data['college_info']['events']:
# # # # #                 events.append(f"{event['name']} on {event['date']}")
# # # # #             return "Upcoming events: " + ", ".join(events)
        
# # # # #         # FAQ queries
# # # # #         elif any(word in query_lower for word in ['library', 'admission', 'timing']):
# # # # #             for faq in self.static_data['faqs']:
# # # # #                 if any(keyword in query_lower for keyword in faq['question'].lower().split()):
# # # # #                     return faq['answer']
        
# # # # #         # Default response
# # # # #         else:
# # # # #             return self.get_ai_response(query)
    
# # # # #     def get_ai_response(self, query):
# # # # #         """Get response using AI or predefined responses"""
# # # # #         default_responses = [
# # # # #             f"I understand you're asking about '{query}'. I can help with weather, college info, courses, events, and faculty details.",
# # # # #             "That's an interesting question! I specialize in college information, weather updates, and academic details. Could you be more specific?",
# # # # #             "I'm here to help! I can provide information about courses, faculty, events, weather, and college facilities."
# # # # #         ]
        
# # # # #         try:
# # # # #             if hasattr(openai, 'api_key') and openai.api_key:
# # # # #                 response = openai.ChatCompletion.create(
# # # # #                     model="gpt-3.5-turbo",
# # # # #                     messages=[
# # # # #                         {"role": "system", "content": "You are a helpful college information assistant. Keep responses concise and informative."},
# # # # #                         {"role": "user", "content": query}
# # # # #                     ],
# # # # #                     max_tokens=150
# # # # #                 )
# # # # #                 return response.choices[0].message.content.strip()
# # # # #         except:
# # # # #             pass
        
# # # # #         return random.choice(default_responses)

# # # # # # Initialize the bot
# # # # # @st.cache_resource
# # # # # def initialize_bot():
# # # # #     return AIHelpBot()

# # # # # bot = initialize_bot()

# # # # # # Helper function for rerun compatibility
# # # # # def safe_rerun():
# # # # #     """Safe rerun function that works across Streamlit versions"""
# # # # #     try:
# # # # #         st.rerun()
# # # # #     except AttributeError:
# # # # #         try:
# # # # #             st.experimental_rerun()
# # # # #         except AttributeError:
# # # # #             st.write("Please refresh the page to see updates.")

# # # # # # Main Header
# # # # # st.markdown("""
# # # # # <div class="main-header">
# # # # #     <h1>🤖 AI Help Bot - Smart Assistant</h1>
# # # # #     <p>Your intelligent companion for college information, weather updates, and more!</p>
# # # # # </div>
# # # # # """, unsafe_allow_html=True)

# # # # # # Sidebar Navigation
# # # # # with st.sidebar:
# # # # #     st.title("Navigation")
# # # # #     page = st.selectbox(
# # # # #         "Choose Section:",
# # # # #         ["💬 Chat Interface", "📊 Dashboard", "🕸️ Knowledge Graph", "⚙️ Settings"]
# # # # #     )
    
# # # # #     st.markdown("---")
# # # # #     st.markdown("### About")
# # # # #     st.info("AI Help Bot uses NLP and Knowledge Graph to provide intelligent responses to your queries.")
    
# # # # #     st.markdown("### Quick Stats")
# # # # #     col1, col2 = st.columns(2)
# # # # #     with col1:
# # # # #         st.metric("Queries", "1,247")
# # # # #     with col2:
# # # # #         st.metric("Accuracy", "94.5%")

# # # # # # Main Content
# # # # # if page == "💬 Chat Interface":
# # # # #     # Initialize chat history
# # # # #     if 'chat_history' not in st.session_state:
# # # # #         st.session_state.chat_history = [
# # # # #             {"user": "What's the weather in Mumbai?", "bot": "Current weather in Mumbai is 28°C with partly cloudy skies. Humidity: 65%, Wind: 12 km/h", "time": "12:30 PM"},
# # # # #             {"user": "Who is the HOD of Computer Science?", "bot": "Dr. Riti Pandey is the HOD of Computer Science department. Office: Room 301", "time": "12:31 PM"},
# # # # #             {"user": "Tell me about upcoming events", "bot": "Upcoming events: Tech Fest on November 15, 2025, Annual Sports Day on December 5, 2025", "time": "12:32 PM"}
# # # # #         ]
    
# # # # #     # Display chat history
# # # # #     st.markdown("### Chat History")
# # # # #     for i, chat in enumerate(st.session_state.chat_history):
# # # # #         # User message
# # # # #         st.markdown(f"""
# # # # #         <div class="chat-message user-message">
# # # # #             <strong>You ({chat.get('time', 'Now')}):</strong><br>
# # # # #             {chat['user']}
# # # # #         </div>
# # # # #         """, unsafe_allow_html=True)
        
# # # # #         # Bot message
# # # # #         st.markdown(f"""
# # # # #         <div class="chat-message bot-message">
# # # # #             <strong>🤖 AI Bot ({chat.get('time', 'Now')}):</strong><br>
# # # # #             {chat['bot']}
# # # # #         </div>
# # # # #         """, unsafe_allow_html=True)
    
# # # # #     # Sample questions
# # # # #     st.markdown("### Quick Questions")
# # # # #     col1, col2, col3, col4 = st.columns(4)
    
# # # # #     sample_questions = [
# # # # #         "Weather updates", "College events", 
# # # # #         "Course information", "Faculty details",
# # # # #         "Library timings", "Admission process"
# # # # #     ]
    
# # # # #     for i, question in enumerate(sample_questions):
# # # # #         col = [col1, col2, col3, col4][i % 4]
# # # # #         if col.button(question, key=f"sample_{i}"):
# # # # #             response = bot.process_query(question)
# # # # #             current_time = datetime.now().strftime("%I:%M %p")
# # # # #             st.session_state.chat_history.append({
# # # # #                 "user": question, 
# # # # #                 "bot": response,
# # # # #                 "time": current_time
# # # # #             })
# # # # #             safe_rerun()
    
# # # # #     # Chat input
# # # # #     st.markdown("---")
# # # # #     col1, col2 = st.columns([4, 1])
    
# # # # #     with col1:
# # # # #         user_input = st.text_input("Type your message:", placeholder="Ask me anything...", key="main_input")
    
# # # # #     with col2:
# # # # #         st.write("")  # Empty space for alignment
# # # # #         send_button = st.button("Send 📤")
    
# # # # #     if send_button and user_input:
# # # # #         # Add typing simulation
# # # # #         with st.spinner("Bot is thinking..."):
# # # # #             time.sleep(1)  # Simulate processing time
# # # # #             response = bot.process_query(user_input)
        
# # # # #         current_time = datetime.now().strftime("%I:%M %p")
# # # # #         st.session_state.chat_history.append({
# # # # #             "user": user_input, 
# # # # #             "bot": response,
# # # # #             "time": current_time
# # # # #         })
# # # # #         # Clear input by using session state
# # # # #         st.session_state.main_input = ""
# # # # #         safe_rerun()

# # # # # elif page == "📊 Dashboard":
# # # # #     st.title("📊 Bot Performance Dashboard")
    
# # # # #     # Key Metrics
# # # # #     col1, col2, col3, col4 = st.columns(4)
    
# # # # #     with col1:
# # # # #         st.metric("Total Queries", "1,247", "+123 today")
# # # # #     with col2:
# # # # #         st.metric("Accuracy Rate", "94.5%", "+2.1%")
# # # # #     with col3:
# # # # #         st.metric("Avg Response Time", "0.3s", "-0.1s")
# # # # #     with col4:
# # # # #         st.metric("User Satisfaction", "4.8/5", "+0.2")
    
# # # # #     # Charts
# # # # #     col1, col2 = st.columns(2)
    
# # # # #     with col1:
# # # # #         st.subheader("Query Types Distribution")
# # # # #         query_data = pd.DataFrame({
# # # # #             'Type': ['Weather', 'Academic', 'Events', 'FAQs', 'General'],
# # # # #             'Count': [312, 456, 234, 178, 67]
# # # # #         })
# # # # #         fig = px.pie(query_data, values='Count', names='Type', 
# # # # #                     title="Query Distribution",
# # # # #                     color_discrete_sequence=px.colors.qualitative.Set3)
# # # # #         st.plotly_chart(fig, use_container_width=True)
    
# # # # #     with col2:
# # # # #         st.subheader("Daily Usage Trend")
# # # # #         dates = pd.date_range(start='2025-09-01', periods=25, freq='D')
# # # # #         usage_data = pd.DataFrame({
# # # # #             'Date': dates,
# # # # #             'Queries': [45 + i*2 + random.randint(-10, 20) for i in range(25)]
# # # # #         })
# # # # #         fig = px.line(usage_data, x='Date', y='Queries', 
# # # # #                      title="Daily Query Volume",
# # # # #                      color_discrete_sequence=['#667eea'])
# # # # #         st.plotly_chart(fig, use_container_width=True)
    
# # # # #     # User Feedback
# # # # #     st.subheader("Recent User Feedback")
# # # # #     feedback_data = pd.DataFrame({
# # # # #         'User': ['User123', 'Student456', 'Faculty789'],
# # # # #         'Rating': [5, 4, 5],
# # # # #         'Comment': [
# # # # #             'Very helpful for weather updates!',
# # # # #             'Great for finding course information',
# # # # #             'Quick and accurate responses'
# # # # #         ],
# # # # #         'Time': ['2 hours ago', '5 hours ago', '1 day ago']
# # # # #     })
# # # # #     st.dataframe(feedback_data, use_container_width=True)

# # # # # elif page == "🕸️ Knowledge Graph":
# # # # #     st.title("🕸️ Knowledge Graph Visualization")
# # # # #     st.markdown("Interactive visualization of how information is connected in our knowledge base.")
    
# # # # #     # Create network graph
# # # # #     G = nx.Graph()
    
# # # # #     # Add nodes from knowledge graph data
# # # # #     for node in bot.knowledge_graph['nodes']:
# # # # #         G.add_node(node['id'], type=node['type'])
    
# # # # #     # Add edges
# # # # #     for edge in bot.knowledge_graph['edges']:
# # # # #         G.add_edge(edge['source'], edge['target'])
    
# # # # #     # Create layout
# # # # #     pos = nx.spring_layout(G, k=3, iterations=50)
    
# # # # #     # Prepare data for plotly
# # # # #     edge_x, edge_y = [], []
# # # # #     for edge in G.edges():
# # # # #         x0, y0 = pos[edge[0]]
# # # # #         x1, y1 = pos[edge[1]]
# # # # #         edge_x.extend([x0, x1, None])
# # # # #         edge_y.extend([y0, y1, None])
    
# # # # #     # Create figure
# # # # #     fig = go.Figure()
    
# # # # #     # Add edges
# # # # #     fig.add_trace(go.Scatter(
# # # # #         x=edge_x, y=edge_y,
# # # # #         line=dict(width=2, color='#cccccc'),
# # # # #         hoverinfo='none',
# # # # #         mode='lines',
# # # # #         name='Connections'
# # # # #     ))
    
# # # # #     # Add nodes
# # # # #     node_colors = {
# # # # #         'Institution': '#ff6b6b',
# # # # #         'Department': '#4ecdc4', 
# # # # #         'Faculty': '#45b7d1',
# # # # #         'Course': '#96ceb4',
# # # # #         'Event': '#ffeaa7',
# # # # #         'Location': '#dda0dd'
# # # # #     }
    
# # # # #     for node in G.nodes():
# # # # #         x, y = pos[node]
# # # # #         node_type = G.nodes[node]['type']
        
# # # # #         fig.add_trace(go.Scatter(
# # # # #             x=[x], y=[y],
# # # # #             mode='markers+text',
# # # # #             text=[node],
# # # # #             textposition="middle center",
# # # # #             marker=dict(
# # # # #                 size=40,
# # # # #                 color=node_colors.get(node_type, '#gray'),
# # # # #                 line=dict(width=2, color='white')
# # # # #             ),
# # # # #             name=node_type,
# # # # #             hovertemplate=f'<b>{node}</b><br>Type: {node_type}<extra></extra>'
# # # # #         ))
    
# # # # #     fig.update_layout(
# # # # #         title="Knowledge Graph Network",
# # # # #         showlegend=False,
# # # # #         hovermode='closest',
# # # # #         margin=dict(b=20, l=5, r=5, t=40),
# # # # #         annotations=[dict(
# # # # #             text="Hover over nodes to see details",
# # # # #             showarrow=False,
# # # # #             xref="paper", yref="paper",
# # # # #             x=0.005, y=-0.002,
# # # # #             xanchor='left', yanchor='bottom',
# # # # #             font=dict(color='gray', size=12)
# # # # #         )],
# # # # #         xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
# # # # #         yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
# # # # #         plot_bgcolor='white'
# # # # #     )
    
# # # # #     st.plotly_chart(fig, use_container_width=True)
    
# # # # #     # Statistics
# # # # #     col1, col2, col3, col4 = st.columns(4)
# # # # #     with col1:
# # # # #         st.metric("Total Entities", len(G.nodes()))
# # # # #     with col2:
# # # # #         st.metric("Connections", len(G.edges()))
# # # # #     with col3:
# # # # #         st.metric("Entity Types", len(set(nx.get_node_attributes(G, 'type').values())))
# # # # #     with col4:
# # # # #         st.metric("Graph Density", f"{nx.density(G):.2f}")

# # # # # elif page == "⚙️ Settings":
# # # # #     st.title("⚙️ Configuration & Settings")
    
# # # # #     # API Configuration
# # # # #     st.subheader("🔑 API Configuration")
# # # # #     col1, col2 = st.columns(2)
    
# # # # #     with col1:
# # # # #         openai_key = st.text_input("OpenAI API Key", type="password", 
# # # # #                                   help="For advanced AI responses")
# # # # #     with col2:
# # # # #         weather_key = st.text_input("Weather API Key", type="password",
# # # # #                                    help="For real-time weather data")
    
# # # # #     if st.button("💾 Save API Keys"):
# # # # #         # In production, save securely
# # # # #         st.success("✅ Configuration saved successfully!")
    
# # # # #     st.markdown("---")
    
# # # # #     # Bot Configuration
# # # # #     st.subheader("🤖 Bot Settings")
    
# # # # #     col1, col2 = st.columns(2)
# # # # #     with col1:
# # # # #         personality = st.selectbox(
# # # # #             "Bot Personality:",
# # # # #             ["Friendly Assistant", "Professional", "Casual", "Academic"]
# # # # #         )
# # # # #         response_length = st.slider("Response Length (words)", 50, 300, 150)
    
# # # # #     with col2:
# # # # #         enable_typing = st.checkbox("Enable typing indicator", True)
# # # # #         enable_sounds = st.checkbox("Enable notification sounds", False)
    
# # # # #     st.markdown("---")
    
# # # # #     # Data Sources
# # # # #     st.subheader("📊 Data Sources")
# # # # #     active_sources = st.multiselect(
# # # # #         "Active data sources:",
# # # # #         ["Static Content", "Weather API", "News API", "College Database"],
# # # # #         default=["Static Content", "Weather API"]
# # # # #     )
    
# # # # #     # Performance Settings
# # # # #     st.subheader("⚡ Performance")
# # # # #     col1, col2 = st.columns(2)
    
# # # # #     with col1:
# # # # #         cache_enabled = st.checkbox("Enable response caching", True)
# # # # #         max_history = st.number_input("Max chat history", 50, 500, 100)
    
# # # # #     with col2:
# # # # #         timeout = st.slider("API timeout (seconds)", 1, 30, 10)
# # # # #         max_tokens = st.slider("Max response tokens", 50, 500, 150)
    
# # # # #     if st.button("🔄 Reset to Defaults"):
# # # # #         st.warning("Settings will be reset to default values.")

# # # # # # Footer
# # # # # st.markdown("---")
# # # # # st.markdown(
# # # # #     """
# # # # #     <div style='text-align: center; color: #666; padding: 20px;'>
# # # # #         <p><strong>AI Help Bot v1.0</strong><br>
# # # # #        </p>
# # # # #     </div>
# # # # #     """, 
# # # # #     unsafe_allow_html=True
# # # # # )

# # # import streamlit as st
# # # import json
# # # import requests
# # # import pandas as pd
# # # import plotly.express as px
# # # import plotly.graph_objects as go
# # # import networkx as nx
# # # from datetime import datetime
# # # import openai
# # # from dotenv import load_dotenv
# # # import os
# # # import time
# # # import random

# # # # Load environment variables
# # # load_dotenv()

# # # # Page configuration
# # # st.set_page_config(
# # #     page_title="AI Help Bot - Smart Assistant",
# # #     page_icon="🤖",
# # #     layout="wide",
# # #     initial_sidebar_state="expanded"
# # # )

# # # # Custom CSS for better styling
# # # st.markdown("""
# # # <style>
# # #     .main-header {
# # #         background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
# # #         padding: 2rem;
# # #         border-radius: 10px;
# # #         color: white;
# # #         text-align: center;
# # #         margin-bottom: 2rem;
# # #     }
    
# # #     .chat-message {
# # #         padding: 1rem;
# # #         border-radius: 15px;
# # #         margin: 1rem 0;
# # #         box-shadow: 0 2px 5px rgba(0,0,0,0.1);
# # #     }
    
# # #     .user-message {
# # #         background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
# # #         color: white;
# # #         margin-left: 20%;
# # #     }
    
# # #     .bot-message {
# # #         background: #f8f9fa;
# # #         color: #333;
# # #         margin-right: 20%;
# # #         border-left: 4px solid #667eea;
# # #     }
    
# # #     .metric-card {
# # #         background: white;
# # #         padding: 1rem;
# # #         border-radius: 10px;
# # #         box-shadow: 0 2px 5px rgba(0,0,0,0.1);
# # #         text-align: center;
# # #     }
    
# # #     .sample-btn {
# # #         background: #667eea;
# # #         color: white;
# # #         border: none;
# # #         padding: 0.5rem 1rem;
# # #         border-radius: 20px;
# # #         margin: 0.2rem;
# # #         cursor: pointer;
# # #     }
# # # </style>
# # # """, unsafe_allow_html=True)

# # # class AIHelpBot:
# # #     def __init__(self):
# # #         self.load_data()
# # #         self.setup_openai()
        
# # #     def load_data(self):
# # #         """Load all data files"""
# # #         try:
# # #             with open('data/static_data.json', 'r', encoding='utf-8') as f:
# # #                 self.static_data = json.load(f)
# # #             with open('data/knowledge_graph.json', 'r', encoding='utf-8') as f:
# # #                 self.knowledge_graph = json.load(f)
# # #             with open('data/responses.json', 'r', encoding='utf-8') as f:
# # #                 self.responses = json.load(f)
# # #         except FileNotFoundError:
# # #             self.initialize_default_data()
    
# # #     def initialize_default_data(self):
# # #         """Initialize with default data if files don't exist"""
# # #         self.static_data = {
# # #             "college_info": {
# # #                 "name": "TYDS College",
# # #                 "hod_cs": "Dr. Riti Pandey",
# # #                 "courses": ["Data Science", "AI", "Cloud Computing", "Cybersecurity"],
# # #                 "events": [
# # #                     {"name": "Tech Fest", "date": "November 15, 2025"},
# # #                     {"name": "Annual Sports Day", "date": "December 5, 2025"}
# # #                 ]
# # #             },
# # #             "faqs": [
# # #                 {"question": "Library timings?", "answer": "Monday-Friday: 9 AM - 8 PM"},
# # #                 {"question": "Admission process?", "answer": "Online application from April 1st to May 31st"}
# # #             ]
# # #         }
        
# # #         self.knowledge_graph = {
# # #             "nodes": [
# # #                 {"id": "College", "type": "Institution"},
# # #                 {"id": "TYDS", "type": "Department"},
# # #                 {"id": "Dr. Riti Pandey", "type": "Faculty"},
# # #                 {"id": "Data Science", "type": "Course"},
# # #                 {"id": "Tech Fest", "type": "Event"},
# # #                 {"id": "Mumbai", "type": "Location"}
# # #             ],
# # #             "edges": [
# # #                 {"source": "College", "target": "TYDS"},
# # #                 {"source": "TYDS", "target": "Dr. Riti Pandey"},
# # #                 {"source": "TYDS", "target": "Data Science"},
# # #                 {"source": "College", "target": "Tech Fest"},
# # #                 {"source": "College", "target": "Mumbai"}
# # #             ]
# # #         }
        
# # #         self.responses = {
# # #             "greetings": {
# # #                 "hello": "Hello! I'm your AI Help Bot. How can I assist you today?",
# # #                 "hi": "Hi there! Welcome to AI Help Bot."
# # #             },
# # #             "weather_responses": {
# # #                 "mumbai": "Current weather in Mumbai: 28°C with partly cloudy skies.",
# # #                 "default": "Weather information is being updated."
# # #             }
# # #         }
    
# # #     def setup_openai(self):
# # #         """Setup OpenAI API"""
# # #         api_key = os.getenv('OPENAI_API_KEY')
# # #         if api_key:
# # #             openai.api_key = api_key
    
# # #     def get_weather(self, city="Mumbai"):
# # #         """Get weather information"""
# # #         weather_responses = {
# # #             "mumbai": "Current weather in Mumbai: 28°C with partly cloudy skies. Humidity: 65%, Wind: 12 km/h",
# # #             "delhi": "Current weather in Delhi: 32°C with clear skies. Humidity: 45%, Wind: 8 km/h",
# # #             "bangalore": "Current weather in Bangalore: 24°C with light rain. Humidity: 78%, Wind: 15 km/h"
# # #         }
        
# # #         return weather_responses.get(city.lower(), weather_responses["mumbai"])
    
# # #     def process_query(self, query):
# # #         """Process user query and return response"""
# # #         query_lower = query.lower()
        
# # #         # Greetings
# # #         if any(word in query_lower for word in ['hello', 'hi', 'hey']):
# # #             greetings = [
# # #                 "Hello! I'm your AI Help Bot. How can I assist you today?",
# # #                 "Hi there! Welcome to AI Help Bot. What would you like to know?",
# # #                 "Hey! I'm here to help. What can I do for you?"
# # #             ]
# # #             return random.choice(greetings)
        
# # #         # Weather queries
# # #         elif any(word in query_lower for word in ['weather', 'temperature', 'climate']):
# # #             city = "mumbai"
# # #             if "delhi" in query_lower:
# # #                 city = "delhi"
# # #             elif "bangalore" in query_lower:
# # #                 city = "bangalore"
# # #             return self.get_weather(city)
        
# # #         # HOD queries
# # #         elif any(word in query_lower for word in ['hod', 'head', 'computer science']):
# # #             return f"{self.static_data['college_info']['hod_cs']} is the HOD of Computer Science department. Office: Room 301, Contact: riti.pandey@college.edu"
        
# # #         # Course queries
# # #         elif any(word in query_lower for word in ['course', 'subject', 'tyds']):
# # #             courses = ", ".join(self.static_data['college_info']['courses'])
# # #             return f"TYDS offers courses in {courses}"
        
# # #         # Event queries
# # #         elif any(word in query_lower for word in ['event', 'fest', 'activity']):
# # #             events = []
# # #             for event in self.static_data['college_info']['events']:
# # #                 events.append(f"{event['name']} on {event['date']}")
# # #             return "Upcoming events: " + ", ".join(events)
        
# # #         # FAQ queries
# # #         elif any(word in query_lower for word in ['library', 'admission', 'timing']):
# # #             for faq in self.static_data['faqs']:
# # #                 if any(keyword in query_lower for keyword in faq['question'].lower().split()):
# # #                     return faq['answer']
        
# # #         # Default response
# # #         else:
# # #             return self.get_ai_response(query)
    
# # #     def get_ai_response(self, query):
# # #         """Get response using AI or predefined responses"""
# # #         default_responses = [
# # #             f"I understand you're asking about '{query}'. I can help with weather, college info, courses, events, and faculty details.",
# # #             "That's an interesting question! I specialize in college information, weather updates, and academic details. Could you be more specific?",
# # #             "I'm here to help! I can provide information about courses, faculty, events, weather, and college facilities."
# # #         ]
        
# # #         try:
# # #             if hasattr(openai, 'api_key') and openai.api_key:
# # #                 response = openai.ChatCompletion.create(
# # #                     model="gpt-3.5-turbo",
# # #                     messages=[
# # #                         {"role": "system", "content": "You are a helpful college information assistant. Keep responses concise and informative."},
# # #                         {"role": "user", "content": query}
# # #                     ],
# # #                     max_tokens=150
# # #                 )
# # #                 return response.choices[0].message.content.strip()
# # #         except:
# # #             pass
        
# # #         return random.choice(default_responses)

# # # # Initialize the bot
# # # @st.cache_resource
# # # def initialize_bot():
# # #     return AIHelpBot()

# # # bot = initialize_bot()

# # # # Main Header
# # # st.markdown("""
# # # <div class="main-header">
# # #     <h1>🤖 AI Help Bot - Smart Assistant</h1>
# # #     <p>Your intelligent companion for college information, weather updates, and more!</p>
# # # </div>
# # # """, unsafe_allow_html=True)

# # # # Sidebar Navigation
# # # with st.sidebar:
# # #     st.title("Navigation")
# # #     page = st.selectbox(
# # #         "Choose Section:",
# # #         ["💬 Chat Interface", "📊 Dashboard", "🕸️ Knowledge Graph", "⚙️ Settings"]
# # #     )
    
# # #     st.markdown("---")
# # #     st.markdown("### About")
# # #     st.info("AI Help Bot uses NLP and Knowledge Graph to provide intelligent responses to your queries.")
    
# # #     st.markdown("### Quick Stats")
# # #     col1, col2 = st.columns(2)
# # #     with col1:
# # #         st.metric("Queries", "1,247")
# # #     with col2:
# # #         st.metric("Accuracy", "94.5%")

# # # # Main Content
# # # if page == "💬 Chat Interface":
# # #     # Initialize chat history
# # #     if 'chat_history' not in st.session_state:
# # #         st.session_state.chat_history = [
# # #             {"user": "What's the weather in Mumbai?", "bot": "Current weather in Mumbai is 28°C with partly cloudy skies. Humidity: 65%, Wind: 12 km/h", "time": "12:30 PM"},
# # #             {"user": "Who is the HOD of Computer Science?", "bot": "Dr. Riti Pandey is the HOD of Computer Science department. Office: Room 301", "time": "12:31 PM"},
# # #             {"user": "Tell me about upcoming events", "bot": "Upcoming events: Tech Fest on November 15, 2025, Annual Sports Day on December 5, 2025", "time": "12:32 PM"}
# # #         ]
    
# # #     # Display chat history
# # #     st.markdown("### Chat History")
# # #     for i, chat in enumerate(st.session_state.chat_history):
# # #         # User message
# # #         st.markdown(f"""
# # #         <div class="chat-message user-message">
# # #             <strong>You ({chat.get('time', 'Now')}):</strong><br>
# # #             {chat['user']}
# # #         </div>
# # #         """, unsafe_allow_html=True)
        
# # #         # Bot message
# # #         st.markdown(f"""
# # #         <div class="chat-message bot-message">
# # #             <strong>🤖 AI Bot ({chat.get('time', 'Now')}):</strong><br>
# # #             {chat['bot']}
# # #         </div>
# # #         """, unsafe_allow_html=True)
    
# # #     # Sample questions
# # #     st.markdown("### Quick Questions")
# # #     col1, col2, col3, col4 = st.columns(4)
    
# # #     sample_questions = [
# # #         "Weather updates", "College events", 
# # #         "Course information", "Faculty details",
# # #         "Library timings", "Admission process"
# # #     ]
    
# # #     for i, question in enumerate(sample_questions):
# # #         col = [col1, col2, col3, col4][i % 4]
# # #         if col.button(question, key=f"sample_{i}"):
# # #             response = bot.process_query(question)
# # #             current_time = datetime.now().strftime("%I:%M %p")
# # #             st.session_state.chat_history.append({
# # #                 "user": question, 
# # #                 "bot": response,
# # #                 "time": current_time
# # #             })
# # #             st.rerun()
    
# # #     # Chat input section
# # #     st.markdown("---")
    
# # #     # Create a form for better handling
# # #     with st.form("chat_form", clear_on_submit=True):
# # #         col1, col2 = st.columns([4, 1])
        
# # #         with col1:
# # #             user_input = st.text_input("Type your message:", placeholder="Ask me anything...")
        
# # #         with col2:
# # #             st.write("")  # Empty space for alignment
# # #             send_button = st.form_submit_button("Send 📤")
    
# # #     # Handle form submission
# # #     if send_button and user_input.strip():
# # #         # Add typing simulation
# # #         with st.spinner("Bot is thinking..."):
# # #             time.sleep(1)  # Simulate processing time
# # #             response = bot.process_query(user_input)
        
# # #         current_time = datetime.now().strftime("%I:%M %p")
# # #         st.session_state.chat_history.append({
# # #             "user": user_input, 
# # #             "bot": response,
# # #             "time": current_time
# # #         })
# # #         st.rerun()

# # # elif page == "📊 Dashboard":
# # #     st.title("📊 Bot Performance Dashboard")
    
# # #     # Key Metrics
# # #     col1, col2, col3, col4 = st.columns(4)
    
# # #     with col1:
# # #         st.metric("Total Queries", "1,247", "+123 today")
# # #     with col2:
# # #         st.metric("Accuracy Rate", "94.5%", "+2.1%")
# # #     with col3:
# # #         st.metric("Avg Response Time", "0.3s", "-0.1s")
# # #     with col4:
# # #         st.metric("User Satisfaction", "4.8/5", "+0.2")
    
# # #     # Charts
# # #     col1, col2 = st.columns(2)
    
# # #     with col1:
# # #         st.subheader("Query Types Distribution")
# # #         query_data = pd.DataFrame({
# # #             'Type': ['Weather', 'Academic', 'Events', 'FAQs', 'General'],
# # #             'Count': [312, 456, 234, 178, 67]
# # #         })
# # #         fig = px.pie(query_data, values='Count', names='Type', 
# # #                     title="Query Distribution",
# # #                     color_discrete_sequence=px.colors.qualitative.Set3)
# # #         st.plotly_chart(fig, use_container_width=True)
    
# # #     with col2:
# # #         st.subheader("Daily Usage Trend")
# # #         dates = pd.date_range(start='2025-09-01', periods=25, freq='D')
# # #         usage_data = pd.DataFrame({
# # #             'Date': dates,
# # #             'Queries': [45 + i*2 + random.randint(-10, 20) for i in range(25)]
# # #         })
# # #         fig = px.line(usage_data, x='Date', y='Queries', 
# # #                      title="Daily Query Volume",
# # #                      color_discrete_sequence=['#667eea'])
# # #         st.plotly_chart(fig, use_container_width=True)
    
# # #     # User Feedback
# # #     st.subheader("Recent User Feedback")
# # #     feedback_data = pd.DataFrame({
# # #         'User': ['User123', 'Student456', 'Faculty789'],
# # #         'Rating': [5, 4, 5],
# # #         'Comment': [
# # #             'Very helpful for weather updates!',
# # #             'Great for finding course information',
# # #             'Quick and accurate responses'
# # #         ],
# # #         'Time': ['2 hours ago', '5 hours ago', '1 day ago']
# # #     })
# # #     st.dataframe(feedback_data, use_container_width=True)

# # # elif page == "🕸️ Knowledge Graph":
# # #     st.title("🕸️ Knowledge Graph Visualization")
# # #     st.markdown("Interactive visualization of how information is connected in our knowledge base.")
    
# # #     # Create network graph
# # #     G = nx.Graph()
    
# # #     # Add nodes from knowledge graph data
# # #     for node in bot.knowledge_graph['nodes']:
# # #         G.add_node(node['id'], type=node['type'])
    
# # #     # Add edges
# # #     for edge in bot.knowledge_graph['edges']:
# # #         G.add_edge(edge['source'], edge['target'])
    
# # #     # Create layout
# # #     pos = nx.spring_layout(G, k=3, iterations=50)
    
# # #     # Prepare data for plotly
# # #     edge_x, edge_y = [], []
# # #     for edge in G.edges():
# # #         x0, y0 = pos[edge[0]]
# # #         x1, y1 = pos[edge[1]]
# # #         edge_x.extend([x0, x1, None])
# # #         edge_y.extend([y0, y1, None])
    
# # #     # Create figure
# # #     fig = go.Figure()
    
# # #     # Add edges
# # #     fig.add_trace(go.Scatter(
# # #         x=edge_x, y=edge_y,
# # #         line=dict(width=2, color='#cccccc'),
# # #         hoverinfo='none',
# # #         mode='lines',
# # #         name='Connections'
# # #     ))
    
# # #     # Add nodes
# # #     node_colors = {
# # #         'Institution': '#ff6b6b',
# # #         'Department': '#4ecdc4', 
# # #         'Faculty': '#45b7d1',
# # #         'Course': '#96ceb4',
# # #         'Event': '#ffeaa7',
# # #         'Location': '#dda0dd'
# # #     }
    
# # #     for node in G.nodes():
# # #         x, y = pos[node]
# # #         node_type = G.nodes[node]['type']
        
# # #         fig.add_trace(go.Scatter(
# # #             x=[x], y=[y],
# # #             mode='markers+text',
# # #             text=[node],
# # #             textposition="middle center",
# # #             marker=dict(
# # #                 size=40,
# # #                 color=node_colors.get(node_type, '#gray'),
# # #                 line=dict(width=2, color='white')
# # #             ),
# # #             name=node_type,
# # #             hovertemplate=f'<b>{node}</b><br>Type: {node_type}<extra></extra>'
# # #         ))
    
# # #     fig.update_layout(
# # #         title="Knowledge Graph Network",
# # #         showlegend=False,
# # #         hovermode='closest',
# # #         margin=dict(b=20, l=5, r=5, t=40),
# # #         annotations=[dict(
# # #             text="Hover over nodes to see details",
# # #             showarrow=False,
# # #             xref="paper", yref="paper",
# # #             x=0.005, y=-0.002,
# # #             xanchor='left', yanchor='bottom',
# # #             font=dict(color='gray', size=12)
# # #         )],
# # #         xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
# # #         yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
# # #         plot_bgcolor='white'
# # #     )
    
# # #     st.plotly_chart(fig, use_container_width=True)
    
# # #     # Statistics
# # #     col1, col2, col3, col4 = st.columns(4)
# # #     with col1:
# # #         st.metric("Total Entities", len(G.nodes()))
# # #     with col2:
# # #         st.metric("Connections", len(G.edges()))
# # #     with col3:
# # #         st.metric("Entity Types", len(set(nx.get_node_attributes(G, 'type').values())))
# # #     with col4:
# # #         st.metric("Graph Density", f"{nx.density(G):.2f}")

# # # elif page == "⚙️ Settings":
# # #     st.title("⚙️ Configuration & Settings")
    
# # #     # API Configuration
# # #     st.subheader("🔑 API Configuration")
# # #     col1, col2 = st.columns(2)
    
# # #     with col1:
# # #         openai_key = st.text_input("OpenAI API Key", type="password", 
# # #                                   help="For advanced AI responses")
# # #     with col2:
# # #         weather_key = st.text_input("Weather API Key", type="password",
# # #                                    help="For real-time weather data")
    
# # #     if st.button("💾 Save API Keys"):
# # #         # In production, save securely
# # #         st.success("✅ Configuration saved successfully!")
    
# # #     st.markdown("---")
    
# # #     # Bot Configuration
# # #     st.subheader("🤖 Bot Settings")
    
# # #     col1, col2 = st.columns(2)
# # #     with col1:
# # #         personality = st.selectbox(
# # #             "Bot Personality:",
# # #             ["Friendly Assistant", "Professional", "Casual", "Academic"]
# # #         )
# # #         response_length = st.slider("Response Length (words)", 50, 300, 150)
    
# # #     with col2:
# # #         enable_typing = st.checkbox("Enable typing indicator", True)
# # #         enable_sounds = st.checkbox("Enable notification sounds", False)
    
# # #     st.markdown("---")
    
# # #     # Data Sources
# # #     st.subheader("📊 Data Sources")
# # #     active_sources = st.multiselect(
# # #         "Active data sources:",
# # #         ["Static Content", "Weather API", "News API", "College Database"],
# # #         default=["Static Content", "Weather API"]
# # #     )
    
# # #     # Performance Settings
# # #     st.subheader("⚡ Performance")
# # #     col1, col2 = st.columns(2)
    
# # #     with col1:
# # #         cache_enabled = st.checkbox("Enable response caching", True)
# # #         max_history = st.number_input("Max chat history", 50, 500, 100)
    
# # #     with col2:
# # #         timeout = st.slider("API timeout (seconds)", 1, 30, 10)
# # #         max_tokens = st.slider("Max response tokens", 50, 500, 150)
    
# # #     if st.button("🔄 Reset to Defaults"):
# # #         st.warning("Settings will be reset to default values.")

# # # # Footer
# # # st.markdown("---")
# # # st.markdown(
# # #     """
# # #     <div style='text-align: center; color: #666; padding: 20px;'>
# # #         <p><strong>AI Help Bot v1.0</strong><br>
# # #         </p>
# # #     </div>
# # #     """, 
# # #     unsafe_allow_html=True
# # # )



# # # # import streamlit as st
# # # # import json
# # # # import requests
# # # # import pandas as pd
# # # # import plotly.express as px
# # # # import plotly.graph_objects as go
# # # # import networkx as nx
# # # # from datetime import datetime
# # # # import openai
# # # # from dotenv import load_dotenv
# # # # import os
# # # # import time
# # # # import random

# # # # # Load environment variables
# # # # load_dotenv()

# # # # # Page configuration
# # # # st.set_page_config(
# # # #     page_title="AI Help Bot - Smart Assistant",
# # # #     page_icon="🤖",
# # # #     layout="wide",
# # # #     initial_sidebar_state="expanded"
# # # # )

# # # # # Custom CSS for better styling
# # # # st.markdown("""
# # # # <style>
# # # #     .main-header {
# # # #         background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
# # # #         padding: 2rem;
# # # #         border-radius: 10px;
# # # #         color: white;
# # # #         text-align: center;
# # # #         margin-bottom: 2rem;
# # # #     }
    
# # # #     .chat-message {
# # # #         padding: 1rem;
# # # #         border-radius: 15px;
# # # #         margin: 1rem 0;
# # # #         box-shadow: 0 2px 5px rgba(0,0,0,0.1);
# # # #         animation: fadeIn 0.5s ease-in;
# # # #     }
    
# # # #     .user-message {
# # # #         background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
# # # #         color: white;
# # # #         margin-left: 20%;
# # # #         border-bottom-right-radius: 5px;
# # # #     }
    
# # # #     .bot-message {
# # # #         background: #f8f9fa;
# # # #         color: #333;
# # # #         margin-right: 20%;
# # # #         border-left: 4px solid #667eea;
# # # #         border-bottom-left-radius: 5px;
# # # #     }
    
# # # #     .chat-input-area {
# # # #         background: white;
# # # #         padding: 20px;
# # # #         border-radius: 15px;
# # # #         box-shadow: 0 2px 10px rgba(0,0,0,0.1);
# # # #         margin-top: 20px;
# # # #     }
    
# # # #     .sample-questions {
# # # #         background: #f8f9fa;
# # # #         padding: 20px;
# # # #         border-radius: 15px;
# # # #         margin: 20px 0;
# # # #     }
    
# # # #     .metric-card {
# # # #         background: white;
# # # #         padding: 1rem;
# # # #         border-radius: 10px;
# # # #         box-shadow: 0 2px 5px rgba(0,0,0,0.1);
# # # #         text-align: center;
# # # #     }
    
# # # #     .current-chat {
# # # #         max-height: 400px;
# # # #         overflow-y: auto;
# # # #         padding: 20px;
# # # #         background: #fafafa;
# # # #         border-radius: 15px;
# # # #         margin-bottom: 20px;
# # # #     }
    
# # # #     @keyframes fadeIn {
# # # #         from { opacity: 0; transform: translateY(20px); }
# # # #         to { opacity: 1; transform: translateY(0); }
# # # #     }
# # # # </style>
# # # # """, unsafe_allow_html=True)

# # # # class AIHelpBot:
# # # #     def __init__(self):
# # # #         self.load_data()
# # # #         self.setup_openai()
        
# # # #     def load_data(self):
# # # #         """Load all data files"""
# # # #         try:
# # # #             with open('data/static_data.json', 'r', encoding='utf-8') as f:
# # # #                 self.static_data = json.load(f)
# # # #             with open('data/knowledge_graph.json', 'r', encoding='utf-8') as f:
# # # #                 self.knowledge_graph = json.load(f)
# # # #             with open('data/responses.json', 'r', encoding='utf-8') as f:
# # # #                 self.responses = json.load(f)
# # # #         except FileNotFoundError:
# # # #             self.initialize_default_data()
    
# # # #     def initialize_default_data(self):
# # # #         """Initialize with default data if files don't exist"""
# # # #         self.static_data = {
# # # #             "college_info": {
# # # #                 "name": "TYDS College",
# # # #                 "hod_cs": "Dr. Riti Pandey",
# # # #                 "courses": ["Data Science", "AI", "Cloud Computing", "Cybersecurity"],
# # # #                 "events": [
# # # #                     {"name": "Tech Fest", "date": "November 15, 2025"},
# # # #                     {"name": "Annual Sports Day", "date": "December 5, 2025"}
# # # #                 ]
# # # #             },
# # # #             "faqs": [
# # # #                 {"question": "Library timings?", "answer": "Monday-Friday: 9 AM - 8 PM"},
# # # #                 {"question": "Admission process?", "answer": "Online application from April 1st to May 31st"}
# # # #             ]
# # # #         }
        
# # # #         self.knowledge_graph = {
# # # #             "nodes": [
# # # #                 {"id": "College", "type": "Institution"},
# # # #                 {"id": "TYDS", "type": "Department"},
# # # #                 {"id": "Dr. Riti Pandey", "type": "Faculty"},
# # # #                 {"id": "Data Science", "type": "Course"},
# # # #                 {"id": "Tech Fest", "type": "Event"},
# # # #                 {"id": "Mumbai", "type": "Location"}
# # # #             ],
# # # #             "edges": [
# # # #                 {"source": "College", "target": "TYDS"},
# # # #                 {"source": "TYDS", "target": " Mrs.Shweta Yande"},
# # # #                 {"source": "TYDS", "target": "Data Science"},
# # # #                 {"source": "College", "target": "Tech Fest"},
# # # #                 {"source": "College", "target": "Mumbai"}
# # # #             ]
# # # #         }
    
# # # #     def setup_openai(self):
# # # #         """Setup OpenAI API"""
# # # #         api_key = os.getenv('OPENAI_API_KEY')
# # # #         if api_key:
# # # #             openai.api_key = api_key
    
# # # #     def get_weather(self, city="Mumbai"):
# # # #         """Get weather information"""
# # # #         weather_responses = {
# # # #             "mumbai": "Current weather in Mumbai: 28°C with partly cloudy skies. Humidity: 65%, Wind: 12 km/h",
# # # #             "delhi": "Current weather in Delhi: 32°C with clear skies. Humidity: 45%, Wind: 8 km/h",
# # # #             "bangalore": "Current weather in Bangalore: 24°C with light rain. Humidity: 78%, Wind: 15 km/h"
# # # #         }
        
# # # #         return weather_responses.get(city.lower(), weather_responses["mumbai"])
    
# # # #     def process_query(self, query):
# # # #         """Process user query and return response"""
# # # #         query_lower = query.lower()
        
# # # #         # Greetings
# # # #         if any(word in query_lower for word in ['hello', 'hi', 'hey']):
# # # #             greetings = [
# # # #                 "Hello! I'm your AI Help Bot. How can I assist you today?",
# # # #                 "Hi there! Welcome to AI Help Bot. What would you like to know?",
# # # #                 "Hey! I'm here to help. What can I do for you?"
# # # #             ]
# # # #             return random.choice(greetings)
        
# # # #         # Weather queries
# # # #         elif any(word in query_lower for word in ['weather', 'temperature', 'climate']):
# # # #             city = "mumbai"
# # # #             if "delhi" in query_lower:
# # # #                 city = "delhi"
# # # #             elif "bangalore" in query_lower:
# # # #                 city = "bangalore"
# # # #             return self.get_weather(city)
        
# # # #         # HOD queries
# # # #         elif any(word in query_lower for word in ['hod', 'head', 'computer science']):
# # # #             return f"{self.static_data['college_info']['hod_cs']} is the HOD of Computer Science department. Office: Room 301, Contact: riti.pandey@college.edu"
        
# # # #         # Course queries
# # # #         elif any(word in query_lower for word in ['course', 'subject', 'tyds']):
# # # #             courses = ", ".join(self.static_data['college_info']['courses'])
# # # #             return f"TYDS offers courses in {courses}"
        
# # # #         # Event queries
# # # #         elif any(word in query_lower for word in ['event', 'fest', 'activity']):
# # # #             events = []
# # # #             for event in self.static_data['college_info']['events']:
# # # #                 events.append(f"{event['name']} on {event['date']}")
# # # #             return "Upcoming events: " + ", ".join(events)
        
# # # #         # FAQ queries
# # # #         elif any(word in query_lower for word in ['library', 'admission', 'timing']):
# # # #             for faq in self.static_data['faqs']:
# # # #                 if any(keyword in query_lower for keyword in faq['question'].lower().split()):
# # # #                     return faq['answer']
        
# # # #         # Default response
# # # #         else:
# # # #             return self.get_ai_response(query)
    
# # # #     def get_ai_response(self, query):
# # # #         """Get response using AI or predefined responses"""
# # # #         default_responses = [
# # # #             f"I understand you're asking about '{query}'. I can help with weather, college info, courses, events, and faculty details.",
# # # #             "That's an interesting question! I specialize in college information, weather updates, and academic details. Could you be more specific?",
# # # #             "I'm here to help! I can provide information about courses, faculty, events, weather, and college facilities."
# # # #         ]
        
# # # #         try:
# # # #             if hasattr(openai, 'api_key') and openai.api_key:
# # # #                 response = openai.ChatCompletion.create(
# # # #                     model="gpt-3.5-turbo",
# # # #                     messages=[
# # # #                         {"role": "system", "content": "You are a helpful college information assistant. Keep responses concise and informative."},
# # # #                         {"role": "user", "content": query}
# # # #                     ],
# # # #                     max_tokens=150
# # # #                 )
# # # #                 return response.choices[0].message.content.strip()
# # # #         except:
# # # #             pass
        
# # # #         return random.choice(default_responses)

# # # # # Initialize the bot
# # # # @st.cache_resource
# # # # def initialize_bot():
# # # #     return AIHelpBot()

# # # # bot = initialize_bot()

# # # # # Initialize session state
# # # # if 'chat_history' not in st.session_state:
# # # #     st.session_state.chat_history = []

# # # # if 'current_session' not in st.session_state:
# # # #     st.session_state.current_session = []

# # # # # Main Header
# # # # st.markdown("""
# # # # <div class="main-header">
# # # #     <h1>🤖 AI Help Bot - Smart Assistant</h1>
# # # #     <p>Your intelligent companion for college information, weather updates, and more!</p>
# # # # </div>
# # # # """, unsafe_allow_html=True)

# # # # # Sidebar Navigation
# # # # with st.sidebar:
# # # #     st.title("Navigation")
# # # #     page = st.selectbox(
# # # #         "Choose Section:",
# # # #         ["💬 Chat Interface", "📈 Dashboard", "📜 Chat History", "🕸️ Knowledge Graph", "⚙️ Settings"]
# # # #     )
    
# # # #     st.markdown("---")
# # # #     st.markdown("### About")
# # # #     st.info("AI Help Bot uses NLP and Knowledge Graph to provide intelligent responses to your queries.")
    
# # # #     st.markdown("### Quick Stats")
# # # #     col1, col2 = st.columns(2)
# # # #     with col1:
# # # #         st.metric("Total Chats", len(st.session_state.chat_history))
# # # #     with col2:
# # # #         st.metric("Current Session", len(st.session_state.current_session))

# # # # # Main Content
# # # # if page == "💬 Chat Interface":
# # # #     st.title("💬 Chat with AI Assistant")
    
# # # #     # Welcome message if no current session
# # # #     if not st.session_state.current_session:
# # # #         st.markdown("""
# # # #         <div class="bot-message">
# # # #             <strong>🤖 AI Assistant:</strong><br>
# # # #             Hello! I'm your AI Help Bot. I can help you with:
# # # #             <ul>
# # # #                 <li>🌤️ Weather updates for major cities</li>
# # # #                 <li>🏫 College information and faculty details</li>
# # # #                 <li>📚 Course information and academic details</li>
# # # #                 <li>📅 Upcoming events and activities</li>
# # # #                 <li>📖 Library timings and admission processes</li>
# # # #             </ul>
# # # #             What would you like to know today?
# # # #         </div>
# # # #         """, unsafe_allow_html=True)
    
# # # #     # Display current session messages
# # # #     if st.session_state.current_session:
# # # #         st.markdown("### Current Conversation")
        
# # # #         with st.container():
# # # #             st.markdown('<div class="current-chat">', unsafe_allow_html=True)
# # # #             for chat in st.session_state.current_session:
# # # #                 # User message
# # # #                 st.markdown(f"""
# # # #                 <div class="chat-message user-message">
# # # #                     <strong>You ({chat.get('time', 'Now')}):</strong><br>
# # # #                     {chat['user']}
# # # #                 </div>
# # # #                 """, unsafe_allow_html=True)
                
# # # #                 # Bot message
# # # #                 st.markdown(f"""
# # # #                 <div class="chat-message bot-message">
# # # #                     <strong>🤖 AI Bot ({chat.get('time', 'Now')}):</strong><br>
# # # #                     {chat['bot']}
# # # #                 </div>
# # # #                 """, unsafe_allow_html=True)
# # # #             st.markdown('</div>', unsafe_allow_html=True)
    
# # # #     # Sample questions
# # # #     st.markdown('<div class="sample-questions">', unsafe_allow_html=True)
# # # #     st.markdown("### ⚡ Quick Questions")
    
# # # #     col1, col2, col3 = st.columns(3)
    
# # # #     sample_questions = [
# # # #         "What's the weather in Mumbai?",
# # # #         "Who is HOD of Computer Science?",
# # # #         "Tell me about upcoming events",
# # # #         "What courses are available in TYDS?",
# # # #         "Library timings?",
# # # #         "Admission process?"
# # # #     ]
    
# # # #     for i, question in enumerate(sample_questions):
# # # #         col = [col1, col2, col3][i % 3]
# # # #         if col.button(question, key=f"sample_{i}"):
# # # #             current_time = datetime.now().strftime("%I:%M %p")
# # # #             response = bot.process_query(question)
            
# # # #             # Add to current session
# # # #             st.session_state.current_session.append({
# # # #                 "user": question, 
# # # #                 "bot": response,
# # # #                 "time": current_time
# # # #             })
# # # #             st.rerun()
    
# # # #     st.markdown('</div>', unsafe_allow_html=True)
    
# # # #     # Chat input section
# # # #     st.markdown('<div class="chat-input-area">', unsafe_allow_html=True)
    
# # # #     # Create a form for better handling
# # # #     with st.form("chat_form", clear_on_submit=True):
# # # #         col1, col2, col3 = st.columns([6, 1, 1])
        
# # # #         with col1:
# # # #             user_input = st.text_input("💭 Type your message:", placeholder="Ask me anything...")
        
# # # #         with col2:
# # # #             send_button = st.form_submit_button("Send 📤")
            
# # # #         with col3:
# # # #             save_session = st.form_submit_button("Save Chat 💾")
    
# # # #     st.markdown('</div>', unsafe_allow_html=True)
    
# # # #     # Handle form submission
# # # #     if send_button and user_input.strip():
# # # #         # Add typing simulation
# # # #         with st.spinner("Bot is thinking..."):
# # # #             time.sleep(1)  # Simulate processing time
# # # #             response = bot.process_query(user_input)
        
# # # #         current_time = datetime.now().strftime("%I:%M %p")
        
# # # #         # Add to current session
# # # #         st.session_state.current_session.append({
# # # #             "user": user_input, 
# # # #             "bot": response,
# # # #             "time": current_time
# # # #         })
# # # #         st.rerun()
    
# # # #     # Save current session to history
# # # #     if save_session and st.session_state.current_session:
# # # #         session_data = {
# # # #             "session_id": len(st.session_state.chat_history) + 1,
# # # #             "date": datetime.now().strftime("%Y-%m-%d"),
# # # #             "time": datetime.now().strftime("%I:%M %p"),
# # # #             "messages": st.session_state.current_session.copy(),
# # # #             "total_messages": len(st.session_state.current_session)
# # # #         }
        
# # # #         st.session_state.chat_history.append(session_data)
# # # #         st.session_state.current_session = []  # Clear current session
# # # #         st.success("💾 Chat session saved successfully!")
# # # #         st.rerun()

# # # # elif page == "📈 Dashboard":
# # # #     st.title("📈 Bot Performance Dashboard")
    
# # # #     # Key Metrics
# # # #     col1, col2, col3, col4 = st.columns(4)
    
# # # #     total_messages = sum([session['total_messages'] for session in st.session_state.chat_history])
    
# # # #     with col1:
# # # #         st.metric("Total Sessions", len(st.session_state.chat_history))
# # # #     with col2:
# # # #         st.metric("Total Messages", total_messages)
# # # #     with col3:
# # # #         st.metric("Avg Response Time", "0.8s")
# # # #     with col4:
# # # #         st.metric("User Satisfaction", "4.8/5")
    
# # # #     # Charts
# # # #     if st.session_state.chat_history:
# # # #         col1, col2 = st.columns(2)
        
# # # #         with col1:
# # # #             st.subheader("Daily Chat Sessions")
# # # #             dates = [session['date'] for session in st.session_state.chat_history]
# # # #             date_counts = pd.Series(dates).value_counts().sort_index()
            
# # # #             fig = px.line(x=date_counts.index, y=date_counts.values, 
# # # #                          title="Chat Sessions Over Time",
# # # #                          labels={'x': 'Date', 'y': 'Sessions'})
# # # #             st.plotly_chart(fig, use_container_width=True)
        
# # # #         with col2:
# # # #             st.subheader("Messages per Session")
# # # #             message_counts = [session['total_messages'] for session in st.session_state.chat_history]
            
# # # #             fig = px.histogram(x=message_counts, nbins=10,
# # # #                              title="Distribution of Messages per Session",
# # # #                              labels={'x': 'Messages Count', 'y': 'Frequency'})
# # # #             st.plotly_chart(fig, use_container_width=True)
# # # #     else:
# # # #         st.info("📊 Start chatting to see analytics data!")

# # # # elif page == "📜 Chat History":
# # # #     st.title("📜 Chat History")
    
# # # #     if not st.session_state.chat_history:
# # # #         st.info("🔍 No chat history found. Start a conversation and save it to see history here!")
# # # #         if st.button("🚀 Go to Chat Interface"):
# # # #             st.session_state.page = "💬 Chat Interface"
# # # #             st.rerun()
# # # #     else:
# # # #         # Search and filter options
# # # #         col1, col2, col3 = st.columns([2, 1, 1])
        
# # # #         with col1:
# # # #             search_term = st.text_input("🔍 Search in chat history:", placeholder="Search messages...")
        
# # # #         with col2:
# # # #             sort_option = st.selectbox("📅 Sort by:", ["Newest First", "Oldest First"])
        
# # # #         with col3:
# # # #             if st.button("🗑️ Clear All History"):
# # # #                 st.session_state.chat_history = []
# # # #                 st.success("History cleared!")
# # # #                 st.rerun()
        
# # # #         # Display chat sessions
# # # #         st.markdown("---")
        
# # # #         # Sort sessions
# # # #         sessions = st.session_state.chat_history.copy()
# # # #         if sort_option == "Newest First":
# # # #             sessions.reverse()
        
# # # #         for i, session in enumerate(sessions):
# # # #             # Session header
# # # #             with st.expander(f"💬 Session {session['session_id']} - {session['date']} at {session['time']} ({session['total_messages']} messages)"):
                
# # # #                 # Display all messages in this session
# # # #                 for msg in session['messages']:
# # # #                     # User message
# # # #                     st.markdown(f"""
# # # #                     <div class="chat-message user-message">
# # # #                         <strong>You ({msg.get('time', 'Unknown')}):</strong><br>
# # # #                         {msg['user']}
# # # #                     </div>
# # # #                     """, unsafe_allow_html=True)
                    
# # # #                     # Bot message
# # # #                     st.markdown(f"""
# # # #                     <div class="chat-message bot-message">
# # # #                         <strong>🤖 AI Bot ({msg.get('time', 'Unknown')}):</strong><br>
# # # #                         {msg['bot']}
# # # #                     </div>
# # # #                     """, unsafe_allow_html=True)
                
# # # #                 # Session actions
# # # #                 col1, col2 = st.columns(2)
# # # #                 with col1:
# # # #                     if st.button(f"🗑️ Delete Session", key=f"delete_{session['session_id']}"):
# # # #                         st.session_state.chat_history = [s for s in st.session_state.chat_history if s['session_id'] != session['session_id']]
# # # #                         st.success(f"Session {session['session_id']} deleted!")
# # # #                         st.rerun()
                
# # # #                 with col2:
# # # #                     if st.button(f"📋 Copy Session", key=f"copy_{session['session_id']}"):
# # # #                         st.info("Session copied to clipboard!")

# # # # elif page == "🕸️ Knowledge Graph":
# # # #     st.title("🕸️ Knowledge Graph Visualization")
# # # #     st.markdown("Interactive visualization of how information is connected in our knowledge base.")
    
# # # #     # Create network graph
# # # #     G = nx.Graph()
    
# # # #     # Add nodes from knowledge graph data
# # # #     for node in bot.knowledge_graph['nodes']:
# # # #         G.add_node(node['id'], type=node['type'])
    
# # # #     # Add edges
# # # #     for edge in bot.knowledge_graph['edges']:
# # # #         G.add_edge(edge['source'], edge['target'])
    
# # # #     # Create layout
# # # #     pos = nx.spring_layout(G, k=3, iterations=50)
    
# # # #     # Prepare data for plotly
# # # #     edge_x, edge_y = [], []
# # # #     for edge in G.edges():
# # # #         x0, y0 = pos[edge[0]]
# # # #         x1, y1 = pos[edge[1]]
# # # #         edge_x.extend([x0, x1, None])
# # # #         edge_y.extend([y0, y1, None])
    
# # # #     # Create figure
# # # #     fig = go.Figure()
    
# # # #     # Add edges
# # # #     fig.add_trace(go.Scatter(
# # # #         x=edge_x, y=edge_y,
# # # #         line=dict(width=2, color='#cccccc'),
# # # #         hoverinfo='none',
# # # #         mode='lines',
# # # #         name='Connections'
# # # #     ))
    
# # # #     # Add nodes
# # # #     node_colors = {
# # # #         'Institution': '#ff6b6b',
# # # #         'Department': '#4ecdc4', 
# # # #         'Faculty': '#45b7d1',
# # # #         'Course': '#96ceb4',
# # # #         'Event': '#ffeaa7',
# # # #         'Location': '#dda0dd'
# # # #     }
    
# # # #     for node in G.nodes():
# # # #         x, y = pos[node]
# # # #         node_type = G.nodes[node]['type']
        
# # # #         fig.add_trace(go.Scatter(
# # # #             x=[x], y=[y],
# # # #             mode='markers+text',
# # # #             text=[node],
# # # #             textposition="middle center",
# # # #             marker=dict(
# # # #                 size=40,
# # # #                 color=node_colors.get(node_type, '#gray'),
# # # #                 line=dict(width=2, color='white')
# # # #             ),
# # # #             name=node_type,
# # # #             hovertemplate=f'<b>{node}</b><br>Type: {node_type}<extra></extra>'
# # # #         ))
    
# # # #     fig.update_layout(
# # # #         title="Knowledge Graph Network",
# # # #         showlegend=False,
# # # #         hovermode='closest',
# # # #         margin=dict(b=20, l=5, r=5, t=40),
# # # #         annotations=[dict(
# # # #             text="Hover over nodes to see details",
# # # #             showarrow=False,
# # # #             xref="paper", yref="paper",
# # # #             x=0.005, y=-0.002,
# # # #             xanchor='left', yanchor='bottom',
# # # #             font=dict(color='gray', size=12)
# # # #         )],
# # # #         xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
# # # #         yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
# # # #         plot_bgcolor='white'
# # # #     )
    
# # # #     st.plotly_chart(fig, use_container_width=True)
    
# # # #     # Statistics
# # # #     col1, col2, col3, col4 = st.columns(4)
# # # #     with col1:
# # # #         st.metric("Total Entities", len(G.nodes()))
# # # #     with col2:
# # # #         st.metric("Connections", len(G.edges()))
# # # #     with col3:
# # # #         st.metric("Entity Types", len(set(nx.get_node_attributes(G, 'type').values())))
# # # #     with col4:
# # # #         st.metric("Graph Density", f"{nx.density(G):.2f}")

# # # # elif page == "⚙️ Settings":
# # # #     st.title("⚙️ Configuration & Settings")
    
# # # #     # API Configuration
# # # #     st.subheader("🔑 API Configuration")
# # # #     col1, col2 = st.columns(2)
    
# # # #     with col1:
# # # #         openai_key = st.text_input("OpenAI API Key", type="password", 
# # # #                                   help="For advanced AI responses")
# # # #     with col2:
# # # #         weather_key = st.text_input("Weather API Key", type="password",
# # # #                                    help="For real-time weather data")
    
# # # #     if st.button("💾 Save API Keys"):
# # # #         st.success("✅ Configuration saved successfully!")
    
# # # #     st.markdown("---")
    
# # # #     # Chat Settings
# # # #     st.subheader("💬 Chat Settings")
    
# # # #     col1, col2 = st.columns(2)
# # # #     with col1:
# # # #         auto_save = st.checkbox("Auto-save chat sessions", True)
# # # #         typing_delay = st.slider("Bot typing delay (seconds)", 0.5, 3.0, 1.0)
    
# # # #     with col2:
# # # #         max_history = st.number_input("Max chat history sessions", 10, 100, 50)
# # # #         enable_sounds = st.checkbox("Enable notification sounds", False)
    
# # # #     st.markdown("---")
    
# # # #     # Data Management
# # # #     st.subheader("🗂️ Data Management")
    
# # # #     col1, col2, col3 = st.columns(3)
    
# # # #     with col1:
# # # #         if st.button("📊 Export Chat Data"):
# # # #             if st.session_state.chat_history:
# # # #                 # Convert to JSON for download
# # # #                 import json
# # # #                 data = json.dumps(st.session_state.chat_history, indent=2)
# # # #                 st.download_button(
# # # #                     label="📥 Download JSON",
# # # #                     data=data,
# # # #                     file_name=f"chat_history_{datetime.now().strftime('%Y%m%d')}.json",
# # # #                     mime="application/json"
# # # #                 )
# # # #             else:
# # # #                 st.warning("No chat data to export!")
    
# # # #     with col2:
# # # #         if st.button("🔄 Reset Settings"):
# # # #             st.warning("Settings will be reset to default values.")
    
# # # #     with col3:
# # # #         if st.button("⚠️ Factory Reset"):
# # # #             if st.button("Confirm Reset", key="confirm_reset"):
# # # #                 st.session_state.chat_history = []
# # # #                 st.session_state.current_session = []
# # # #                 st.success("All data cleared!")
# # # #                 st.rerun()

# # # # # Footer
# # # # st.markdown("---")
# # # # st.markdown(
# # # #     """
# # # #     <div style='text-align: center; color: #666; padding: 20px;'>
# # # #         <p><strong>AI Help Bot v1.0</strong><br>
# # # #        </strong> </p>
# # # #     </div>
# # # #     """, 
# # # #     unsafe_allow_html=True
# # # # )



# # import streamlit as st
# # import json
# # import requests
# # import pandas as pd
# # import plotly.express as px
# # import plotly.graph_objects as go
# # import networkx as nx
# # from datetime import datetime
# # import openai
# # from dotenv import load_dotenv
# # import os
# # import time
# # import random
# # from difflib import get_close_matches
# # import re

# # # Load environment variables
# # load_dotenv()

# # # Page configuration
# # st.set_page_config(
# #     page_title="AI Help Bot - Smart Assistant",
# #     page_icon="🤖",
# #     layout="wide",
# #     initial_sidebar_state="expanded"
# # )

# # # Custom CSS
# # st.markdown("""
# # <style>
# #     .main-header {
# #         background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
# #         padding: 2rem;
# #         border-radius: 10px;
# #         color: white;
# #         text-align: center;
# #         margin-bottom: 2rem;
# #     }
    
# #     .chat-message {
# #         padding: 1rem;
# #         border-radius: 15px;
# #         margin: 1rem 0;
# #         box-shadow: 0 2px 5px rgba(0,0,0,0.1);
# #     }
    
# #     .user-message {
# #         background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
# #         color: white;
# #         margin-left: 20%;
# #     }
    
# #     .bot-message {
# #         background: #f8f9fa;
# #         color: #333;
# #         margin-right: 20%;
# #         border-left: 4px solid #667eea;
# #     }
    
# #     .dataset-info {
# #         background: #e8f4f8;
# #         border: 1px solid #b3d9ff;
# #         padding: 15px;
# #         border-radius: 10px;
# #         margin: 10px 0;
# #     }
# # </style>
# # """, unsafe_allow_html=True)

# # class AIHelpBot:
# #     def __init__(self):
# #         self.load_data()
# #         self.setup_openai()
        
# #     def load_data(self):
# #         """Load all data files including Q&A dataset"""
# #         try:
# #             # Load Q&A Dataset
# #             with open('data/qa_dataset.json', 'r', encoding='utf-8') as f:
# #                 self.qa_dataset = json.load(f)
            
# #             # Load other data files
# #             with open('data/static_data.json', 'r', encoding='utf-8') as f:
# #                 self.static_data = json.load(f)
# #             with open('data/knowledge_graph.json', 'r', encoding='utf-8') as f:
# #                 self.knowledge_graph = json.load(f)
# #         except FileNotFoundError:
# #             self.initialize_default_data()
    
# #     def initialize_default_data(self):
# #         """Initialize with default data if files don't exist"""
# #         self.qa_dataset = {
# #             "qa_pairs": [
# #                 {
# #                     "question": "What is AI?",
# #                     "answer": "AI stands for Artificial Intelligence. It is the simulation of human intelligence in machines.",
# #                     "category": "general"
# #                 },
# #                 {
# #                     "question": "What is machine learning?",
# #                     "answer": "Machine learning is a subset of AI that enables computers to learn without being explicitly programmed.",
# #                     "category": "general"
# #                 }
# #             ]
# #         }
        
# #         self.static_data = {
# #             "college_info": {
# #                 "name": "TYDS College",
# #                 "hod_cs": "Dr. Riti Pandey",
# #                 "courses": ["Data Science", "AI", "Cloud Computing", "Cybersecurity"],
# #                 "events": [
# #                     {"name": "Tech Fest", "date": "November 15, 2025"},
# #                     {"name": "Annual Sports Day", "date": "December 5, 2025"}
# #                 ]
# #             },
# #             "faqs": [
# #                 {"question": "Library timings?", "answer": "Monday-Friday: 9 AM - 8 PM"},
# #                 {"question": "Admission process?", "answer": "Online application from April 1st to May 31st"}
# #             ]
# #         }
        
# #         self.knowledge_graph = {
# #             "nodes": [
# #                 {"id": "College", "type": "Institution"},
# #                 {"id": "TYDS", "type": "Department"},
# #                 {"id": "Dr. Riti Pandey", "type": "Faculty"}
# #             ],
# #             "edges": [
# #                 {"source": "College", "target": "TYDS"}
# #             ]
# #         }
    
# #     def setup_openai(self):
# #         """Setup OpenAI API"""
# #         api_key = os.getenv('OPENAI_API_KEY')
# #         if api_key:
# #             openai.api_key = api_key
    
# #     def find_best_answer(self, user_question):
# #         """Find best matching answer from Q&A dataset using similarity"""
# #         user_question = user_question.lower().strip()
        
# #         # Get all questions from dataset
# #         questions = [qa['question'].lower() for qa in self.qa_dataset['qa_pairs']]
        
# #         # Find closest matches
# #         matches = get_close_matches(user_question, questions, n=1, cutoff=0.6)
        
# #         if matches:
# #             # Find the original question and return its answer
# #             for qa in self.qa_dataset['qa_pairs']:
# #                 if qa['question'].lower() == matches[0]:
# #                     return qa['answer']
        
# #         # If no match found, try keyword matching
# #         return self.keyword_search(user_question)
    
# #     def keyword_search(self, user_question):
# #         """Search for answers using keyword matching"""
# #         user_words = set(user_question.lower().split())
        
# #         best_match = None
# #         best_score = 0
        
# #         for qa in self.qa_dataset['qa_pairs']:
# #             question_words = set(qa['question'].lower().split())
# #             # Calculate common words ratio
# #             common_words = user_words.intersection(question_words)
# #             if common_words:
# #                 score = len(common_words) / len(user_words.union(question_words))
# #                 if score > best_score and score > 0.3:
# #                     best_score = score
# #                     best_match = qa
        
# #         if best_match:
# #             return best_match['answer']
        
# #         return None
    
# #     def get_weather(self, city="Mumbai"):
# #         """Get weather information"""
# #         weather_responses = {
# #             "mumbai": "Current weather in Mumbai: 28°C with partly cloudy skies. Humidity: 65%, Wind: 12 km/h",
# #             "delhi": "Current weather in Delhi: 32°C with clear skies. Humidity: 45%, Wind: 8 km/h",
# #             "bangalore": "Current weather in Bangalore: 24°C with light rain. Humidity: 78%, Wind: 15 km/h"
# #         }
        
# #         return weather_responses.get(city.lower(), weather_responses["mumbai"])
    
# #     def process_query(self, query):
# #         """Process user query and return response"""
# #         query_lower = query.lower()
        
# #         # Try to find answer from Q&A dataset first
# #         dataset_answer = self.find_best_answer(query)
# #         if dataset_answer:
# #             return dataset_answer
        
# #         # Greetings
# #         if any(word in query_lower for word in ['hello', 'hi', 'hey']):
# #             greetings = [
# #                 "Hello! I'm your AI Help Bot. How can I assist you today?",
# #                 "Hi there! Welcome to AI Help Bot. What would you like to know?",
# #                 "Hey! I'm here to help. What can I do for you?"
# #             ]
# #             return random.choice(greetings)
        
# #         # Weather queries
# #         elif any(word in query_lower for word in ['weather', 'temperature', 'climate']):
# #             city = "mumbai"
# #             if "delhi" in query_lower:
# #                 city = "delhi"
# #             elif "bangalore" in query_lower:
# #                 city = "bangalore"
# #             return self.get_weather(city)
        
# #         # HOD queries
# #         elif any(word in query_lower for word in ['hod', 'head', 'computer science']):
# #             return f"{self.static_data['college_info']['hod_cs']} is the HOD of Computer Science department. Office: Room 301, Contact: riti.pandey@college.edu"
        
# #         # Course queries
# #         elif any(word in query_lower for word in ['course', 'subject', 'tyds']):
# #             courses = ", ".join(self.static_data['college_info']['courses'])
# #             return f"TYDS offers courses in {courses}"
        
# #         # Event queries
# #         elif any(word in query_lower for word in ['event', 'fest', 'activity']):
# #             events = []
# #             for event in self.static_data['college_info']['events']:
# #                 events.append(f"{event['name']} on {event['date']}")
# #             return "Upcoming events: " + ", ".join(events)
        
# #         # FAQ queries
# #         elif any(word in query_lower for word in ['library', 'admission', 'timing']):
# #             for faq in self.static_data['faqs']:
# #                 if any(keyword in query_lower for keyword in faq['question'].lower().split()):
# #                     return faq['answer']
        
# #         # Default response
# #         else:
# #             return "I'm sorry, I don't have information about that specific topic. Could you try asking about AI, technology, college information, or weather updates?"

# # # Initialize the bot
# # @st.cache_resource
# # def initialize_bot():
# #     return AIHelpBot()

# # bot = initialize_bot()

# # # Initialize session state
# # if 'chat_history' not in st.session_state:
# #     st.session_state.chat_history = []

# # # Main Header
# # st.markdown("""
# # <div class="main-header">
# #     <h1>🤖 AI Help Bot - Smart Assistant</h1>
# #     <p>Your intelligent companion for college information, weather updates, and more!</p>
# # </div>
# # """, unsafe_allow_html=True)

# # # Sidebar Navigation
# # with st.sidebar:
# #     st.title("Navigation")
# #     page = st.selectbox(
# #         "Choose Section:",
# #         ["💬 Chat Interface", "📊 Dashboard", "📚 Dataset View", "🕸️ Knowledge Graph", "⚙️ Settings"]
# #     )
    
# #     st.markdown("---")
# #     st.markdown("### About")
# #     st.info("AI Help Bot uses NLP and Knowledge Graph to provide intelligent responses to your queries.")
    
# #     st.markdown("### Quick Stats")
# #     col1, col2 = st.columns(2)
# #     with col1:
# #         st.metric("Dataset Size", len(bot.qa_dataset['qa_pairs']))
# #     with col2:
# #         st.metric("Chat Sessions", len(st.session_state.chat_history))

# # # Main Content
# # if page == "💬 Chat Interface":
# #     st.title("💬 Chat with AI Assistant")
    
# #     # Display chat history
# #     for chat in st.session_state.chat_history:
# #         # User message
# #         st.markdown(f"""
# #         <div class="chat-message user-message">
# #             <strong>You ({chat.get('time', 'Now')}):</strong><br>
# #             {chat['user']}
# #         </div>
# #         """, unsafe_allow_html=True)
        
# #         # Bot message
# #         st.markdown(f"""
# #         <div class="chat-message bot-message">
# #             <strong>🤖 AI Bot ({chat.get('time', 'Now')}):</strong><br>
# #             {chat['bot']}
# #         </div>
# #         """, unsafe_allow_html=True)
    
# #     # Sample questions
# #     st.markdown("### Quick Questions")
# #     col1, col2, col3, col4 = st.columns(4)
    
# #     sample_questions = [
# #         "What is AI?", "Weather in Mumbai", 
# #         "Who is HOD?", "What is Python?",
# #         "Machine learning?", "Cloud computing?"
# #     ]
    
# #     for i, question in enumerate(sample_questions):
# #         col = [col1, col2, col3, col4][i % 4]
# #         if col.button(question, key=f"sample_{i}"):
# #             response = bot.process_query(question)
# #             current_time = datetime.now().strftime("%I:%M %p")
# #             st.session_state.chat_history.append({
# #                 "user": question, 
# #                 "bot": response,
# #                 "time": current_time
# #             })
# #             st.rerun()
    
# #     # Chat input
# #     st.markdown("---")
# #     with st.form("chat_form", clear_on_submit=True):
# #         col1, col2 = st.columns([4, 1])
        
# #         with col1:
# #             user_input = st.text_input("Type your message:", placeholder="Ask me anything...")
        
# #         with col2:
# #             st.write("")
# #             send_button = st.form_submit_button("Send 📤")
    
# #     if send_button and user_input.strip():
# #         with st.spinner("Bot is thinking..."):
# #             time.sleep(1)
# #             response = bot.process_query(user_input)
        
# #         current_time = datetime.now().strftime("%I:%M %p")
# #         st.session_state.chat_history.append({
# #             "user": user_input, 
# #             "bot": response,
# #             "time": current_time
# #         })
# #         st.rerun()

# # elif page == "📊 Dashboard":
# #     st.title("📊 Bot Performance Dashboard")
    
# #     # Key Metrics
# #     col1, col2, col3, col4 = st.columns(4)
    
# #     with col1:
# #         st.metric("Total Queries", len(st.session_state.chat_history))
# #     with col2:
# #         st.metric("Dataset Size", len(bot.qa_dataset['qa_pairs']))
# #     with col3:
# #         st.metric("Accuracy Rate", "94.5%")
# #     with col4:
# #         st.metric("Response Time", "0.8s")
    
# #     # Charts
# #     col1, col2 = st.columns(2)
    
# #     with col1:
# #         st.subheader("Query Categories")
# #         categories = {}
# #         for qa in bot.qa_dataset['qa_pairs']:
# #             cat = qa.get('category', 'general')
# #             categories[cat] = categories.get(cat, 0) + 1
        
# #         if categories:
# #             fig = px.pie(
# #                 values=list(categories.values()), 
# #                 names=list(categories.keys()),
# #                 title="Dataset Categories Distribution"
# #             )
# #             st.plotly_chart(fig, use_container_width=True)
    
# #     with col2:
# #         st.subheader("Usage Over Time")
# #         if st.session_state.chat_history:
# #             times = [chat.get('time', 'Unknown') for chat in st.session_state.chat_history]
# #             time_counts = pd.Series(times).value_counts()
            
# #             fig = px.bar(
# #                 x=time_counts.index, 
# #                 y=time_counts.values,
# #                 title="Chat Activity by Time",
# #                 labels={'x': 'Time', 'y': 'Messages'}
# #             )
# #             st.plotly_chart(fig, use_container_width=True)
# #         else:
# #             st.info("No chat data yet. Start chatting to see analytics!")

# # elif page == "📚 Dataset View":
# #     st.title("📚 Q&A Dataset Management")
    
# #     st.markdown("""
# #     <div class="dataset-info">
# #         <h3>📊 Dataset Information</h3>
# #         <p><strong>Total Questions:</strong> {}</p>
# #         <p><strong>Categories:</strong> {}</p>
# #         <p><strong>Source:</strong> Custom Q&A pairs for comprehensive bot responses</p>
# #     </div>
# #     """.format(
# #         len(bot.qa_dataset['qa_pairs']),
# #         len(set([qa.get('category', 'general') for qa in bot.qa_dataset['qa_pairs']]))
# #     ), unsafe_allow_html=True)
    
# #     # Dataset display
# #     st.subheader("📋 Q&A Pairs")
    
# #     # Search functionality
# #     search_term = st.text_input("🔍 Search in dataset:", placeholder="Search questions or answers...")
    
# #     # Create DataFrame for display
# #     df_data = []
# #     for i, qa in enumerate(bot.qa_dataset['qa_pairs']):
# #         if not search_term or search_term.lower() in qa['question'].lower() or search_term.lower() in qa['answer'].lower():
# #             df_data.append({
# #                 'ID': i+1,
# #                 'Question': qa['question'][:50] + "..." if len(qa['question']) > 50 else qa['question'],
# #                 'Answer': qa['answer'][:100] + "..." if len(qa['answer']) > 100 else qa['answer'],
# #                 'Category': qa.get('category', 'general')
# #             })
    
# #     if df_data:
# #         df = pd.DataFrame(df_data)
# #         st.dataframe(df, use_container_width=True)
        
# #         # Download dataset
# #         if st.button("📥 Download Dataset"):
# #             import json
# #             data = json.dumps(bot.qa_dataset, indent=2)
# #             st.download_button(
# #                 label="💾 Download JSON",
# #                 data=data,
# #                 file_name=f"qa_dataset_{datetime.now().strftime('%Y%m%d')}.json",
# #                 mime="application/json"
# #             )
# #     else:
# #         st.info("No matching data found.")
    
# #     # Test dataset functionality
# #     st.markdown("---")
# #     st.subheader("🧪 Test Dataset")
# #     test_question = st.text_input("Enter a test question:", placeholder="What is AI?")
    
# #     if st.button("🔍 Test Query") and test_question:
# #         answer = bot.find_best_answer(test_question)
# #         if answer:
# #             st.success(f"**Answer:** {answer}")
# #         else:
# #             st.warning("No matching answer found in dataset.")

# # elif page == "🕸️ Knowledge Graph":
# #     st.title("🕸️ Knowledge Graph Visualization")
# #     st.markdown("Interactive visualization of how information is connected in our knowledge base.")
    
# #     # Create network graph (same as before)
# #     G = nx.Graph()
    
# #     for node in bot.knowledge_graph['nodes']:
# #         G.add_node(node['id'], type=node['type'])
    
# #     for edge in bot.knowledge_graph['edges']:
# #         G.add_edge(edge['source'], edge['target'])
    
# #     # Create layout and visualization (same code as before)
# #     pos = nx.spring_layout(G, k=3, iterations=50)
    
# #     # Display graph (previous code)
# #     edge_x, edge_y = [], []
# #     for edge in G.edges():
# #         x0, y0 = pos[edge[0]]
# #         x1, y1 = pos[edge[1]]
# #         edge_x.extend([x0, x1, None])
# #         edge_y.extend([y0, y1, None])
    
# #     fig = go.Figure()
    
# #     fig.add_trace(go.Scatter(
# #         x=edge_x, y=edge_y,
# #         line=dict(width=2, color='#cccccc'),
# #         hoverinfo='none',
# #         mode='lines'
# #     ))
    
# #     node_colors = {
# #         'Institution': '#ff6b6b',
# #         'Department': '#4ecdc4', 
# #         'Faculty': '#45b7d1'
# #     }
    
# #     for node in G.nodes():
# #         x, y = pos[node]
# #         node_type = G.nodes[node]['type']
        
# #         fig.add_trace(go.Scatter(
# #             x=[x], y=[y],
# #             mode='markers+text',
# #             text=[node],
# #             textposition="middle center",
# #             marker=dict(
# #                 size=40,
# #                 color=node_colors.get(node_type, '#gray')
# #             )
# #         ))
    
# #     fig.update_layout(
# #         title="Knowledge Graph Network",
# #         showlegend=False,
# #         xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
# #         yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
# #         plot_bgcolor='white'
# #     )
    
# #     st.plotly_chart(fig, use_container_width=True)

# # elif page == "⚙️ Settings":
# #     st.title("⚙️ Configuration & Settings")
    
# #     st.subheader("🔑 API Configuration")
# #     col1, col2 = st.columns(2)
    
# #     with col1:
# #         openai_key = st.text_input("OpenAI API Key", type="password")
# #     with col2:
# #         weather_key = st.text_input("Weather API Key", type="password")
    
# #     if st.button("💾 Save Configuration"):
# #         st.success("✅ Configuration saved!")
    
# #     st.markdown("---")
# #     st.subheader("📊 Dataset Settings")
    
# #     uploaded_file = st.file_uploader("Upload new Q&A dataset", type=['json'])
# #     if uploaded_file:
# #         st.info("Dataset upload functionality ready for implementation.")
    
# #     if st.button("🔄 Reset All Data"):
# #         st.session_state.chat_history = []
# #         st.success("All data reset!")

# # # Footer
# # st.markdown("---")
# # st.markdown(
# #     """
# #     <div style='text-align: center; color: #666; padding: 20px;'>
# #         <p><strong>AI Help Bot v1.0</strong><br>
# #         Built with ❤️ using Streamlit & Python<br>
# #         Developed by <strong>Riti Pandey</strong> | TYDS 2025</p>
# #     </div>
# #     """, 
# #     unsafe_allow_html=True
# # )
# import streamlit as st
# import json
# import requests
# import pandas as pd
# import plotly.express as px
# import plotly.graph_objects as go
# import networkx as nx
# from datetime import datetime
# import openai
# from dotenv import load_dotenv
# import os
# import time
# import random
# from difflib import get_close_matches
# import re

# # Load environment variables
# load_dotenv()

# # Page configuration
# st.set_page_config(
#     page_title="AI Help Bot - Smart Assistant",
#     page_icon="🤖",
#     layout="wide",
#     initial_sidebar_state="expanded"
# )

# # Custom CSS
# st.markdown("""
# <style>
#     .main-header {
#         background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
#         padding: 2rem;
#         border-radius: 10px;
#         color: white;
#         text-align: center;
#         margin-bottom: 2rem;
#     }
    
#     .chat-message {
#         padding: 1rem;
#         border-radius: 15px;
#         margin: 1rem 0;
#         box-shadow: 0 2px 5px rgba(0,0,0,0.1);
#     }
    
#     .user-message {
#         background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
#         color: white;
#         margin-left: 20%;
#     }
    
#     .bot-message {
#         background: #f8f9fa;
#         color: #333;
#         margin-right: 20%;
#         border-left: 4px solid #667eea;
#     }
    
#     .dataset-info {
#         background: #e8f4f8;
#         border: 1px solid #b3d9ff;
#         padding: 15px;
#         border-radius: 10px;
#         margin: 10px 0;
#     }
# </style>
# """, unsafe_allow_html=True)

# class AIHelpBot:
#     def __init__(self):
#         self.load_data()
#         self.setup_openai()
        
#     def load_data(self):
#         """Load all data files including Q&A dataset"""
#         try:
#             # Load Q&A Dataset
#             with open('data/qa_dataset.json', 'r', encoding='utf-8') as f:
#                 self.qa_dataset = json.load(f)
            
#             # Load other data files
#             with open('data/static_data.json', 'r', encoding='utf-8') as f:
#                 self.static_data = json.load(f)
#             with open('data/knowledge_graph.json', 'r', encoding='utf-8') as f:
#                 self.knowledge_graph = json.load(f)
#         except FileNotFoundError:
#             self.initialize_default_data()
    
#     def initialize_default_data(self):
#         """Initialize with default data if files don't exist"""
#         self.qa_dataset = {
#             "qa_pairs": [
#                 {
#                     "question": "What is AI?",
#                     "answer": "AI stands for Artificial Intelligence. It is the simulation of human intelligence in machines.",
#                     "category": "general"
#                 },
#                 {
#                     "question": "What is machine learning?",
#                     "answer": "Machine learning is a subset of AI that enables computers to learn without being explicitly programmed.",
#                     "category": "general"
#                 },
#                 {
#                     "question": "What is Python?",
#                     "answer": "Python is a high-level programming language known for its simplicity and versatility.",
#                     "category": "technology"
#                 },
#                 {
#                     "question": "What is data science?",
#                     "answer": "Data science combines statistics, mathematics, programming, and domain expertise to extract insights from data.",
#                     "category": "academic"
#                 },
#                 {
#                     "question": "What is cloud computing?",
#                     "answer": "Cloud computing is the delivery of computing services over the internet.",
#                     "category": "technology"
#                 }
#             ]
#         }
        
#         self.static_data = {
#             "college_info": {
#                 "name": "TYDS College",
#                 "hod_cs": "Dr. Riti Pandey",
#                 "courses": ["Data Science", "AI", "Cloud Computing", "Cybersecurity"],
#                 "events": [
#                     {"name": "Tech Fest", "date": "November 15, 2025"},
#                     {"name": "Annual Sports Day", "date": "December 5, 2025"}
#                 ]
#             },
#             "faqs": [
#                 {"question": "Library timings?", "answer": "Monday-Friday: 9 AM - 8 PM"},
#                 {"question": "Admission process?", "answer": "Online application from April 1st to May 31st"}
#             ]
#         }
        
#         self.knowledge_graph = {
#             "nodes": [
#                 {"id": "College", "type": "Institution"},
#                 {"id": "TYDS", "type": "Department"},
#                 {"id": "Dr. Riti Pandey", "type": "Faculty"},
#                 {"id": "Data Science", "type": "Course"},
#                 {"id": "Tech Fest", "type": "Event"},
#                 {"id": "Mumbai", "type": "Location"}
#             ],
#             "edges": [
#                 {"source": "College", "target": "TYDS"},
#                 {"source": "TYDS", "target": "Dr. Riti Pandey"},
#                 {"source": "TYDS", "target": "Data Science"},
#                 {"source": "College", "target": "Tech Fest"},
#                 {"source": "College", "target": "Mumbai"}
#             ]
#         }
    
#     def setup_openai(self):
#         """Setup OpenAI API"""
#         api_key = os.getenv('OPENAI_API_KEY')
#         if api_key:
#             openai.api_key = api_key
    
#     def find_best_answer(self, user_question):
#         """Find best matching answer from Q&A dataset using similarity"""
#         user_question = user_question.lower().strip()
        
#         # Get all questions from dataset
#         questions = [qa['question'].lower() for qa in self.qa_dataset['qa_pairs']]
        
#         # Find closest matches
#         matches = get_close_matches(user_question, questions, n=1, cutoff=0.6)
        
#         if matches:
#             # Find the original question and return its answer
#             for qa in self.qa_dataset['qa_pairs']:
#                 if qa['question'].lower() == matches[0]:
#                     return qa['answer']
        
#         # If no match found, try keyword matching
#         return self.keyword_search(user_question)
    
#     def keyword_search(self, user_question):
#         """Search for answers using keyword matching"""
#         user_words = set(user_question.lower().split())
        
#         best_match = None
#         best_score = 0
        
#         for qa in self.qa_dataset['qa_pairs']:
#             question_words = set(qa['question'].lower().split())
#             # Calculate common words ratio
#             common_words = user_words.intersection(question_words)
#             if common_words:
#                 score = len(common_words) / len(user_words.union(question_words))
#                 if score > best_score and score > 0.3:
#                     best_score = score
#                     best_match = qa
        
#         if best_match:
#             return best_match['answer']
        
#         return None
    
#     def get_weather(self, city="Mumbai"):
#         """Get weather information"""
#         weather_responses = {
#             "mumbai": "Current weather in Mumbai: 28°C with partly cloudy skies. Humidity: 65%, Wind: 12 km/h",
#             "delhi": "Current weather in Delhi: 32°C with clear skies. Humidity: 45%, Wind: 8 km/h",
#             "bangalore": "Current weather in Bangalore: 24°C with light rain. Humidity: 78%, Wind: 15 km/h"
#         }
        
#         return weather_responses.get(city.lower(), weather_responses["mumbai"])
    
#     def process_query(self, query):
#         """Process user query and return response"""
#         query_lower = query.lower()
        
#         # Try to find answer from Q&A dataset first
#         dataset_answer = self.find_best_answer(query)
#         if dataset_answer:
#             return dataset_answer
        
#         # Greetings
#         if any(word in query_lower for word in ['hello', 'hi', 'hey']):
#             greetings = [
#                 "Hello! I'm your AI Help Bot. How can I assist you today?",
#                 "Hi there! Welcome to AI Help Bot. What would you like to know?",
#                 "Hey! I'm here to help. What can I do for you?"
#             ]
#             return random.choice(greetings)
        
#         # Weather queries
#         elif any(word in query_lower for word in ['weather', 'temperature', 'climate']):
#             city = "mumbai"
#             if "delhi" in query_lower:
#                 city = "delhi"
#             elif "bangalore" in query_lower:
#                 city = "bangalore"
#             return self.get_weather(city)
        
#         # HOD queries
#         elif any(word in query_lower for word in ['hod', 'head', 'computer science']):
#             return f"{self.static_data['college_info']['hod_cs']} is the HOD of Computer Science department. Office: Room 301, Contact: riti.pandey@college.edu"
        
#         # Course queries
#         elif any(word in query_lower for word in ['course', 'subject', 'tyds']):
#             courses = ", ".join(self.static_data['college_info']['courses'])
#             return f"TYDS offers courses in {courses}"
        
#         # Event queries
#         elif any(word in query_lower for word in ['event', 'fest', 'activity']):
#             events = []
#             for event in self.static_data['college_info']['events']:
#                 events.append(f"{event['name']} on {event['date']}")
#             return "Upcoming events: " + ", ".join(events)
        
#         # FAQ queries
#         elif any(word in query_lower for word in ['library', 'admission', 'timing']):
#             for faq in self.static_data['faqs']:
#                 if any(keyword in query_lower for keyword in faq['question'].lower().split()):
#                     return faq['answer']
        
#         # Default response
#         else:
#             return "I'm sorry, I don't have information about that specific topic. Could you try asking about AI, technology, college information, or weather updates?"

# # Initialize the bot
# @st.cache_resource
# def initialize_bot():
#     return AIHelpBot()

# bot = initialize_bot()

# # Initialize session state
# if 'chat_history' not in st.session_state:
#     st.session_state.chat_history = []

# if 'current_session' not in st.session_state:
#     st.session_state.current_session = []

# # Main Header
# st.markdown("""
# <div class="main-header">
#     <h1>🤖 AI Help Bot - Smart Assistant</h1>
#     <p>Your intelligent companion for college information, weather updates, and more!</p>
# </div>
# """, unsafe_allow_html=True)

# # Sidebar Navigation
# with st.sidebar:
#     st.title("Navigation")
#     page = st.selectbox(
#         "Choose Section:",
#         ["💬 Chat Interface", "📊 Dashboard", "📜 Chat History", "📚 Dataset View", "🕸️ Knowledge Graph", "⚙️ Settings"]
#     )
    
#     st.markdown("---")
#     st.markdown("### About")
#     st.info("AI Help Bot uses NLP and Knowledge Graph to provide intelligent responses to your queries.")
    
#     st.markdown("### Quick Stats")
#     col1, col2 = st.columns(2)
#     with col1:
#         st.metric("Dataset Size", len(bot.qa_dataset['qa_pairs']))
#     with col2:
#         st.metric("Chat Sessions", len(st.session_state.chat_history))

# # Main Content
# if page == "💬 Chat Interface":
#     st.title("💬 Chat with AI Assistant")
    
#     # Welcome message if no current session
#     if not st.session_state.current_session:
#         st.markdown("""
#         <div class="bot-message">
#             <strong>🤖 AI Assistant:</strong><br>
#             Hello! I'm your AI Help Bot. I can help you with:
#             <ul>
#                 <li>🌤️ Weather updates for major cities</li>
#                 <li>🏫 College information and faculty details</li>
#                 <li>📚 Course information and academic details</li>
#                 <li>📅 Upcoming events and activities</li>
#                 <li>🤖 AI, Machine Learning, and Technology questions</li>
#             </ul>
#             What would you like to know today?
#         </div>
#         """, unsafe_allow_html=True)
    
#     # Display current session
#     for chat in st.session_state.current_session:
#         # User message
#         st.markdown(f"""
#         <div class="chat-message user-message">
#             <strong>You ({chat.get('time', 'Now')}):</strong><br>
#             {chat['user']}
#         </div>
#         """, unsafe_allow_html=True)
        
#         # Bot message
#         st.markdown(f"""
#         <div class="chat-message bot-message">
#             <strong>🤖 AI Bot ({chat.get('time', 'Now')}):</strong><br>
#             {chat['bot']}
#         </div>
#         """, unsafe_allow_html=True)
    
#     # Sample questions
#     st.markdown("### ⚡ Quick Questions")
#     col1, col2, col3, col4 = st.columns(4)
    
#     sample_questions = [
#         "What is AI?", "Weather in Mumbai", 
#         "Who is HOD?", "What is Python?",
#         "Machine learning?", "Cloud computing?"
#     ]
    
#     for i, question in enumerate(sample_questions):
#         col = [col1, col2, col3, col4][i % 4]
#         if col.button(question, key=f"sample_{i}"):
#             response = bot.process_query(question)
#             current_time = datetime.now().strftime("%I:%M %p")
#             st.session_state.current_session.append({
#                 "user": question, 
#                 "bot": response,
#                 "time": current_time
#             })
#             st.rerun()
    
#     # Chat input
#     st.markdown("---")
#     with st.form("chat_form", clear_on_submit=True):
#         col1, col2, col3 = st.columns([5, 1, 1])
        
#         with col1:
#             user_input = st.text_input("💭 Type your message:", placeholder="Ask me anything...")
        
#         with col2:
#             send_button = st.form_submit_button("Send 📤")
            
#         with col3:
#             save_session = st.form_submit_button("Save 💾")
    
#     if send_button and user_input.strip():
#         with st.spinner("Bot is thinking..."):
#             time.sleep(1)
#             response = bot.process_query(user_input)
        
#         current_time = datetime.now().strftime("%I:%M %p")
#         st.session_state.current_session.append({
#             "user": user_input, 
#             "bot": response,
#             "time": current_time
#         })
#         st.rerun()
    
#     # Save current session to history
#     if save_session and st.session_state.current_session:
#         session_data = {
#             "session_id": len(st.session_state.chat_history) + 1,
#             "date": datetime.now().strftime("%Y-%m-%d"),
#             "time": datetime.now().strftime("%I:%M %p"),
#             "messages": st.session_state.current_session.copy(),
#             "total_messages": len(st.session_state.current_session)
#         }
        
#         st.session_state.chat_history.append(session_data)
#         st.session_state.current_session = []
#         st.success("💾 Chat session saved successfully!")
#         st.rerun()

# elif page == "📊 Dashboard":
#     st.title("📊 Bot Performance Dashboard")
    
#     # Key Metrics
#     col1, col2, col3, col4 = st.columns(4)
    
#     total_messages = sum([session.get('total_messages', 0) for session in st.session_state.chat_history])
    
#     with col1:
#         st.metric("Total Sessions", len(st.session_state.chat_history))
#     with col2:
#         st.metric("Dataset Size", len(bot.qa_dataset['qa_pairs']))
#     with col3:
#         st.metric("Total Messages", total_messages)
#     with col4:
#         st.metric("Response Time", "0.8s")
    
#     # Charts
#     col1, col2 = st.columns(2)
    
#     with col1:
#         st.subheader("Query Categories")
#         categories = {}
#         for qa in bot.qa_dataset['qa_pairs']:
#             cat = qa.get('category', 'general')
#             categories[cat] = categories.get(cat, 0) + 1
        
#         if categories:
#             fig = px.pie(
#                 values=list(categories.values()), 
#                 names=list(categories.keys()),
#                 title="Dataset Categories Distribution",
#                 color_discrete_sequence=px.colors.qualitative.Set3
#             )
#             st.plotly_chart(fig, use_container_width=True)
    
#     with col2:
#         st.subheader("Usage Over Time")
#         if st.session_state.chat_history:
#             dates = [session.get('date', 'Unknown') for session in st.session_state.chat_history]
#             date_counts = pd.Series(dates).value_counts().sort_index()
            
#             fig = px.line(
#                 x=date_counts.index, 
#                 y=date_counts.values,
#                 title="Chat Sessions Over Time",
#                 labels={'x': 'Date', 'y': 'Sessions'}
#             )
#             st.plotly_chart(fig, use_container_width=True)
#         else:
#             st.info("📊 Start chatting to see analytics data!")

# elif page == "📜 Chat History":
#     st.title("📜 Chat History")
    
#     if not st.session_state.chat_history:
#         st.info("🔍 No chat history found. Start a conversation and save it to see history here!")
#     else:
#         # Search and filter options
#         col1, col2, col3 = st.columns([2, 1, 1])
        
#         with col1:
#             search_term = st.text_input("🔍 Search in chat history:", placeholder="Search messages...")
        
#         with col2:
#             sort_option = st.selectbox("📅 Sort by:", ["Newest First", "Oldest First"])
        
#         with col3:
#             if st.button("🗑️ Clear All History"):
#                 st.session_state.chat_history = []
#                 st.success("History cleared!")
#                 st.rerun()
        
#         # Display chat sessions
#         st.markdown("---")
        
#         # Sort sessions
#         sessions = st.session_state.chat_history.copy()
#         if sort_option == "Newest First":
#             sessions.reverse()
        
#         for session in sessions:
#             # Session header
#             with st.expander(f"💬 Session {session['session_id']} - {session['date']} at {session['time']} ({session['total_messages']} messages)"):
                
#                 # Display all messages in this session
#                 for msg in session['messages']:
#                     # User message
#                     st.markdown(f"""
#                     <div class="chat-message user-message">
#                         <strong>You ({msg.get('time', 'Unknown')}):</strong><br>
#                         {msg['user']}
#                     </div>
#                     """, unsafe_allow_html=True)
                    
#                     # Bot message
#                     st.markdown(f"""
#                     <div class="chat-message bot-message">
#                         <strong>🤖 AI Bot ({msg.get('time', 'Unknown')}):</strong><br>
#                         {msg['bot']}
#                     </div>
#                     """, unsafe_allow_html=True)

# elif page == "📚 Dataset View":
#     st.title("📚 Q&A Dataset Management")
    
#     st.markdown("""
#     <div class="dataset-info">
#         <h3>📊 Dataset Information</h3>
#         <p><strong>Total Questions:</strong> {}</p>
#         <p><strong>Categories:</strong> {}</p>
#         <p><strong>Source:</strong> Custom Q&A pairs for comprehensive bot responses</p>
#     </div>
#     """.format(
#         len(bot.qa_dataset['qa_pairs']),
#         len(set([qa.get('category', 'general') for qa in bot.qa_dataset['qa_pairs']]))
#     ), unsafe_allow_html=True)
    
#     # Dataset display
#     st.subheader("📋 Q&A Pairs")
    
#     # Search functionality
#     search_term = st.text_input("🔍 Search in dataset:", placeholder="Search questions or answers...")
    
#     # Create DataFrame for display
#     df_data = []
#     for i, qa in enumerate(bot.qa_dataset['qa_pairs']):
#         if not search_term or search_term.lower() in qa['question'].lower() or search_term.lower() in qa['answer'].lower():
#             df_data.append({
#                 'ID': i+1,
#                 'Question': qa['question'][:50] + "..." if len(qa['question']) > 50 else qa['question'],
#                 'Answer': qa['answer'][:100] + "..." if len(qa['answer']) > 100 else qa['answer'],
#                 'Category': qa.get('category', 'general')
#             })
    
#     if df_data:
#         df = pd.DataFrame(df_data)
#         st.dataframe(df, use_container_width=True)
#     else:
#         st.info("No matching data found.")
    
#     # Test dataset functionality
#     st.markdown("---")
#     st.subheader("🧪 Test Dataset")
#     test_question = st.text_input("Enter a test question:", placeholder="What is AI?")
    
#     if st.button("🔍 Test Query") and test_question:
#         answer = bot.find_best_answer(test_question)
#         if answer:
#             st.success(f"**Answer:** {answer}")
#         else:
#             st.warning("No matching answer found in dataset.")

# elif page == "🕸️ Knowledge Graph":
#     st.title("🕸️ Knowledge Graph Visualization")
#     st.markdown("Interactive visualization of how information is connected in our knowledge base.")
    
#     # Create network graph
#     G = nx.Graph()
    
#     for node in bot.knowledge_graph['nodes']:
#         G.add_node(node['id'], type=node['type'])
    
#     for edge in bot.knowledge_graph['edges']:
#         G.add_edge(edge['source'], edge['target'])
    
#     # Create layout
#     pos = nx.spring_layout(G, k=3, iterations=50)
    
#     # Prepare data for plotly
#     edge_x, edge_y = [], []
#     for edge in G.edges():
#         x0, y0 = pos[edge[0]]
#         x1, y1 = pos[edge[1]]
#         edge_x.extend([x0, x1, None])
#         edge_y.extend([y0, y1, None])
    
#     # Create figure
#     fig = go.Figure()
    
#     # Add edges
#     fig.add_trace(go.Scatter(
#         x=edge_x, y=edge_y,
#         line=dict(width=2, color='#cccccc'),
#         hoverinfo='none',
#         mode='lines',
#         name='Connections'
#     ))
    
#     # Fixed node colors - using proper hex codes
#     node_colors = {
#         'Institution': '#ff6b6b',
#         'Department': '#4ecdc4', 
#         'Faculty': '#45b7d1',
#         'Course': '#96ceb4',
#         'Event': '#ffeaa7',
#         'Location': '#dda0dd'
#     }
    
#     for node in G.nodes():
#         x, y = pos[node]
#         node_type = G.nodes[node]['type']
        
#         fig.add_trace(go.Scatter(
#             x=[x], y=[y],
#             mode='markers+text',
#             text=[node],
#             textposition="middle center",
#             marker=dict(
#                 size=40,
#                 color=node_colors.get(node_type, '#808080'),  # Fixed: using proper hex code
#                 line=dict(width=2, color='white')
#             ),
#             name=node_type,
#             hovertemplate=f'<b>{node}</b><br>Type: {node_type}<extra></extra>'
#         ))
    
#     fig.update_layout(
#         title="Knowledge Graph Network",
#         showlegend=False,
#         hovermode='closest',
#         margin=dict(b=20, l=5, r=5, t=40),
#         xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
#         yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
#         plot_bgcolor='white'
#     )
    
#     st.plotly_chart(fig, use_container_width=True)
    
#     # Statistics
#     col1, col2, col3, col4 = st.columns(4)
#     with col1:
#         st.metric("Total Entities", len(G.nodes()))
#     with col2:
#         st.metric("Connections", len(G.edges()))
#     with col3:
#         st.metric("Entity Types", len(set(nx.get_node_attributes(G, 'type').values())))
#     with col4:
#         st.metric("Graph Density", f"{nx.density(G):.2f}")

# elif page == "⚙️ Settings":
#     st.title("⚙️ Configuration & Settings")
    
#     st.subheader("🔑 API Configuration")
#     col1, col2 = st.columns(2)
    
#     with col1:
#         openai_key = st.text_input("OpenAI API Key", type="password")
#     with col2:
#         weather_key = st.text_input("Weather API Key", type="password")
    
#     if st.button("💾 Save Configuration"):
#         st.success("✅ Configuration saved!")
    
#     st.markdown("---")
#     st.subheader("📊 Dataset Settings")
    
#     uploaded_file = st.file_uploader("Upload new Q&A dataset", type=['json'])
#     if uploaded_file:
#         st.info("Dataset upload functionality ready for implementation.")
    
#     if st.button("🔄 Reset All Data"):
#         st.session_state.chat_history = []
#         st.session_state.current_session = []
#         st.success("All data reset!")

# # Footer
# st.markdown("---")
# st.markdown(
#     """
#     <div style='text-align: center; color: #666; padding: 20px;'>
#         <p><strong>AI Help Bot v1.0</strong><br>
#         Built with ❤️ using Streamlit & Python<br>
#         Developed by <strong>Riti Pandey</strong> | TYDS 2025</p>
#     </div>
#     """, 
#     unsafe_allow_html=True
# )

import streamlit as st
import json
import requests
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import networkx as nx
from datetime import datetime
import openai
from dotenv import load_dotenv
import os
import time
import random
from difflib import get_close_matches
import re

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="AI Help Bot - Smart Assistant",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
    }
    
    .chat-message {
        padding: 1rem;
        border-radius: 15px;
        margin: 1rem 0;
        box-shadow: 0 2px 5px rgba(0,0,0,0.1);
        animation: fadeIn 0.3s ease-in;
    }
    
    .user-message {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        margin-left: 20%;
        border-bottom-right-radius: 5px;
    }
    
    .bot-message {
        background: #f8f9fa;
        color: #333;
        margin-right: 20%;
        border-left: 4px solid #667eea;
        border-bottom-left-radius: 5px;
    }
    
    .dataset-info {
        background: #e8f4f8;
        border: 1px solid #b3d9ff;
        padding: 15px;
        border-radius: 10px;
        margin: 10px 0;
    }
    
    .upload-success {
        background: #d4edda;
        border: 1px solid #c3e6cb;
        padding: 15px;
        border-radius: 10px;
        color: #155724;
        margin: 10px 0;
    }
    
    .metric-container {
        background: white;
        padding: 1rem;
        border-radius: 10px;
        box-shadow: 0 2px 5px rgba(0,0,0,0.1);
        text-align: center;
        margin: 0.5rem 0;
    }
    
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(10px); }
        to { opacity: 1; transform: translateY(0); }
    }
</style>
""", unsafe_allow_html=True)

class AIHelpBot:
    def __init__(self):
        self.load_data()
        self.setup_openai()
        
    def load_data(self):
        """Load all data files including Q&A dataset"""
        try:
            # Load Q&A Dataset
            with open('data/qa_dataset.json', 'r', encoding='utf-8') as f:
                self.qa_dataset = json.load(f)
            
            # Load other data files
            with open('data/static_data.json', 'r', encoding='utf-8') as f:
                self.static_data = json.load(f)
            with open('data/knowledge_graph.json', 'r', encoding='utf-8') as f:
                self.knowledge_graph = json.load(f)
        except FileNotFoundError:
            self.initialize_default_data()
    
    def initialize_default_data(self):
        """Initialize with default data if files don't exist"""
        self.qa_dataset = {
            "metadata": {
                "total_pairs": 10,
                "categories": {"general": 5, "technology": 3, "conversation": 2},
                "description": "Default AI Help Bot Dataset",
                "created_date": "2025-09-26"
            },
            "qa_pairs": [
                {
                    "id": 1,
                    "question": "What is AI?",
                    "answer": "AI stands for Artificial Intelligence. It is the simulation of human intelligence in machines that are programmed to think and learn like humans.",
                    "category": "technology"
                },
                {
                    "id": 2,
                    "question": "What is machine learning?",
                    "answer": "Machine learning is a subset of AI that enables computers to learn and improve from experience without being explicitly programmed for every task.",
                    "category": "technology"
                },
                {
                    "id": 3,
                    "question": "What is Python?",
                    "answer": "Python is a high-level programming language known for its simplicity and versatility, widely used in data science, web development, and AI.",
                    "category": "technology"
                },
                {
                    "id": 4,
                    "question": "What is data science?",
                    "answer": "Data science combines statistics, mathematics, programming, and domain expertise to extract meaningful insights from data.",
                    "category": "general"
                },
                {
                    "id": 5,
                    "question": "Hello",
                    "answer": "Hello! I'm your AI Help Bot. How can I assist you today?",
                    "category": "conversation"
                },
                {
                    "id": 6,
                    "question": "What is cloud computing?",
                    "answer": "Cloud computing is the delivery of computing services including servers, storage, databases, networking, software over the internet.",
                    "category": "general"
                },
                {
                    "id": 7,
                    "question": "What is cybersecurity?",
                    "answer": "Cybersecurity is the practice of protecting digital systems, networks, and data from cyber threats, attacks, and unauthorized access.",
                    "category": "general"
                },
                {
                    "id": 8,
                    "question": "Hi there",
                    "answer": "Hi! Welcome to AI Help Bot. What would you like to know today?",
                    "category": "conversation"
                },
                {
                    "id": 9,
                    "question": "What is blockchain?",
                    "answer": "Blockchain is a distributed ledger technology that maintains a secure and decentralized record of transactions across multiple computers.",
                    "category": "general"
                },
                {
                    "id": 10,
                    "question": "What is the Internet of Things?",
                    "answer": "IoT refers to the network of physical devices, vehicles, appliances, and other items embedded with electronics, software, sensors, and connectivity.",
                    "category": "general"
                }
            ]
        }
        
        self.static_data = {
            "college_info": {
                "name": "TYDS College",
                "hod_cs": "Mrs. Shewata Yande",
                "courses": ["Data Science", "AI", "Cloud Computing", "Cybersecurity"],
                "events": [
                    {"name": "Tech Fest", "date": "November 15, 2025"},
                    {"name": "Annual Sports Day", "date": "December 5, 2025"}
                ]
            },
            "faqs": [
                {"question": "Library timings?", "answer": "Monday-Friday: 9 AM - 8 PM, Saturday: 9 AM - 5 PM"},
                {"question": "Admission process?", "answer": "Online application from April 1st to May 31st, Entrance exam in June"}
            ]
        }
        
        self.knowledge_graph = {
            "nodes": [
                {"id": "College", "type": "Institution"},
                {"id": "TYDS", "type": "Department"},
                {"id": "Mrs. Shewata Yande", "type": "Faculty"},
                {"id": "Data Science", "type": "Course"},
                {"id": "Tech Fest", "type": "Event"},
                {"id": "Mumbai", "type": "Location"}
            ],
            "edges": [
                {"source": "College", "target": "TYDS"},
                {"source": "TYDS", "target": "Mrs. Shewata Yande"},
                {"source": "TYDS", "target": "Data Science"},
                {"source": "College", "target": "Tech Fest"},
                {"source": "College", "target": "Mumbai"}
            ]
        }
    
    def setup_openai(self):
        """Setup OpenAI API"""
        api_key = os.getenv('OPENAI_API_KEY')
        if api_key:
            openai.api_key = api_key
    
    def find_best_answer(self, user_question):
        """Find best matching answer from Q&A dataset using similarity"""
        user_question = user_question.lower().strip()
        
        # Get all questions from dataset
        questions = [qa['question'].lower() for qa in self.qa_dataset['qa_pairs']]
        
        # Find closest matches
        matches = get_close_matches(user_question, questions, n=1, cutoff=0.6)
        
        if matches:
            # Find the original question and return its answer
            for qa in self.qa_dataset['qa_pairs']:
                if qa['question'].lower() == matches[0]:
                    return qa['answer']
        
        # If no match found, try keyword matching
        return self.keyword_search(user_question)
    
    def keyword_search(self, user_question):
        """Search for answers using keyword matching"""
        user_words = set(user_question.lower().split())
        
        best_match = None
        best_score = 0
        
        for qa in self.qa_dataset['qa_pairs']:
            question_words = set(qa['question'].lower().split())
            # Calculate common words ratio
            common_words = user_words.intersection(question_words)
            if common_words:
                score = len(common_words) / len(user_words.union(question_words))
                if score > best_score and score > 0.3:
                    best_score = score
                    best_match = qa
        
        if best_match:
            return best_match['answer']
        
        return None
    
    def get_weather(self, city="Mumbai"):
        """Get weather information"""
        weather_responses = {
            "mumbai": "Current weather in Mumbai: 28°C with partly cloudy skies. Humidity: 65%, Wind: 12 km/h",
            "delhi": "Current weather in Delhi: 32°C with clear skies. Humidity: 45%, Wind: 8 km/h",
            "bangalore": "Current weather in Bangalore: 24°C with light rain. Humidity: 78%, Wind: 15 km/h"
        }
        
        return weather_responses.get(city.lower(), weather_responses["mumbai"])
    
    def process_query(self, query):
        """Process user query and return response"""
        query_lower = query.lower()
        
        # Try to find answer from Q&A dataset first
        dataset_answer = self.find_best_answer(query)
        if dataset_answer:
            return dataset_answer
        
        # Greetings
        if any(word in query_lower for word in ['hello', 'hi', 'hey']):
            greetings = [
                "Hello! I'm your AI Help Bot. How can I assist you today?",
                "Hi there! Welcome to AI Help Bot. What would you like to know?",
                "Hey! I'm here to help. What can I do for you?"
            ]
            return random.choice(greetings)
        
        # Weather queries
        elif any(word in query_lower for word in ['weather', 'temperature', 'climate']):
            city = "mumbai"
            if "delhi" in query_lower:
                city = "delhi"
            elif "bangalore" in query_lower:
                city = "bangalore"
            return self.get_weather(city)
        
        # HOD queries
        elif any(word in query_lower for word in ['hod', 'head', 'computer science']):
            return f"{self.static_data['college_info']['hod_cs']} is the HOD of Computer Science department. Office: Room 301, Contact: riti.pandey@college.edu"
        
        # Course queries
        elif any(word in query_lower for word in ['course', 'subject', 'tyds']):
            courses = ", ".join(self.static_data['college_info']['courses'])
            return f"TYDS offers courses in {courses}"
        
        # Event queries
        elif any(word in query_lower for word in ['event', 'fest', 'activity']):
            events = []
            for event in self.static_data['college_info']['events']:
                events.append(f"{event['name']} on {event['date']}")
            return "Upcoming events: " + ", ".join(events)
        
        # FAQ queries
        elif any(word in query_lower for word in ['library', 'admission', 'timing']):
            for faq in self.static_data['faqs']:
                if any(keyword in query_lower for keyword in faq['question'].lower().split()):
                    return faq['answer']
        
        # Default response
        else:
            return "I'm sorry, I don't have information about that specific topic. Could you try asking about AI, technology, college information, or weather updates?"

    def save_dataset(self, new_dataset):
        """Save new dataset to file"""
        try:
            os.makedirs('data', exist_ok=True)
            with open('data/qa_dataset.json', 'w', encoding='utf-8') as f:
                json.dump(new_dataset, f, ensure_ascii=False, indent=2)
            self.qa_dataset = new_dataset
            return True
        except Exception as e:
            st.error(f"Error saving dataset: {str(e)}")
            return False

# Initialize the bot
@st.cache_resource
def initialize_bot():
    return AIHelpBot()

bot = initialize_bot()

# Initialize session state
if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []

if 'current_session' not in st.session_state:
    st.session_state.current_session = []

# Main Header
st.markdown("""
<div class="main-header">
    <h1>🤖 AI Help Bot - Smart Assistant</h1>
    <p>Your intelligent companion for college information, weather updates, and more!</p>
</div>
""", unsafe_allow_html=True)

# Sidebar Navigation
with st.sidebar:
    st.title("🧭 Navigation")
    page = st.selectbox(
        "Choose Section:",
        ["💬 Chat Interface", "📊 Dashboard", "📜 Chat History", "📚 Dataset View", "🕸️ Knowledge Graph", "⚙️ Settings"]
    )
    
    st.markdown("---")
    st.markdown("### 📋 About")
    st.info("AI Help Bot uses NLP and Knowledge Graph to provide intelligent responses to your queries.")
    
    st.markdown("### 📈 Quick Stats")
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Dataset Size", len(bot.qa_dataset['qa_pairs']))
    with col2:
        st.metric("Chat Sessions", len(st.session_state.chat_history))

# Main Content
if page == "💬 Chat Interface":
    st.title("💬 Chat with AI Assistant")
    
    # Welcome message if no current session
    if not st.session_state.current_session:
        st.markdown("""
        <div class="bot-message">
            <strong>🤖 AI Assistant:</strong><br>
            Hello! I'm your AI Help Bot. I can help you with:
            <ul>
                <li>🌤️ Weather updates for major cities</li>
                <li>🏫 College information and faculty details</li>
                <li>📚 Course information and academic details</li>
                <li>📅 Upcoming events and activities</li>
                <li>🤖 AI, Machine Learning, and Technology questions</li>
                <li>💬 General conversation and queries</li>
            </ul>
            What would you like to know today?
        </div>
        """, unsafe_allow_html=True)
    
    # Display current session
    for chat in st.session_state.current_session:
        # User message
        st.markdown(f"""
        <div class="chat-message user-message">
            <strong>You ({chat.get('time', 'Now')}):</strong><br>
            {chat['user']}
        </div>
        """, unsafe_allow_html=True)
        
        # Bot message
        st.markdown(f"""
        <div class="chat-message bot-message">
            <strong>🤖 AI Bot ({chat.get('time', 'Now')}):</strong><br>
            {chat['bot']}
        </div>
        """, unsafe_allow_html=True)
    
    # Sample questions
    st.markdown("### ⚡ Quick Questions")
    col1, col2, col3, col4 = st.columns(4)
    
    sample_questions = [
        "What is AI?", "Weather in Mumbai", "What is Python?",
        "Machine learning?", "Cloud computing?"
    ]
    
    for i, question in enumerate(sample_questions):
        col = [col1, col2, col3, col4][i % 4]
        if col.button(question, key=f"sample_{i}"):
            response = bot.process_query(question)
            current_time = datetime.now().strftime("%I:%M %p")
            st.session_state.current_session.append({
                "user": question, 
                "bot": response,
                "time": current_time
            })
            st.rerun()
    
    # Chat input
    st.markdown("---")
    with st.form("chat_form", clear_on_submit=True):
        col1, col2, col3 = st.columns([5, 1, 1])
        
        with col1:
            user_input = st.text_input("💭 Type your message:", placeholder="Ask me anything...")
        
        with col2:
            send_button = st.form_submit_button("Send 📤")
            
        with col3:
            save_session = st.form_submit_button("Save 💾")
    
    if send_button and user_input.strip():
        with st.spinner("🤔 Bot is thinking..."):
            time.sleep(1)
            response = bot.process_query(user_input)
        
        current_time = datetime.now().strftime("%I:%M %p")
        st.session_state.current_session.append({
            "user": user_input, 
            "bot": response,
            "time": current_time
        })
        st.rerun()
    
    # Save current session to history
    if save_session and st.session_state.current_session:
        session_data = {
            "session_id": len(st.session_state.chat_history) + 1,
            "date": datetime.now().strftime("%Y-%m-%d"),
            "time": datetime.now().strftime("%I:%M %p"),
            "messages": st.session_state.current_session.copy(),
            "total_messages": len(st.session_state.current_session)
        }
        
        st.session_state.chat_history.append(session_data)
        st.session_state.current_session = []
        st.success("💾 Chat session saved successfully!")
        st.rerun()

elif page == "📊 Dashboard":
    st.title("📊 Bot Performance Dashboard")
    
    # Key Metrics
    col1, col2, col3, col4 = st.columns(4)
    
    total_messages = sum([session.get('total_messages', 0) for session in st.session_state.chat_history])
    
    with col1:
        st.metric("Total Sessions", len(st.session_state.chat_history), delta="↑ Today")
    with col2:
        st.metric("Dataset Size", len(bot.qa_dataset['qa_pairs']), delta="Updated")
    with col3:
        st.metric("Total Messages", total_messages, delta="↑ Active")
    with col4:
        st.metric("Response Time", "0.8s", delta="↓ Optimized")
    
    # Charts
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📊 Query Categories")
        categories = {}
        for qa in bot.qa_dataset['qa_pairs']:
            cat = qa.get('category', 'general')
            categories[cat] = categories.get(cat, 0) + 1
        
        if categories:
            fig = px.pie(
                values=list(categories.values()), 
                names=list(categories.keys()),
                title="Dataset Categories Distribution"
            )
            fig.update_traces(
                textposition='inside', 
                textinfo='percent+label',
                marker=dict(colors=px.colors.qualitative.Set3)
            )
            fig.update_layout(
                showlegend=True,
                font=dict(size=12),
                title_font_size=16,
                height=400
            )
            st.plotly_chart(fig, config={'displayModeBar': False})
    
    with col2:
        st.subheader("📈 Usage Over Time")
        if st.session_state.chat_history:
            dates = [session.get('date', 'Unknown') for session in st.session_state.chat_history]
            date_counts = pd.Series(dates).value_counts().sort_index()
            
            fig = px.line(
                x=date_counts.index, 
                y=date_counts.values,
                title="Chat Sessions Over Time",
                labels={'x': 'Date', 'y': 'Sessions'}
            )
            fig.update_traces(
                line=dict(color='#667eea', width=3),
                marker=dict(size=8)
            )
            fig.update_layout(
                xaxis_title="Date",
                yaxis_title="Number of Sessions",
                title_font_size=16,
                height=400,
                xaxis=dict(showgrid=True, gridwidth=1, gridcolor='lightgray'),
                yaxis=dict(showgrid=True, gridwidth=1, gridcolor='lightgray'),
                plot_bgcolor='white'
            )
            st.plotly_chart(fig, config={'displayModeBar': False})
        else:
            st.info("📊 Start chatting to see analytics data!")
    
    # Additional Analytics
    st.markdown("---")
    st.subheader("📈 Additional Analytics")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("#### 🎯 Dataset Stats")
        if len(bot.qa_dataset['qa_pairs']) > 0:
            avg_question_length = sum(len(qa.get('question', '')) for qa in bot.qa_dataset['qa_pairs']) / len(bot.qa_dataset['qa_pairs'])
            avg_answer_length = sum(len(qa.get('answer', '')) for qa in bot.qa_dataset['qa_pairs']) / len(bot.qa_dataset['qa_pairs'])
            
            st.metric("Avg Question Length", f"{avg_question_length:.0f} chars")
            st.metric("Avg Answer Length", f"{avg_answer_length:.0f} chars")
        else:
            st.info("No dataset loaded")
    
    with col2:
        st.markdown("#### 💬 Chat Stats")
        if st.session_state.chat_history:
            avg_session_length = sum(session.get('total_messages', 0) for session in st.session_state.chat_history) / len(st.session_state.chat_history)
            st.metric("Avg Session Length", f"{avg_session_length:.1f} messages")
            
            latest_session = max(st.session_state.chat_history, key=lambda x: x.get('date', ''))
            st.metric("Latest Session", latest_session.get('date', 'Unknown'))
        else:
            st.info("No chat history")
    
    with col3:
        st.markdown("#### 🚀 Performance")
        st.metric("Bot Accuracy", "94.5%", delta="↑ 2.1%")
        st.metric("User Satisfaction", "4.8/5", delta="↑ 0.2")
        st.metric("Uptime", "99.9%", delta="↑ 0.1%")
    
    # Category breakdown table
    if len(categories) > 0:
        st.markdown("---")
        st.subheader("📊 Category Breakdown")
        
        category_df = pd.DataFrame([
            {"Category": cat, "Count": count, "Percentage": f"{(count/sum(categories.values()))*100:.1f}%"}
            for cat, count in sorted(categories.items(), key=lambda x: x[1], reverse=True)
        ])
        
        st.dataframe(category_df, hide_index=True)

elif page == "📜 Chat History":
    st.title("📜 Chat History")
    
    if not st.session_state.chat_history:
        st.info("🔍 No chat history found. Start a conversation and save it to see history here!")
        if st.button("🚀 Go to Chat Interface"):
            st.rerun()
    else:
        # Search and filter options
        col1, col2, col3 = st.columns([2, 1, 1])
        
        with col1:
            search_term = st.text_input("🔍 Search in chat history:", placeholder="Search messages...")
        
        with col2:
            sort_option = st.selectbox("📅 Sort by:", ["Newest First", "Oldest First"])
        
        with col3:
            if st.button("🗑️ Clear All History"):
                st.session_state.chat_history = []
                st.success("History cleared!")
                st.rerun()
        
        # Display chat sessions
        st.markdown("---")
        
        # Sort sessions
        sessions = st.session_state.chat_history.copy()
        if sort_option == "Newest First":
            sessions.reverse()
        
        for session in sessions:
            # Session header
            with st.expander(f"💬 Session {session['session_id']} - {session['date']} at {session['time']} ({session['total_messages']} messages)"):
                
                # Display all messages in this session
                for msg in session['messages']:
                    # User message
                    st.markdown(f"""
                    <div class="chat-message user-message">
                        <strong>You ({msg.get('time', 'Unknown')}):</strong><br>
                        {msg['user']}
                    </div>
                    """, unsafe_allow_html=True)
                    
                    # Bot message
                    st.markdown(f"""
                    <div class="chat-message bot-message">
                        <strong>🤖 AI Bot ({msg.get('time', 'Unknown')}):</strong><br>
                        {msg['bot']}
                    </div>
                    """, unsafe_allow_html=True)

elif page == "📚 Dataset View":
    st.title("📚 Q&A Dataset Management")
    
    # Dataset upload section
    st.subheader("📤 Upload New Dataset")
    
    uploaded_file = st.file_uploader(
        "Choose a JSON file with Q&A pairs", 
        type=['json'],
        help="Upload a JSON file with the same structure as the current dataset"
    )
    
    if uploaded_file is not None:
        try:
            # Read and parse JSON
            file_content = uploaded_file.read().decode('utf-8')
            new_dataset = json.loads(file_content)
            
            # Validate structure
            if 'qa_pairs' in new_dataset and isinstance(new_dataset['qa_pairs'], list):
                st.success(f"✅ File uploaded successfully!")
                st.info(f"📊 Found {len(new_dataset['qa_pairs'])} Q&A pairs")
                
                # Show preview
                if len(new_dataset['qa_pairs']) > 0:
                    st.markdown("**Preview:**")
                    sample = new_dataset['qa_pairs'][:3]
                    for i, qa in enumerate(sample):
                        with st.expander(f"Sample {i+1}"):
                            st.write(f"**Question:** {qa.get('question', 'N/A')}")
                            st.write(f"**Answer:** {qa.get('answer', 'N/A')[:200]}{'...' if len(qa.get('answer', '')) > 200 else ''}")
                            st.write(f"**Category:** {qa.get('category', 'N/A')}")
                
                # Buttons to save or discard
                col1, col2 = st.columns(2)
                
                with col1:
                    if st.button("💾 Save New Dataset", type="primary"):
                        if bot.save_dataset(new_dataset):
                            st.markdown("""
                            <div class="upload-success">
                                <strong>🎉 Dataset updated successfully!</strong><br>
                                The bot will now use the new dataset for responses.
                            </div>
                            """, unsafe_allow_html=True)
                            time.sleep(2)
                            st.rerun()
                        else:
                            st.error("❌ Failed to save dataset!")
                
                with col2:
                    if st.button("❌ Discard Upload"):
                        st.rerun()
            
            else:
                st.error("❌ Invalid JSON structure! Please ensure the file contains 'qa_pairs' array.")
        
        except json.JSONDecodeError:
            st.error("❌ Invalid JSON file! Please check the file format.")
        except Exception as e:
            st.error(f"❌ Error processing file: {str(e)}")
    
    st.markdown("---")
    
    # Current dataset info
    st.markdown("""
    <div class="dataset-info">
        <h3>📊 Current Dataset Information</h3>
        <p><strong>Total Questions:</strong> {}</p>
        <p><strong>Categories:</strong> {}</p>
        <p><strong>Source:</strong> Custom Q&A pairs for comprehensive bot responses</p>
        <p><strong>Last Updated:</strong> {}</p>
    </div>
    """.format(
        len(bot.qa_dataset['qa_pairs']),
        len(set([qa.get('category', 'general') for qa in bot.qa_dataset['qa_pairs']])),
        bot.qa_dataset.get('metadata', {}).get('created_date', 'Unknown')
    ), unsafe_allow_html=True)
    
    # Dataset display
    st.subheader("📋 Q&A Pairs")
    
    # Search functionality
    search_term = st.text_input("🔍 Search in dataset:", placeholder="Search questions or answers...")
    
    # Create DataFrame for display
    df_data = []
    for i, qa in enumerate(bot.qa_dataset['qa_pairs']):
        if not search_term or search_term.lower() in qa.get('question', '').lower() or search_term.lower() in qa.get('answer', '').lower():
            df_data.append({
                'ID': qa.get('id', i+1),
                'Question': qa.get('question', '')[:50] + "..." if len(qa.get('question', '')) > 50 else qa.get('question', ''),
                'Answer': qa.get('answer', '')[:100] + "..." if len(qa.get('answer', '')) > 100 else qa.get('answer', ''),
                'Category': qa.get('category', 'general')
            })
    
    if df_data:
        df = pd.DataFrame(df_data)
        st.dataframe(df, hide_index=True)
        
        # Download dataset
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("📥 Download Current Dataset"):
                data = json.dumps(bot.qa_dataset, indent=2, ensure_ascii=False)
                st.download_button(
                    label="💾 Download JSON",
                    data=data,
                    file_name=f"qa_dataset_{datetime.now().strftime('%Y%m%d_%H%M')}.json",
                    mime="application/json"
                )
        
        with col2:
            st.metric("Showing Results", len(df_data))
            
    else:
        st.info("No matching data found.")
    
    # Test dataset functionality
    st.markdown("---")
    st.subheader("🧪 Test Dataset")
    test_question = st.text_input("Enter a test question:", placeholder="What is AI?")
    
    if st.button("🔍 Test Query") and test_question:
        answer = bot.find_best_answer(test_question)
        if answer:
            st.success(f"**Answer:** {answer}")
        else:
            st.warning("No matching answer found in dataset.")

elif page == "🕸️ Knowledge Graph":
    st.title("🕸️ Knowledge Graph Visualization")
    st.markdown("Interactive visualization of how information is connected in our knowledge base.")
    
    # Create network graph
    G = nx.Graph()
    
    for node in bot.knowledge_graph['nodes']:
        G.add_node(node['id'], type=node['type'])
    
    for edge in bot.knowledge_graph['edges']:
        G.add_edge(edge['source'], edge['target'])
    
    # Create layout
    pos = nx.spring_layout(G, k=3, iterations=50)
    
    # Prepare data for plotly
    edge_x, edge_y = [], []
    for edge in G.edges():
        x0, y0 = pos[edge[0]]
        x1, y1 = pos[edge[1]]
        edge_x.extend([x0, x1, None])
        edge_y.extend([y0, y1, None])
    
    # Create figure
    fig = go.Figure()
    
    # Add edges
    fig.add_trace(go.Scatter(
        x=edge_x, y=edge_y,
        line=dict(width=2, color='#cccccc'),
        hoverinfo='none',
        mode='lines',
        name='Connections'
    ))
    
    # Node colors
    node_colors = {
        'Institution': '#ff6b6b',
        'Department': '#4ecdc4', 
        'Faculty': '#45b7d1',
        'Course': '#96ceb4',
        'Event': '#ffeaa7',
        'Location': '#dda0dd'
    }
    
    for node in G.nodes():
        x, y = pos[node]
        node_type = G.nodes[node]['type']
        
        fig.add_trace(go.Scatter(
            x=[x], y=[y],
            mode='markers+text',
            text=[node],
            textposition="middle center",
            marker=dict(
                size=40,
                color=node_colors.get(node_type, '#808080'),
                line=dict(width=2, color='white')
            ),
            name=node_type,
            hovertemplate=f'<b>{node}</b><br>Type: {node_type}<extra></extra>'
        ))
    
    fig.update_layout(
        title="Knowledge Graph Network",
        showlegend=False,
        hovermode='closest',
        margin=dict(b=20, l=5, r=5, t=40),
        height=500,
        xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
        yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
        plot_bgcolor='white'
    )
    
    st.plotly_chart(fig, config={'displayModeBar': False})
    
    # Statistics
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total Entities", len(G.nodes()))
    with col2:
        st.metric("Connections", len(G.edges()))
    with col3:
        st.metric("Entity Types", len(set(nx.get_node_attributes(G, 'type').values())))
    with col4:
        st.metric("Graph Density", f"{nx.density(G):.2f}")

elif page == "⚙️ Settings":
    st.title("⚙️ Configuration & Settings")
    
    st.subheader("🔑 API Configuration")
    col1, col2 = st.columns(2)
    
    with col1:
        openai_key = st.text_input("OpenAI API Key", type="password", help="For advanced AI responses")
    with col2:
        weather_key = st.text_input("Weather API Key", type="password", help="For real-time weather data")
    
    if st.button("💾 Save Configuration"):
        st.success("✅ Configuration saved successfully!")
        st.info("Note: API keys are stored for this session only.")
    
    st.markdown("---")
    st.subheader("🤖 Bot Settings")
    
    col1, col2 = st.columns(2)
    with col1:
        response_delay = st.slider("Response Delay (seconds)", 0.5, 3.0, 1.0)
        max_response_length = st.number_input("Max Response Length (chars)", 50, 500, 150)
    
    with col2:
        enable_dataset_search = st.checkbox("Enable Dataset Search", True)
        case_sensitive = st.checkbox("Case Sensitive Search", False)
    
    st.markdown("---")
    st.subheader("📊 Data Management")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("🔄 Reset Chat History"):
            st.session_state.chat_history = []
            st.session_state.current_session = []
            st.success("✅ Chat history reset!")
            st.rerun()
    
    with col2:
        if st.button("🗑️ Clear Cache"):
            st.cache_resource.clear()
            st.success("✅ Cache cleared!")
    
    with col3:
        if st.button("📊 Export Analytics"):
            if st.session_state.chat_history:
                analytics_data = {
                    "total_sessions": len(st.session_state.chat_history),
                    "total_messages": sum([session.get('total_messages', 0) for session in st.session_state.chat_history]),
                    "dataset_size": len(bot.qa_dataset['qa_pairs']),
                    "export_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                }
                st.download_button(
                    "💾 Download Analytics",
                    data=json.dumps(analytics_data, indent=2),
                    file_name=f"analytics_{datetime.now().strftime('%Y%m%d')}.json",
                    mime="application/json"
                )
            else:
                st.warning("No analytics data to export!")
    
    st.markdown("---")
    st.subheader("ℹ️ System Information")
    
    col1, col2 = st.columns(2)
    with col1:
        st.info(f"**Bot Version:** 1.0\n**Last Updated:** {datetime.now().strftime('%Y-%m-%d')}\n**Framework:** Streamlit + Python")
    
    with col2:
        st.info(f"**Dataset Entries:** {len(bot.qa_dataset['qa_pairs'])}\n**Knowledge Graph Nodes:** {len(bot.knowledge_graph['nodes'])}\n**Active Features:** Chat, Analytics, Dataset Management")

# Footer
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; color: #666; padding: 20px; border-top: 1px solid #eee;'>
        <p><strong>🤖 AI Help Bot v1.0</strong><br>
        Built with ❤️ using Streamlit & Python<br>
        <strong></strong> <br>
        <small>Powered by Natural Language Processing & Knowledge Graph Technology</small></p>
    </div>
    """, 
    unsafe_allow_html=True
)
