import streamlit as st
import random
from datetime import datetime

st.set_page_config(
    page_title="AI News Assistant",
    page_icon="📰",
    layout="wide"
)

# ------------------------
# Session State
# ------------------------
if "history" not in st.session_state:
    st.session_state.history = []

if "feedback" not in st.session_state:
    st.session_state.feedback = []

# ------------------------
# AI Simulation Functions
# ------------------------

def event_analyzer(news):
    words = news.split()

    summary = (
        "This news discusses "
        + " ".join(words[:25])
        + ("..." if len(words) > 25 else "")
    )

    keywords = list(set([w.capitalize() for w in words if len(w) > 5]))[:6]

    sentiment = random.choice(
        ["Positive", "Negative", "Neutral"]
    )

    return summary, keywords, sentiment


def topic_generator(news):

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

    facts = [
        ("Claim appears supported.", "High"),
        ("Needs additional verification.", "Medium"),
        ("Potential misinformation detected.", "Low"),
        ("Source credibility should be verified.", "Medium"),
        ("Evidence appears consistent.", "High")
    ]

    return random.choice(facts)

# ------------------------
# Sidebar
# ------------------------

st.sidebar.title("📊 Dashboard")

st.sidebar.metric(
    "Analyses",
    len(st.session_state.history)
)

st.sidebar.metric(
    "Feedback",
    len(st.session_state.feedback)
)

st.sidebar.success("AI News Assistant")

st.sidebar.write("---")

page = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "History",
        "Feedback"
    ]
)

# ------------------------
# HOME
# ------------------------

if page == "Home":

    st.title("📰 AI-Powered News Assistant")

    st.write(
        "Analyze news, generate discussion topics, and perform AI-based fact checking."
    )

    news = st.text_area(
        "Enter News/Event",
        height=200
    )

    if st.button("🚀 Analyze News"):

        if news.strip() == "":
            st.warning("Please enter some news.")
        else:

            summary, keywords, sentiment = event_analyzer(news)

            topics = topic_generator(news)

            fact, confidence = fact_checker(news)

            st.success("Analysis Complete")

            col1, col2 = st.columns(2)

            with col1:

                st.subheader("📄 Summary")

                st.write(summary)

                st.subheader("😊 Sentiment")

                st.info(sentiment)

            with col2:

                st.subheader("🔑 Keywords")

                for k in keywords:
                    st.write("•", k)

            st.write("---")

            st.subheader("💡 Suggested Topics")

            for t in topics:
                st.write("✅", t)

            st.write("---")

            st.subheader("✅ Fact Checker")

            st.write(fact)

            st.progress(
                {
                    "Low":30,
                    "Medium":60,
                    "High":100
                }[confidence]
            )

            st.write("Confidence:", confidence)

            st.session_state.history.append(
                {
                    "time":datetime.now().strftime("%Y-%m-%d %H:%M"),
                    "news":news,
                    "summary":summary,
                    "topics":topics,
                    "fact":fact
                }
            )

    st.write("---")

    st.subheader("⭐ Rate this Analysis")

    rating = st.slider(
        "Rating",
        1,
        5,
        5
    )

    comment = st.text_input(
        "Comment"
    )

    if st.button("Submit Feedback"):

        st.session_state.feedback.append(
            {
                "rating":rating,
                "comment":comment
            }
        )

        st.success("Feedback Submitted")

# ------------------------
# HISTORY
# ------------------------

elif page == "History":

    st.title("📜 Conversation History")

    if len(st.session_state.history)==0:

        st.info("No history available.")

    else:

        for i,h in enumerate(reversed(st.session_state.history),1):

            with st.expander(f"Analysis {i}"):

                st.write("### News")

                st.write(h["news"])

                st.write("### Summary")

                st.write(h["summary"])

                st.write("### Topics")

                for t in h["topics"]:
                    st.write("-",t)

                st.write("### Fact Check")

                st.write(h["fact"])

                st.caption(h["time"])

# ------------------------
# FEEDBACK
# ------------------------

else:

    st.title("⭐ Feedback History")

    if len(st.session_state.feedback)==0:

        st.info("No feedback yet.")

    else:

        total=0

        for f in st.session_state.feedback:

            total+=f["rating"]

            st.write("⭐"*f["rating"])

            st.write(f["comment"])

            st.write("---")

        avg=total/len(st.session_state.feedback)

        st.metric(
            "Average Rating",
            round(avg,2)
        )
