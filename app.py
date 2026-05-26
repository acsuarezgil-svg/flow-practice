import time
from datetime import datetime
from pathlib import Path

import pandas as pd
import streamlit as st

st.set_page_config(page_title="Flow Practice", layout="wide")

st.markdown("""
<style>
    .stApp {
        background: linear-gradient(135deg, #f4f7fb 0%, #e9eefb 100%);
        color: #111827;
    }

    section[data-testid="stSidebar"] {
        background: rgba(255,255,255,0.7);
        backdrop-filter: blur(10px);
    }

    .block-container {
        padding-top: 2rem;
    }

    h1, h2, h3, h4, h5, h6, p, label, span {
        color: #111827 !important;
    }

    div[data-testid="stMetric"] {
        background: white;
        padding: 18px;
        border-radius: 18px;
        box-shadow: 0 6px 18px rgba(0,0,0,0.06);
    }

    div[data-baseweb="select"] > div {
        background-color: #111827 !important;
        color: white !important;
        border-radius: 12px;
    }

    button[kind="primary"] {
        border-radius: 14px !important;
        background: linear-gradient(135deg, #6366f1, #8b5cf6) !important;
        color: white !important;
        border: none !important;
        font-weight: 600 !important;
    }

    div.stButton > button {
        border-radius: 14px;
        height: 3rem;
    }

    div[data-testid="stAlert"] {
        border-radius: 14px;
    }
</style>
""", unsafe_allow_html=True)

st.caption("Intentional timers for practice, creativity, movement, and life.")

st.markdown("### 📝 Daily Intention")

daily_intention = st.text_input(
    "Daily Intention",
    placeholder="Example: Stay present and practice calmly",
    label_visibility="collapsed",
)

if daily_intention:
    st.info(f"🌱 Today's intention: {daily_intention}")

st.markdown("""
<div style="
    padding: 1.2rem;
    border-radius: 20px;
    background: linear-gradient(135deg, #6366f1, #8b5cf6);
    color: white;
    margin-bottom: 1.5rem;
">
    <h3 style="margin:0; color:white;">🔥 Today's Focus</h3>
    <p style="margin-bottom:0; color:white;">
        Showing up consistently matters more than perfection.
    </p>
</div>
""", unsafe_allow_html=True)

DATA_PATH = Path("data/sessions.csv")
DATA_PATH.parent.mkdir(exist_ok=True)

# -----------------------------
# SIDEBAR
# -----------------------------
with st.sidebar:
    st.markdown("# 🌱 Flow Practice")

    st.caption("Intentional practice and flow tracking")

    st.divider()

    st.markdown("### Quick Stats")

    if DATA_PATH.exists():
        sidebar_df = pd.read_csv(DATA_PATH)

        total_sessions = len(sidebar_df)
        total_minutes_sidebar = int(sidebar_df["minutes"].sum())

        st.metric("Sessions", total_sessions)
        st.metric("Minutes", total_minutes_sidebar)

    st.divider()

    st.markdown("### Categories")
    st.markdown("""
🛹 Skateboarding  
📚 Reading  
🎨 Drawing  
🎵 Music  
💃 Dance  
🧹 Chores  
✨ Custom  
""")

ACTIVITIES = {
    "🛹 Skateboarding": ["Ollies", "Kick Turns", "Switch Riding", "Hippie Jumps", "Cruising"],
    "📚 Reading": ["Book Reading", "Study", "Poetry", "Technical Reading"],
    "🎨 Drawing": ["Sketching", "Gesture Drawing", "Shading", "Creative Drawing"],
    "🎵 Music": ["Piano", "Chords", "Scales", "Song Practice"],
    "💃 Dance": ["Footwork", "Choreography", "Freestyle", "Stretch"],
    "🧹 Chores": ["Cleaning", "Laundry", "Garage", "Yard Work"],
    "✨ Custom": ["Custom"],
    "😌 Recovery": ["Rest Day", "Stretching", "Mobility", "Light Walk", "Meditation"],
}

DURATIONS = {
    "5 min": 5,
    "10 min": 10,
    "15 min": 15,
    "30 min": 30,
    "45 min": 45,
    "1 hr": 60,
}

CATEGORY_COLORS = {
    "🛹 Skateboarding": "#f97316",
    "📚 Reading": "#3b82f6",
    "🎨 Drawing": "#ec4899",
    "🎵 Music": "#8b5cf6",
    "💃 Dance": "#14b8a6",
    "🧹 Chores": "#f59e0b",
    "😌 Recovery": "#10b981",
    "✨ Custom": "#64748b",
}

