# 💬 WhatsApp Conversation Intelligence

### Communication Patterns, Engagement & Text Analytics Platform 

<p align="center">

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-11557C?style=for-the-badge)
![Seaborn](https://img.shields.io/badge/Seaborn-Analytics-4C72B0?style=for-the-badge)
![Status](https://img.shields.io/badge/Project-Completed-2EA44F?style=for-the-badge)

</p>

<p align="center">
  <img src="visuals/whatsapp_chat_analyzer_dashboard.png" alt="WhatsApp Chat Analyzer Dashboard" width="100%">
</p>

<p align="center">
  <b>Transform exported WhatsApp chats into interactive communication insights using Python, Pandas and Streamlit.</b>
</p>

---

## 📌 Table of Contents

- [📖 Project Overview](#-project-overview)
- [🎯 Business & Analytical Objective](#-business--analytical-objective)
- [✨ Key Features](#-key-features)
- [🔄 Analytical Workflow](#-analytical-workflow)
- [📊 Dashboard Analysis](#-dashboard-analysis)
- [🛠️ Tech Stack](#-tech-stack)
- [📂 Project Structure](#-project-structure)
- [▶️ Running the Application](#️-running-the-application)
- [📸 Dashboard Preview](#-dashboard-preview)
- [💡 Key Analytical Outcomes](#-key-analytical-outcomes)
- [🧠 Skills Demonstrated](#-skills-demonstrated)
- [🔐 Data Privacy](#-data-privacy)
- [⚠️ Limitations](#️-limitations)
- [🚀 Future Enhancements](#-future-enhancements)
- [👨‍💻 Author](#-author)
---

## 📖 Project Overview

**WhatsApp Chat Analyzer** is an interactive Python application that converts an exported WhatsApp `.txt` chat into structured communication insights.

The application combines:

- Data preprocessing
- Regex-based chat parsing
- Datetime feature engineering
- User-level analysis
- Time-series analysis
- Activity pattern analysis
- Text frequency analysis
- WordCloud visualization
- Emoji analysis
- Interactive dashboarding

Users can upload a WhatsApp chat export, select **Overall** analysis or an individual participant, and generate a comprehensive analytical view through a Streamlit dashboard.

---

## 🎯 Business & Analytical Objective

The project is designed to answer practical questions such as:

> **Who contributes most to the conversation?**

> **When is the conversation most active?**

> **How does communication volume change over time?**

> **Which days and months have the highest activity?**

> **Which time periods show concentrated communication?**

> **What words appear most frequently?**

> **Which emojis dominate the conversation?**

The goal is to transform unstructured chat text into **structured, measurable and visually interpretable insights**.

---

## ✨ Key Features

### 📤 Flexible Chat Upload
- Upload exported WhatsApp `.txt` chat files directly through the dashboard.
- No hardcoded dataset is required by the application.

### 👤 Participant-Level Analysis
- Analyze the complete conversation using **Overall** mode.
- Drill down into individual participants.

### 📊 KPI-Based Summary
Quickly monitor:

- Total Messages
- Total Words
- Media Shared
- Links Shared

### 👥 User Participation Analysis
- Identify the most active participants.
- Compare message contribution.
- View percentage participation.

### 📈 Timeline Analysis
Analyze communication volume across:

- Monthly timelines
- Daily timelines

### 📅 Activity Analysis
Identify:

- Most active days
- Most active months

### 🔥 Online Activity Heatmap
Explore message concentration across:

- Days of the week
- Hourly time periods

### ☁️ WordCloud
Visually explore frequently occurring terms across the conversation.

### 🔤 Common Word Analysis
- Normalize text
- Remove punctuation
- Apply custom Hinglish stop words
- Calculate the top 25 words
- Visualize word frequency

### 😊 Emoji Analysis
- Extract emojis from messages
- Calculate emoji frequency
- Visualize the top emojis

---

## 🔄 Analytical Workflow

```text
WhatsApp .TXT Export
        │
        ▼
File Upload through Streamlit
        │
        ▼
Regex-Based Message Parsing
        │
        ▼
Date & Time Extraction
        │
        ▼
User / Message Separation
        │
        ▼
Datetime Feature Engineering
        │
        ├── Year
        ├── Month
        ├── Date
        ├── Day
        ├── Hour
        ├── Minute
        └── Time Period
        │
        ▼
Structured Pandas DataFrame
        │
        ▼
Analytical Processing
        │
        ├── KPI Analysis
        ├── User Analysis
        ├── Timeline Analysis
        ├── Activity Analysis
        ├── Heatmap Analysis
        ├── Word Frequency
        └── Emoji Frequency
        │
        ▼
Visualization Layer
        │
        ├── Bar Charts
        ├── Line Charts
        ├── Heatmap
        ├── WordCloud
        └── Pie Chart
        │
        ▼
Interactive Streamlit Dashboard
```
---

## 📊 Dashboard Analysis

### 1. 📌 Top Statistics

The dashboard begins with four high-level KPIs:

| KPI | Description |
|---|---|
| **Total Messages** | Total number of messages in the selected scope |
| **Total Words** | Total words across analyzed messages |
| **Media Shared** | Count of media-placeholder messages |
| **Links Shared** | Number of URLs detected in messages |

These KPIs provide an immediate snapshot of **communication volume, content activity, and engagement patterns**.

---

## 2. 👥 Most Busy Users

Available for **Overall** conversation analysis.

- 👤 Compares message volume by participant
- 📊 Shows each participant's percentage contribution
- 🔎 Identifies the most active users

---

## 3. 📈 Timeline Analysis

### Monthly Timeline
Tracks monthly message volume to reveal long-term trends.

### Daily Timeline
Tracks daily message volume to identify activity spikes and dips.

---

## 4. 📅 Activity Map

### Most Busy Day
Compares message activity across weekdays.

### Most Busy Month
Compares activity across calendar months.

Helps identify recurring communication patterns.

---

## 5. 🔥 Online Activity Map

**Day of Week × Time Period × Message Volume**

The heatmap highlights periods of high and low communication activity.

---

## 6. ☁️ WordCloud

Visualizes frequently used words to highlight dominant vocabulary and recurring conversation themes.

---

## 7. 🔤 Most Common Words

Text-frequency analysis includes:

- Lowercase normalization
- Punctuation cleaning
- Custom Hinglish stop-word filtering
- Message filtering
- Word-frequency counting

Results are presented through a **frequency table** and **horizontal bar chart**, featuring the **Top 25 words**.

---

## 8. 😊 Emoji Analysis

Analyzes emoji usage separately from text.

- 📊 Emoji frequency table
- 🔝 Top 8 emojis

Provides additional insight into **communication style and expression patterns**.

---

# 🛠️ Tech Stack

| Category | Technologies |
|---|---|
| **Language** | Python |
| **Data Processing** | Pandas |
| **Dashboard** | Streamlit |
| **Visualization** | Matplotlib, Seaborn |
| **Text Visualization** | WordCloud |
| **Emoji Processing** | Emoji |
| **URL Detection** | URLExtract |
| **Text Parsing** | Python Regex |
| **Development** | Jupyter Notebook / Python |

---

# 📂 Project Structure

```text
whatsapp-chat-analyzer/
│
├── visuals/
│   ├── whatsapp_chat_analyzer_dashboard.png
│   ├── timeline_analysis.png
│   ├── activity_map.png
│   ├── online_activity_map.png
│   ├── wordcloud_analysis.png
│   ├── common_words_analysis.png
│   └── emoji_analysis.png
│
├── app.py
├── helper.py
├── preprocessor.py
├── stop_hinglish.txt
├── whatsapp_chat_analysis.ipynb
├── requirements.txt
├── README.md
└── .gitignore
```

---

### File Responsibilities

| File | Purpose |
|---|---|
| `app.py` | Streamlit dashboard and user interaction layer |
| `preprocessor.py` | WhatsApp message parsing and feature engineering |
| `helper.py` | Analytical functions and calculations |
| `stop_hinglish.txt` | Custom Hinglish stop-word list |
| `whatsapp_chat_analysis.ipynb` | Exploratory analysis and development workflow |
| `requirements.txt` | Python dependencies |
| `visuals/` | Dashboard screenshots and documentation visuals |
| `README.md` | Project documentation |

---

# ▶️ Running the Application

Start the Streamlit application with:

```bash
streamlit run app.py
```

The dashboard will open automatically in your browser.

### 🔄 Usage Flow

```text
Upload WhatsApp .txt Export
          ↓
Select Overall or Participant
          ↓
Click "🚀 Show Analysis"
          ↓
Explore the Analytical Dashboard
```
---

# 📸 Dashboard Preview

## 🏠 Interactive Dashboard

<p align="center">
<img src="visuals/whatsapp_chat_analyzer_dashboard.png" alt="WhatsApp Chat Analyzer Dashboard" width="100%">
</p>

---

## 📈 Timeline Analysis

<p align="center">
<img src="visuals/timeline_analysis.png" alt="Timeline Analysis" width="100%">
</p>

---

## 📅 Activity Map

<p align="center">
<img src="visuals/activity_map.png" alt="Activity Map" width="100%">
</p>

---

## 🔥 Online Activity Map

<p align="center">
<img src="visuals/online_activity_map.png" alt="Online Activity Map" width="100%">
</p>

---

## ☁️ WordCloud

<p align="center">
<img src="visuals/wordcloud_analysis.png" alt="WhatsApp WordCloud Analysis" width="100%">
</p>

---

## 🔤 Most Common Words

<p align="center">
<img src="visuals/common_words_analysis.png" alt="Most Common Words Analysis" width="100%">
</p>

---

## 😊 Emoji Analysis

<p align="center">
<img src="visuals/emoji_analysis.png" alt="Emoji Analysis" width="100%">
</p>

---

# 💡 Key Analytical Outcomes

The application transforms raw WhatsApp chat data into measurable communication insights:

### 👥 Participation
Identify the most active participants and their contribution levels.

### 📈 Communication Trends
Track message volume and activity changes over time.

### 📅 Temporal Patterns
Identify the busiest days and months.

### ⏰ Activity Concentration
Discover peak communication periods using day-time heatmaps.

### 📝 Vocabulary Patterns
Analyze frequently used words and recurring terms.

### 😊 Emoji Usage
Measure emoji frequency and usage patterns.

### 🔗 Content Sharing
Track shared media and links across conversations.

---

# 🧠 Skills Demonstrated

This project demonstrates practical experience across **Python analytics, data processing, text analysis, visualization, and dashboard development**.

| Skill Area | Technologies / Skills | Application |
|---|---|---|
| 🐍 **Programming** | Python | Core application development |
| 🧹 **Data Preparation** | Data Cleaning & Preprocessing | Preparing raw chat data for analysis |
| 🔎 **Data Extraction** | Regex | Parsing WhatsApp messages and extracting structured fields |
| 📅 **Date & Time** | Datetime Processing | Analyzing dates, months, weekdays, and time periods |
| 🔄 **Feature Engineering** | Derived Features | Creating analytical variables from raw messages |
| 🐼 **Data Manipulation** | Pandas | Filtering, transforming, aggregating, and analyzing data |
| 📊 **Analytics** | Aggregation & Grouping | Generating user-level and temporal metrics |
| 📈 **Time-Series** | Timeline Analysis | Identifying communication trends over time |
| 👥 **User Analytics** | Participant-Level Analysis | Measuring user activity and contribution |
| 🔥 **Heatmap Analysis** | Day × Time Analysis | Identifying peak communication periods |
| 📝 **Text Analytics** | Word Frequency Analysis | Identifying commonly used words and terms |
| ☁️ **Text Visualization** | WordCloud | Visualizing dominant vocabulary |
| 😊 **Emoji Analytics** | Emoji Frequency Analysis | Measuring emoji usage and patterns |
| 📉 **Data Visualization** | Matplotlib & Seaborn | Creating analytical charts and visual insights |
| 🎨 **Dashboard Design** | Streamlit UI | Building an interactive analytical dashboard |
| 🚀 **Application Development** | Streamlit | Deploying the analysis as an interactive web application |
| 🧩 **Software Structure** | Modular Python Development | Separating preprocessing, analysis, and application logic |
---

# 🔐 Data Privacy

This project analyzes **user-provided WhatsApp chat exports** while keeping personal conversations local.

- 🔒 Personal chat exports are **not included** in the repository.
- 🚫 Private conversation data should **never be committed** to GitHub.
- 📤 Users should upload their own `.txt` export locally.
- 🛡️ Sensitive or personally identifiable information should be excluded from public repositories.
- 📦 The repository contains only the **analysis application and supporting resources**.

---

# ⚠️ Limitations

- 📄 The parser is designed for the WhatsApp export format used during development.
- 🔧 Different export formats may require preprocessing adjustments.
- 📝 Text analysis uses frequency counts and does not perform sentiment analysis.
- ☁️ WordCloud represents word frequency, not semantic topic modeling.
- 📊 Results depend on the quality and completeness of the uploaded chat export.

---

## 🚀 Future Enhancements

- 🧠 **Sentiment Analysis** — Identify positive, neutral, and negative communication patterns.
- 🏷️ **Topic Detection** — Discover recurring conversation themes.
- 🔍 **Advanced Filters** — Filter by date, participant, keywords, media, and links.
- 📥 **Report Export** — Export insights to Excel, CSV, or PDF.
- 🤖 **AI-Powered Insights** — Generate automated summaries and key observations.
- ☁️ **Cloud Deployment** — Make the dashboard accessible as a web application.
- 🔐 **Enhanced Privacy** — Strengthen privacy-first and local data processing.

> **Roadmap:** Evolve from descriptive chat analytics into a comprehensive, privacy-conscious conversation intelligence platform.

---

# 👨‍💻 Author

### Danish Ansari

**Data Analyst | Business Intelligence | Power BI | SQL | Machine Learning | Python**

I build data-driven analytical solutions focused on **Business Intelligence, Data Analytics, Financial Analytics, and Decision Support**.

### 🔗 Connect With Me

📧 **Email:** [danish.ansari76@gmail.com](mailto:danish.ansari76@gmail.com)  
💼 **LinkedIn:** [linkedin.com/in/itsdanishansari](https://linkedin.com/in/itsdanishansari)  
🐙 **GitHub:** [github.com/itsdanishansari](https://github.com/itsdanishansari)

---

<p align="center">

### 📊 Turning Data into Actionable Intelligence

**Analyze → Visualize → Interpret → Decide**

</p>
