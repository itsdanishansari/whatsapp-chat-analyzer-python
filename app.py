import streamlit as st
import preprocessor
import helper
import matplotlib.pyplot as plt
import seaborn as sns


st.set_page_config(
    page_title="WhatsApp Chat Analyzer",
    page_icon="💬",
    layout="wide"
)


st.markdown("""
<style>

    /* Main background */
    .stApp {
    background-color: #eef3f8;
}


    .subtitle {
        color: #6b7280;
        font-size: 16px;
        margin-bottom: 25px;
    }

    /* KPI cards */
   /* KPI cards */
.metric-card {
    padding: 22px;
    border-radius: 16px;
    border: 1px solid #e5e7eb;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.08);
    text-align: center;
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}

/* KPI card hover */
.metric-card:hover {
    transform: translateY(-3px);
    box-shadow: 0 8px 18px rgba(0, 0, 0, 0.12);
}

/* Individual KPI colors */

.kpi-messages {
    background: linear-gradient(135deg, #e0f2fe, #bae6fd);
    border-left: 5px solid #0284c7;
}

.kpi-words {
    background: linear-gradient(135deg, #ede9fe, #ddd6fe);
    border-left: 5px solid #7c3aed;
}

.kpi-media {
    background: linear-gradient(135deg, #dcfce7, #bbf7d0);
    border-left: 5px solid #16a34a;
}

.kpi-links {
    background: linear-gradient(135deg, #fef3c7, #fde68a);
    border-left: 5px solid #d97706;
}

/* KPI title */
.metric-title {
    color: #374151;
    font-size: 13px;
    font-weight: 700;
    letter-spacing: 0.5px;
}

/* KPI value */
.metric-value {
    font-size: 32px;
    font-weight: 800;
    margin-top: 7px;
}



    .metric-value {
        font-size: 30px;
        font-weight: 700;
        margin-top: 5px;
    }

    /* Section headers */
    .section-title {
        font-size: 25px;
        font-weight: 700;
        margin-top: 30px;
        margin-bottom: 15px;
    }

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background-color: #111827;
    }

    

/* Sidebar text */
section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3,
section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] label {
    color: white;
}

/* Analyze button */
section[data-testid="stSidebar"] .stButton > button {
    background: linear-gradient(135deg, #25D366, #128C7E);
    color: white !important;
    border: none;
    border-radius: 10px;
    font-size: 15px;
    font-weight: 700;
    padding: 10px 16px;
    box-shadow: 0 4px 10px rgba(0, 0, 0, 0.20);
}

/* Analyze button hover */
section[data-testid="stSidebar"] .stButton > button:hover {
    background: linear-gradient(135deg, #20BD5A, #0F766E);
    color: white !important;
    border: none;
}

/* Selectbox text */
section[data-testid="stSidebar"] [data-baseweb="select"] {
    color: #111827;
}

</style>
""", unsafe_allow_html=True)


st.sidebar.title("💬 WhatsApp Chat Analyzer")

st.sidebar.markdown(
    "Upload your exported WhatsApp chat and explore "
    "messages, users, words, emojis and activity patterns."
)

uploaded_file = st.sidebar.file_uploader(
    "Upload WhatsApp Chat",
    type=["txt"]
)


