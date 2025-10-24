"""
Team Skill Inventory - Simple Streamlit app
Save as: app.py
Run: streamlit run app.py
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import os
from typing import Optional

DATA_FILE = "skills.csv"

# ---------- Helper functions ----------
def load_data() -> pd.DataFrame:
    """Load CSV into DataFrame; create file if missing."""
    if not os.path.exists(DATA_FILE):
        df = pd.DataFrame(columns=["member", "skill", "level", "notes"])
        df.to_csv(DATA_FILE, index=False)
        return df
    try:
        return pd.read_csv(DATA_FILE)
    except Exception as e:
        st.error(f"Error loading data: {e}")
        return pd.DataFrame(columns=["member", "skill", "level", "notes"])


def save_data(df: pd.DataFrame) -> None:
    """Save DataFrame to CSV."""
    try:
        df.to_csv(DATA_FILE, index=False)
    except Exception as e:
        st.error(f"Error saving data: {e}")


def add_entry(member: str, skill: str, level: int, notes: str = "") -> None:
    df = load_data()
    new = {"member": member.strip(), "skill": skill.strip(), "level": int(level), "notes": notes.strip()}
    df = pd.concat([df, pd.DataFrame([new])], ignore_index=True)
    save_data(df)


def update_entry(index: int, member: str, skill: str, level: int, notes: str = "") -> None:
    df = load_data()
    if 0 <= index < len(df):
        df.loc[index, ["member", "skill", "level", "notes"]] = [member.strip(), skill.strip(), int(level), notes.strip()]
        save_data(df)
    else:
        st.warning("Selected row index out of range.")


def delete_entry(index: int) -> None:
    df = load_data()
    if 0 <= index < len(df):
        df = df.drop(index).reset_index(drop=True)
        save_data(df)
    else:
        st.warning("Selected row index out of range.")


# ---------- Streamlit app layout ----------
st.set_page_config(page_title="Team Skill Inventory", layout="wide")
st.title("Full Stack Falcons' " \
"Team Skill Inventory")
st.subheader("Knowledge is Power")
st.markdown(
    """The Full Stack Falcons'app enables its members to add their proficiency levels of the various softwares they were introduced to during the ECOWAS training period. Use the left side to add entries and the main area to review them. """
)

# Left sidebar: Add new skill
with st.sidebar.form("add_form", clear_on_submit=True):
    st.header("Add a skill")
    member = st.text_input("Member name", placeholder="e.g., Abomabiik Solomon")
    skill = st.text_input("Skill", placeholder="e.g., HTML, CSS, Javascript, Python, MySQL, AI Automation")
    level = st.slider("Proficiency level (1 = low, 5 = expert)", 1, 5, 3)
    notes = st.text_area("Additional Info (optional)", max_chars=200)
    add_btn = st.form_submit_button("Add skill")

    if add_btn:
        # Basic validation
        if not member.strip() or not skill.strip():
            st.error("Member and skill fields cannot be empty.")
        else:
            try:
                add_entry(member, skill, level, notes)
                st.success(f"Added skill '{skill}' for {member}.")
            except Exception as e:
                st.error(f"Failed to add: {e}")

# Load data
df = load_data()
st.subheader("Our skill records")
st.write(f"Total entries: {len(df)}")

# Filters
col1, col2, col3 = st.columns([2, 2, 1])
with col1:
    search_member = st.text_input("Filter by member", "")
with col2:
    search_skill = st.text_input("Filter by skill", "")
with col3:
    min_level = st.selectbox("Min level", options=[1, 2, 3, 4, 5], index=0)

# Apply filters
filtered = df.copy()
if search_member.strip():
    filtered = filtered[filtered["member"].str.contains(search_member.strip(), case=False, na=False)]
if search_skill.strip():
    filtered = filtered[filtered["skill"].str.contains(search_skill.strip(), case=False, na=False)]
filtered = filtered[filtered["level"].astype(int) >= int(min_level)]

st.dataframe(filtered.reset_index(drop=True))

# Edit / Delete section
st.subheader("Edit or delete an entry")
if len(filtered) == 0:
    st.info("No entries to edit or delete with current filters.")
else:
    # Show a selection by index in the filtered DataFrame
    sel_index = st.number_input("Select row index from the filtered table (0-based)", min_value=0, value=0, step=1)
    # Map selection back to original df index
    try:
        original_index = filtered.reset_index().loc[sel_index, "index"]
    except Exception:
        original_index = None

    if original_index is None or pd.isna(original_index):
        st.warning("Invalid selection index for editing.")
    else:
        row = df.loc[int(original_index)]
        edit_member = st.text_input("Member", value=row["member"], key="edit_member")
        edit_skill = st.text_input("Skill", value=row["skill"], key="edit_skill")
        edit_level = st.slider("Level", 1, 5, int(row["level"]), key="edit_level")
        edit_notes = st.text_area("Notes", value=row.get("notes", ""), key="edit_notes")
        if st.button("Update entry"):
            # Validate before updating
            if not edit_member.strip() or not edit_skill.strip():
                st.error("Member and skill cannot be empty.")
            else:
                try:
                    update_entry(int(original_index), edit_member, edit_skill, edit_level, edit_notes)
                    st.success("Entry updated.")
                except Exception as e:
                    st.error(f"Update failed: {e}")
        if st.button("Delete entry"):
            try:
                delete_entry(int(original_index))
                st.success("Entry deleted.")
            except Exception as e:
                st.error(f"Delete failed: {e}")

# ---------- Visualizations ----------
st.subheader("Visualizations")

if len(df) == 0:
    st.info("Add entries to see charts.")
else:
    viz_col1, viz_col2 = st.columns(2)

    # Chart 1: Skill counts (bar)
    with viz_col1:
        st.markdown("**Skill distribution (counts)**")
        skill_counts = df["skill"].value_counts().reset_index()
        skill_counts.columns = ["skill", "count"]
        fig1 = px.bar(skill_counts, x="skill", y="count", title="How many entries per skill",
                      labels={"skill": "Skill", "count": "Number of entries"})
        st.plotly_chart(fig1, use_container_width=True)

    # Chart 2: Proficiency breakdown (pie)
    with viz_col2:
        st.markdown("**Proficiency levels (pie)**")
        level_counts = df["level"].value_counts().reset_index()
        level_counts.columns = ["level", "count"]
        level_counts = level_counts.sort_values("level")
        fig2 = px.pie(level_counts, values="count", names="level", title="Proficiency levels (1-5)")
        st.plotly_chart(fig2, use_container_width=True)

# Export
st.markdown("---")
st.markdown("**Export / Backup**")
if st.button("Download CSV backup"):
    try:
        st.download_button("Download CSV", data=df.to_csv(index=False).encode('utf-8'),
                           file_name="skills_backup.csv", mime="text/csv")
    except Exception as e:
        st.error(f"Failed to prepare download: {e}")

st.markdown("App by Full Stack FAlcons(Group 7). All rights reserved. ECOWAS Tech Training Copyrights 2025 © ")