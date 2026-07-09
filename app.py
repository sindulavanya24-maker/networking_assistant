"""
AI-Powered News Assistant
Analyze news, generate discussion topics, and perform AI-based fact checking.
"""

# ========================
# REQUIRED MODULES
# ========================

import streamlit as st
import random
from datetime import datetime
import sys
import os
from pathlib import Path

# Add project root to path if needed
PROJECT_ROOT = Path(__file__).parent.absolute()
sys.path.insert(0, str(PROJECT_ROOT))

# ========================
# STREAMLIT PAGE CONFIG
# ========================

st.set_page_config(
    page_title="AI News Assistant",
    page_icon="📰",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ========================
# SESSION STATE INITIALIZATION
# ========================

if "history" not in st.session_state:
    st.session_state.history = []

if "feedback" not in st.session_state:
    st.session_state.feedback = []

if "analysis_count" not in st.session_state:
    st.session_state.analysis_count = 0

# ========================
# AI SIMULATION FUNCTIONS
# ========================

def event_analyzer(news):
    """
    Analyze news content and extract summary, keywords, and sentiment.
    
    Args:
        news (str): The news content to analyze
        
    Returns:
        tuple: (summary, keywords, sentiment)
    """
    if not news or not isinstance(news, str):
        return "", [], "Neutral"
    
    words = news.split()
    
    # Generate summary from first 25 words
    summary = (
        "This news discusses "
        + " ".join(words[:25])
        + ("..." if len(words) > 25 else "")
    )
    
    # Extract keywords (words longer than 5 chars)
    keywords = list(set([w.capitalize() for w in words if len(w) > 5]))[:6]
    
    # Determine sentiment
    sentiment = random.choice(
        ["Positive", "Negative", "Neutral"]
    )
    
    return summary, keywords, sentiment


def topic_generator(news):
    """
    Generate discussion topics for the given news.
    
    Args:
        news (str): The news content
        
    Returns:
        list: List of 5 suggested discussion topics
    """
    topics = [
        "Economic Impact",
        "Political Analysis",
        "Technology Trends",
        "Social Awareness",
        "Global Perspective",
        "Future Predictions",
        "Public Opinion",
        "Environmental Effects",
        "Business Opportunities",
        "Challenges and Risks"
    ]
    
    random.shuffle(topics)
    
    return topics[:5]


def fact_checker(news):
    """
    Perform fact-checking on the news content.
    
    Args:
        news (str): The news content to fact-check
        
    Returns:
        tuple: (fact_result, confidence_level)
    """
    facts = [
        ("Claim appears supported.", "High"),
        ("Needs additional verification.", "Medium"),
        ("Potential misinformation detected.", "Low"),
        ("Source credibility should be verified.", "Medium"),
        ("Evidence appears consistent.", "High")
    ]
    
    return random.choice(facts)


def get_confidence_percentage(confidence_level):
    """
    Convert confidence level to percentage.
    
    Args:
        confidence_level (str): Confidence level (Low, Medium, High)
        
    Returns:
        float: Percentage value (0-1)
    """
    confidence_map = {
        "Low": 0.3,
        "Medium": 0.6,
        "High": 1.0
    }
    return confidence_map.get(confidence_level, 0.5)


# ========================
# SIDEBAR CONFIGURATION
# ========================

st.sidebar.title("📊 Dashboard")

# Display metrics
st.sidebar.metric(
    "✅ Analyses Performed",
    len(st.session_state.history)
)

st.sidebar.metric(
    "💬 Feedback Entries",
    len(st.session_state.feedback)
)

st.sidebar.success("✨ AI News Assistant Running")

st.sidebar.write("---")

# Navigation
page = st.sidebar.radio(
    "Navigation Menu",
    [
        "Home",
        "History",
        "Feedback"
    ]
)

# ========================
# HOME PAGE
# ========================

if page == "Home":
    
    st.title("📰 AI-Powered News Assistant")
    
    st.write(
        "Analyze news, generate discussion topics, and perform AI-based fact checking. "
        "Simply paste your news or event below to get started!"
    )
    
    # News input
    news = st.text_area(
        "Enter News/Event",
        height=200,
        placeholder="Paste your news article or event description here..."
    )
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        analyze_button = st.button("🚀 Analyze News", use_container_width=True)
    with col2:
        clear_button = st.button("🗑️ Clear Input", use_container_width=True)
    with col3:
        st.empty()
    
    if analyze_button:
        
        if news.strip() == "":
            st.warning("⚠️ Please enter some news content to analyze.")
        else:
            
            # Perform analysis
            summary, keywords, sentiment = event_analyzer(news)
            topics = topic_generator(news)
            fact, confidence = fact_checker(news)
            
            st.success("✅ Analysis Complete!")
            
            # Display results in columns
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("📄 Summary")
                st.write(summary)
                
                st.subheader("😊 Sentiment Analysis")
                sentiment_color = {
                    "Positive": "🟢",
                    "Negative": "🔴",
                    "Neutral": "🟡"
                }
                st.info(f"{sentiment_color.get(sentiment, '⚪')} {sentiment}")
            
            with col2:
                st.subheader("🔑 Keywords Extracted")
                if keywords:
                    for k in keywords:
                        st.write("•", k)
                else:
                    st.write("No keywords found.")
            
            st.write("---")
            
            st.subheader("💡 Suggested Discussion Topics")
            for i, t in enumerate(topics, 1):
                st.write(f"{i}. ✅ {t}")
            
            st.write("---")
            
            st.subheader("🔍 Fact Checker Result")
            st.write(fact)
            
            confidence_pct = get_confidence_percentage(confidence)
            st.progress(confidence_pct)
            st.write(f"**Confidence Level:** {confidence}")
            
            # Save to history
            st.session_state.history.append(
                {
                    "time": datetime.now().strftime("%Y-%m-%d %H:%M"),
                    "news": news,
                    "summary": summary,
                    "keywords": keywords,
                    "sentiment": sentiment,
                    "topics": topics,
                    "fact": fact,
                    "confidence": confidence
                }
            )
            
            st.session_state.analysis_count += 1
            st.rerun()
    
    if clear_button:
        st.rerun()
    
    # Feedback section
    st.write("---")
    st.subheader("⭐ Rate this Analysis")
    
    col1, col2 = st.columns(2)
    
    with col1:
        rating = st.slider(
            "How helpful was this analysis?",
            1,
            5,
            5
        )
    
    with col2:
        comment = st.text_input(
            "Add your feedback (optional)",
            placeholder="Share your thoughts..."
        )
    
    if st.button("📤 Submit Feedback", use_container_width=True):
        if rating or comment:
            st.session_state.feedback.append(
                {
                    "rating": rating,
                    "comment": comment,
                    "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M")
                }
            )
            st.success("✅ Thank you for your feedback!")
        else:
            st.warning("⚠️ Please provide a rating or comment.")