if uploaded_file is not None:

    bytes_data = uploaded_file.getvalue()
    data = bytes_data.decode("utf-8")

    df = preprocessor.preprocess(data)

    user_list = df["user"].unique().tolist()

    if "group_notification" in user_list:
        user_list.remove("group_notification")

    user_list.sort()
    user_list.insert(0, "Overall")

    selected_user = st.sidebar.selectbox(
        "Analyze Chat For",
        user_list
    )

    analyze = st.sidebar.button(
        "🚀 Show Analysis",
        use_container_width=True
    )

    if analyze:

        st.title("WhatsApp Chat Analysis")

        st.markdown(
            '<div class="subtitle">'
            f'Analysis for: <b>{selected_user}</b>'
            '</div>',
            unsafe_allow_html=True
        )


        # =========================================================
        # TOP STATISTICS
        # =========================================================

        num_messages, num_words, num_media_messages, num_links = (
            helper.fetch_stats(selected_user, df)
        )

        st.markdown(
            '<div class="section-title">Top Statistics</div>',
            unsafe_allow_html=True
        )

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.markdown(
                f"""
                <div class="metric-card kpi-messages">
                    <div class="metric-title">TOTAL MESSAGES</div>
                    <div class="metric-value">{num_messages:,}</div>
                </div>
                """,
                unsafe_allow_html=True
            )

        with col2:
            st.markdown(
                f"""
                <div class="metric-card kpi-words">
                    <div class="metric-title">TOTAL WORDS</div>
                    <div class="metric-value">{num_words:,}</div>
                </div>
                """,
                unsafe_allow_html=True
            )

        with col3:
            st.markdown(
                f"""
                <div class="metric-card kpi-media">
                    <div class="metric-title">MEDIA SHARED</div>
                    <div class="metric-value">{num_media_messages:,}</div>
                </div>
                """,
                unsafe_allow_html=True
            )

        with col4:
            st.markdown(
                f"""
                <div class="metric-card kpi-links">
                    <div class="metric-title">LINKS SHARED</div>
                    <div class="metric-value">{num_links:,}</div>
                </div>
                """,
                unsafe_allow_html=True
            )


        # =========================================================
        # MOST BUSY USERS
        # =========================================================

        if selected_user == "Overall":

            st.markdown(
                '<div class="section-title">Most Busy Users</div>',
                unsafe_allow_html=True
            )

            x, new_df = helper.most_busy_users(df)

            col1, col2 = st.columns([1.4, 1])

            with col1:

                fig, ax = plt.subplots(figsize=(8, 4))

                ax.bar(
                    x.index,
                    x.values
                )

                ax.set_ylabel("Messages")
                ax.set_xlabel("Users")
                ax.tick_params(axis="x", rotation=35)

                plt.tight_layout()

                st.pyplot(fig)

                plt.close(fig)

            with col2:

                st.dataframe(
                    new_df,
                    use_container_width=True,
                    hide_index=True
                )


        # =========================================================
        # TIMELINE ANALYSIS
        # =========================================================

        st.markdown(
            '<div class="section-title">Timeline Analysis</div>',
            unsafe_allow_html=True
        )

        col1, col2 = st.columns(2)


        # Monthly Timeline
        with col1:

            st.subheader("Monthly Timeline")

            timeline = helper.monthly_timeline(
                selected_user,
                df
            )

            fig, ax = plt.subplots(figsize=(8, 4))

            ax.plot(
                timeline["time"],
                timeline["message"],
                marker="o",
                linewidth=2
            )

            ax.set_xlabel("Month")
            ax.set_ylabel("Messages")
            ax.tick_params(axis="x", rotation=45)

            plt.tight_layout()

            st.pyplot(fig)

            plt.close(fig)


        # Daily Timeline
        with col2:

            st.subheader("Daily Timeline")

            daily_timeline = helper.daily_timeline(
                selected_user,
                df
            )

            fig, ax = plt.subplots(figsize=(8, 4))

            ax.plot(
                daily_timeline["only_date"],
                daily_timeline["message"],
                linewidth=2
            )

            ax.set_xlabel("Date")
            ax.set_ylabel("Messages")
            ax.tick_params(axis="x", rotation=45)

            plt.tight_layout()

            st.pyplot(fig)

            plt.close(fig)


        # =========================================================
        # ACTIVITY MAP
        # =========================================================

        st.markdown(
            '<div class="section-title">Activity Map</div>',
            unsafe_allow_html=True
        )

        col1, col2 = st.columns(2)


        # Most Busy Day
        with col1:

            st.subheader("Most Busy Day")

            busy_day = helper.week_activity_map(
                selected_user,
                df
            )

            fig, ax = plt.subplots(figsize=(8, 4))

            ax.bar(
                busy_day.index,
                busy_day.values
            )

            ax.set_xlabel("Day")
            ax.set_ylabel("Messages")
            ax.tick_params(axis="x", rotation=35)

            plt.tight_layout()

            st.pyplot(fig)

            plt.close(fig)


        # Most Busy Month
        with col2:

            st.subheader("Most Busy Month")

            busy_month = helper.month_activity_map(
                selected_user,
                df
            )

            fig, ax = plt.subplots(figsize=(8, 4))

            ax.bar(
                busy_month.index,
                busy_month.values
            )

            ax.set_xlabel("Month")
            ax.set_ylabel("Messages")
            ax.tick_params(axis="x", rotation=35)

            plt.tight_layout()

            st.pyplot(fig)

            plt.close(fig)


        # =========================================================
        # ONLINE ACTIVITY MAP
        # =========================================================

        st.markdown(
            '<div class="section-title">Online Activity Map</div>',
            unsafe_allow_html=True
        )

        user_heatmap = helper.activity_heatmap(
            selected_user,
            df
        )

        fig, ax = plt.subplots(
            figsize=(16, 5)
        )

        sns.heatmap(
            user_heatmap,
            cmap="Blues",
            linewidths=0.3,
            ax=ax
        )

        ax.set_xlabel("Time Period")
        ax.set_ylabel("Day")

        plt.tight_layout()

        st.pyplot(fig)

        plt.close(fig)


        # =========================================================
        # WORDCLOUD
        # =========================================================

        st.markdown(
            '<div class="section-title">WordCloud</div>',
            unsafe_allow_html=True
        )

        df_wc = helper.create_wordcloud(
            selected_user,
            df
        )

        fig, ax = plt.subplots(
            figsize=(14, 5)
        )

        ax.imshow(
            df_wc,
            interpolation="bilinear"
        )

        ax.axis("off")

        plt.tight_layout()

        st.pyplot(fig)

        plt.close(fig)


        # =========================================================
        # MOST COMMON WORDS
        # =========================================================

        st.markdown(
            '<div class="section-title">Most Common Words</div>',
            unsafe_allow_html=True
        )

        most_common_df = helper.most_common_words(
            selected_user,
            df
        )

        col1, col2 = st.columns([1, 1.4])

        with col1:

            st.dataframe(
                most_common_df,
                use_container_width=True,
                hide_index=True
            )

        with col2:

            fig, ax = plt.subplots(
                figsize=(8, 7)
            )

            ax.barh(
                most_common_df["word"].iloc[::-1],
                most_common_df["count"].iloc[::-1]
            )

            ax.set_xlabel("Frequency")
            ax.set_ylabel("Word")

            plt.tight_layout()

            st.pyplot(fig)

            plt.close(fig)


        # =========================================================
        # EMOJI ANALYSIS
        # =========================================================

        st.markdown(
            '<div class="section-title">Emoji Analysis</div>',
            unsafe_allow_html=True
        )

        emoji_df = helper.emoji_helper(
            selected_user,
            df
        )

        if not emoji_df.empty:

            col1, col2 = st.columns([1, 1.2])

            with col1:

                st.dataframe(
                    emoji_df,
                    use_container_width=True,
                    hide_index=True
                )

            with col2:

                fig, ax = plt.subplots(
                    figsize=(7, 7)
                )

                top_emojis = emoji_df.head(8)

                ax.pie(
                    top_emojis["count"],
                    labels=top_emojis["emoji"],
                    autopct="%1.1f%%",
                    startangle=90
                )

                ax.set_title("Top Emojis")

                plt.tight_layout()

                st.pyplot(fig)

                plt.close(fig)

        else:

            st.info(
                "No emojis found for the selected user."
            )