music_apps = {
        "None": "",
        "Spotify": "https://open.spotify.com/search/focus%20playlist",
        "YouTube": "https://www.youtube.com/results?search_query=focus+music",
        "Suno": "https://suno.com",
        "Apple Music": "https://music.apple.com/search?term=focus%20music",
    }

def play_chime(path="sounds/chime.mp3"):
    if Path(path).exists():
        st.audio(path, format="audio/mp3")


def save_session(category, activity, minutes):
    row = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "date": datetime.now().strftime("%Y-%m-%d"),
        "category": category,
        "activity": activity,
        "minutes": minutes,
    }

    if DATA_PATH.exists():
        df = pd.read_csv(DATA_PATH)
        df = pd.concat([df, pd.DataFrame([row])], ignore_index=True)
    else:
        df = pd.DataFrame([row])

    df.to_csv(DATA_PATH, index=False)

st.title("🌱 Flow Practice")
st.caption("Intentional timers for practice, creativity, movement, and life.")

tab_timer, tab_quick_log, tab_progress = st.tabs(
    ["⏱ Practice Timer", "➕ Quick Log", "📊 Progress"]
)

with tab_timer:
    st.subheader("Choose your session")

    # -----------------------------
    # MULTI ACTIVITY MODE
    # -----------------------------
    multi_mode = st.toggle("🔀 Multi-Activity Session", value=False)

    if not multi_mode:
        col1, col2 = st.columns(2)

        with col1:
            category = st.selectbox("Category", list(ACTIVITIES.keys()))

        with col2:
            if category == "✨ Custom":
                custom_category = st.text_input(
                    "Custom category",
                    placeholder="Example: Language Learning"
                )

                custom_activity = st.text_input(
                    "Custom activity",
                    placeholder="Example: Spanish practice"
                )

                final_category = (
                    custom_category.strip()
                    if custom_category.strip()
                    else "✨ Custom"
                )

                activity = (
                    custom_activity.strip()
                    if custom_activity.strip()
                    else "Custom"
                )

                category_color = CATEGORY_COLORS.get(
                    final_category,
                    "#6366f1"
                )

            else:
                final_category = category
                activity = st.selectbox(
                    "Activity",
                    ACTIVITIES[category]
                )

                category_color = CATEGORY_COLORS.get(
                    final_category,
                    "#6366f1"
                )

    else:
        final_category = "🔀 Multi-Activity"

        activity_options = []

        for cat, acts in ACTIVITIES.items():
            if cat != "✨ Custom":
                for act in acts:
                    activity_options.append(f"{cat} — {act}")

        selected_activities = st.multiselect(
            "Choose activities for this session",
            activity_options,
            default=activity_options[:2],
        )

        activity = " + ".join(selected_activities)
        category_color = "#8b5cf6"

    duration_label = st.radio("Duration", list(DURATIONS.keys()), horizontal=True)
    minutes = DURATIONS[duration_label]

    music_app = st.selectbox(
        "🎵 Music App",
        list(music_apps.keys())
    )

    custom_music_link = st.text_input(
        "Optional playlist/song link",
        placeholder="Paste Spotify, YouTube, Suno, or Apple Music link"
    )

    music_link = custom_music_link.strip() or music_apps[music_app]

    if music_app != "None" or custom_music_link.strip():
        st.info(f"🎧 Music ready: {music_app}")

        st.markdown(
            f"[Open Music]({music_link})"
        )

    st.markdown(
        f"""
        <div style="
            padding: 1rem;
            border-radius: 16px;
            background: {category_color}22;
            border-left: 6px solid {category_color};
            margin-top: 1rem;
            margin-bottom: 1rem;
        ">
            <h4 style="margin:0; color:#111827;">
                Ready: {activity} for {minutes} minutes
            </h4>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if st.button("▶ Start Practice", width="stretch"):

        total_seconds = minutes * 60
        if multi_mode and len(selected_activities) > 0:
            split_seconds = total_seconds // len(selected_activities)
        else:
            split_seconds = total_seconds

        st.markdown("---")

        focus_card = st.empty()
        progress = st.progress(0)
        timer_text = st.empty()
        focus_message = st.empty()

        for remaining in range(total_seconds, -1, -1):
            elapsed = total_seconds - remaining
            pct = elapsed / total_seconds

            mins_left = remaining // 60
            secs_left = remaining % 60

            if multi_mode and len(selected_activities) > 0:
                current_index = min(
                    elapsed // split_seconds,
                    len(selected_activities) - 1
                )
                current_activity = selected_activities[current_index]
            else:
                current_activity = activity

            focus_card.markdown(
                f"""
                <div style="
                    padding: 2rem;
                    border-radius: 28px;
                    background: linear-gradient(135deg, {category_color}, #8b5cf6);
                    color: white;
                    text-align: center;
                    margin-bottom: 1rem;
                    box-shadow: 0 14px 35px rgba(0,0,0,0.12);
                ">
                    <h2 style="color:white; margin-bottom:0.5rem;">{current_activity}</h2>
                    <p style="color:white; opacity:0.9; margin:0;">
                        Stay present. This session is being logged.
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )

            timer_text.markdown(
                f"""
                <h1 style="
                    text-align:center;
                    font-size:5rem;
                    color:#111827;
                    margin-top:1rem;
                    margin-bottom:1rem;
                ">
                    {mins_left:02d}:{secs_left:02d}
                </h1>
                """,
                unsafe_allow_html=True,
            )

            progress.progress(pct)

            if remaining == total_seconds // 2:
                focus_message.info("🔔 Halfway there — keep flowing 🌊")
                st.toast("🔔 Halfway there")
                play_chime()

            if remaining > 0 and remaining % 300 == 0 and remaining != total_seconds:
                completed_minutes = (total_seconds - remaining) // 60
                chimes = "🔔" * max(1, completed_minutes // 5)
                st.toast(f"{chimes} {completed_minutes} minutes completed")

            time.sleep(1)

        if multi_mode and len(selected_activities) > 0:
            split_minutes = max(1, minutes // len(selected_activities))

            for selected in selected_activities:
                if " — " in selected:
                    split_category, split_activity = selected.split(" — ", 1)
                else:
                    split_category = "🔀 Multi-Activity"
                    split_activity = selected

                save_session(split_category, split_activity, split_minutes)
        else:
            save_session(final_category, activity, minutes)
        
        st.toast("🔔 Session Complete")
        play_chime()
        st.balloons()

        st.markdown(
            f"""
            <div style="
                padding: 1.5rem;
                border-radius: 24px;
                background: white;
                border-left: 8px solid {category_color};
                box-shadow: 0 10px 28px rgba(0,0,0,0.08);
                margin-top: 1.5rem;
            ">
                <h2 style="margin:0; color:#111827;">✅ Session Complete</h2>
                <p style="font-size:1.1rem; color:#374151;">
                    You logged <b>{minutes} minutes</b> of <b>{activity}</b>.
                </p>
                <p style="color:#6b7280; margin-bottom:0;">
                    Showing up counts. This is progress.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        if multi_mode and len(selected_activities) > 0:
            split_minutes = max(1, minutes // len(selected_activities))

            st.subheader("🔀 Session Plan")

            for selected in selected_activities:
                st.markdown(
                    f"""
                    <div style="
                        padding: 0.8rem;
                        border-radius: 14px;
                        background: white;
                        margin-bottom: 0.5rem;
                        box-shadow: 0 4px 12px rgba(0,0,0,0.05);
                    ">
                        🔔 <b>{selected}</b> — {split_minutes} min
                    </div>
                    """,
                    unsafe_allow_html=True,
                    
                )

        st.subheader("🧠 Quick Reflection")

        feeling = st.radio(
            "How did this session feel?",
            ["😄 Good", "😌 Calm", "😤 Hard", "🔥 Energized", "😴 Tired"],
            horizontal=True,
        )

        reflection_note = st.text_area(
            "Optional note",
            placeholder="What did you notice? What felt better today?",
        )

        if st.button("Save Reflection", width="stretch"):
            st.success("Reflection saved for now ✨")

with tab_quick_log:
    st.subheader("➕ Quick Log")

    q_col1, q_col2 = st.columns(2)

    with q_col1:
        quick_category = st.selectbox(
            "Category",
            list(ACTIVITIES.keys()),
            key="quick_category",
        )

    with q_col2:
        if quick_category == "✨ Custom":
            quick_custom_category = st.text_input(
                "Custom category",
                placeholder="Example: Language Learning",
                key="quick_custom_category",
            )
            quick_custom_activity = st.text_input(
                "Custom activity",
                placeholder="Example: Spanish practice",
                key="quick_custom_activity",
            )

            quick_final_category = (
                quick_custom_category.strip()
                if quick_custom_category.strip()
                else "✨ Custom"
            )
            quick_activity = (
                quick_custom_activity.strip()
                if quick_custom_activity.strip()
                else "Custom"
            )
        else:
            quick_final_category = quick_category
            quick_activity = st.selectbox(
                "Activity",
                ACTIVITIES[quick_category],
                key="quick_activity",
            )

    quick_minutes = st.number_input(
        "Minutes completed",
        min_value=1,
        max_value=300,
        value=10,
        step=5,
    )

    if st.button("✅ Save Quick Log", width="stretch"):
        save_session(quick_final_category, quick_activity, int(quick_minutes))
        st.success(f"Logged {quick_minutes} min of {quick_activity}.")
        st.rerun()

with tab_progress:
    st.subheader("Your progress")

    today_str = datetime.now().strftime("%Y-%m-%d")

    if DATA_PATH.exists():
        today_df = pd.read_csv(DATA_PATH)

        today_sessions = today_df[today_df["date"] == today_str]

        st.subheader("📆 Today's Sessions")

        if len(today_sessions) > 0:
            for _, row in today_sessions.iloc[::-1].iterrows():
                st.markdown(
                    f"""
                    <div style="
                        padding: 1rem;
                        border-radius: 16px;
                        background: white;
                        margin-bottom: 0.75rem;
                        box-shadow: 0 4px 12px rgba(0,0,0,0.05);
                    ">
                        <b>{row['activity']}</b><br>
                        {row['minutes']} minutes
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
        else:
            st.info("No sessions logged today yet.")

    if DATA_PATH.exists():
        df = pd.read_csv(DATA_PATH)

        df["date"] = pd.to_datetime(df["date"]).dt.date

        practice_days = sorted(df["date"].unique())

        current_streak = 0
        longest_streak = 0
        temp_streak = 0

        if practice_days:
            from datetime import date, timedelta

            day_set = set(practice_days)
            today = date.today()

            check_day = today
            while check_day in day_set:
                current_streak += 1
                check_day -= timedelta(days=1)

            previous_day = None
            for day in practice_days:
                if previous_day is None or (day - previous_day).days == 1:
                    temp_streak += 1
                else:
                    temp_streak = 1

                longest_streak = max(longest_streak, temp_streak)
                previous_day = day

        total_minutes = int(df["minutes"].sum())
        sessions = len(df)
        longest_activity = df.groupby("activity")["minutes"].sum().idxmax()

        c1, c2, c3, c4 = st.columns(4)

        c1.metric("Total Minutes", total_minutes)
        c2.metric("Sessions", sessions)
        c3.metric("Current Streak", f"{current_streak} days")
        c4.metric("Longest Streak", f"{longest_streak} days")

        st.subheader("🏆 Awards")

        awards = []

        if total_minutes >= 30:
            awards.append("🌱 First 30 minutes logged")

        if total_minutes >= 100:
            awards.append("🔥 100 total minutes practiced")

        if sessions >= 5:
            awards.append("✨ 5 sessions completed")

        if current_streak >= 3:
            awards.append("🔥 3-day streak")

        if longest_streak >= 7:
            awards.append("🏅 7-day consistency badge")

        if "😌 Recovery" in df["category"].values:
            awards.append("😌 Recovery counts too")

        if awards:
            cols = st.columns(2)
            for i, award in enumerate(awards):
                with cols[i % 2]:
                    st.success(award)
        else:
            st.info("Complete more sessions to unlock awards.")

        st.divider()

        st.subheader("Minutes by Activity")
        activity_summary = df.groupby("activity")["minutes"].sum().sort_values(ascending=False)
        st.bar_chart(activity_summary)

        st.subheader("📅 Daily Consistency")

        daily = df.groupby("date")["minutes"].sum().reset_index()

        daily.columns = ["Date", "Minutes"]

        st.bar_chart(
            daily.set_index("Date")
        )

        st.subheader("🎯 Activity Balance")

        category_summary = (
            df.groupby("category")["minutes"]
            .sum()
            .sort_values(ascending=False)
        )

        st.subheader("📅 Practice Calendar")

        calendar_df = df.groupby("date")["minutes"].sum().reset_index()
        calendar_df["date"] = pd.to_datetime(calendar_df["date"])
        calendar_df["day"] = calendar_df["date"].dt.strftime("%a")
        calendar_df["display"] = calendar_df["date"].dt.strftime("%b %d")

        cols = st.columns(7)

        for i, row in calendar_df.tail(14).iterrows():
            minutes_logged = int(row["minutes"])

            if minutes_logged >= 60:
                bg = "#22c55e"
            elif minutes_logged >= 30:
                bg = "#84cc16"
            elif minutes_logged >= 10:
                bg = "#facc15"
            else:
                bg = "#e5e7eb"

            with cols[i % 7]:
                st.markdown(
                    f"""
                    <div style="
                        padding: 0.8rem;
                        border-radius: 16px;
                        background: {bg};
                        text-align: center;
                        margin-bottom: 0.7rem;
                        color: #111827;
                        font-weight: 600;
                    ">
                        {row["day"]}<br>
                        {row["display"]}<br>
                        {minutes_logged}m
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

        st.bar_chart(category_summary)

        with st.expander("Session log"):
            st.dataframe(df.sort_values("timestamp", ascending=False), width="stretch")
    else:
        st.info("No sessions logged yet. Start your first timer.")