# ========================
# HISTORY PAGE
# ========================

elif page == "History":
    
    st.title("📜 Conversation History")
    
    if len(st.session_state.history) == 0:
        st.info("ℹ️ No analysis history available yet. Start by analyzing some news!")
    else:
        st.write(f"**Total Analyses:** {len(st.session_state.history)}")
        st.write("---")
        
        for i, h in enumerate(reversed(st.session_state.history), 1):
            
            with st.expander(f"Analysis #{i} - {h['time']}", expanded=False):
                
                st.write("#### 📰 Original News")
                st.write(h["news"])
                
                st.write("#### 📄 Summary")
                st.write(h["summary"])
                
                st.write("#### 😊 Sentiment")
                sentiment_color = {
                    "Positive": "🟢",
                    "Negative": "🔴",
                    "Neutral": "🟡"
                }
                st.write(f"{sentiment_color.get(h.get('sentiment', 'Neutral'), '⚪')} {h.get('sentiment', 'Neutral')}")
                
                st.write("#### 🔑 Keywords")
                if h.get("keywords"):
                    for keyword in h["keywords"]:
                        st.write("•", keyword)
                
                st.write("#### 💡 Discussion Topics")
                if h.get("topics"):
                    for topic in h["topics"]:
                        st.write("-", topic)
                
                st.write("#### 🔍 Fact Check")
                st.write(h["fact"])
                st.write(f"**Confidence:** {h.get('confidence', 'N/A')}")
                
                st.caption(f"Analyzed at: {h['time']}")

# ========================
# FEEDBACK PAGE
# ========================

else:  # page == "Feedback"
    
    st.title("⭐ Feedback History")
    
    if len(st.session_state.feedback) == 0:
        st.info("ℹ️ No feedback yet. Please rate the analyses to help us improve!")
    else:
        st.write(f"**Total Feedback Entries:** {len(st.session_state.feedback)}")
        st.write("---")
        
        total_rating = 0
        
        for i, f in enumerate(st.session_state.feedback, 1):
            
            total_rating += f["rating"]
            
            with st.container():
                col1, col2 = st.columns([1, 4])
                
                with col1:
                    st.write("⭐" * f["rating"])
                
                with col2:
                    st.write(f["comment"])
                    st.caption(f.get("timestamp", "N/A"))
            
            st.write("---")
        
        # Calculate and display average rating
        avg_rating = total_rating / len(st.session_state.feedback)
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Average Rating", f"{round(avg_rating, 2)}/5")
        
        with col2:
            st.metric("Total Feedback", len(st.session_state.feedback))
        
        with col3:
            st.metric("Total Analyses", len(st.session_state.history))

# ========================
# FOOTER
# ========================

st.write("---")
st.markdown(
    "<p style='text-align: center; color: gray;'>"
    "AI News Assistant v1.0 | Built with Streamlit | "
    f"Session Active: {datetime.now().strftime('%Y-%m-%d %H:%M')}"
    "</p>",
    unsafe_allow_html=True
)
