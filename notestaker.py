import os
import streamlit as st
from supabase import create_client
from dotenv import load_dotenv

# =====================================
# LOAD ENV
# =====================================

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

if not SUPABASE_URL or not SUPABASE_KEY:
    st.error("SUPABASE_URL or SUPABASE_KEY missing in .env")
    st.stop()

# =====================================
# SUPABASE CLIENT
# =====================================

supabase = create_client(
    SUPABASE_URL,
    SUPABASE_KEY
)

# =====================================
# FUNCTIONS
# =====================================

def add_note(title, content):

    return (
        supabase
        .table("notes")
        .insert(
            {
                "title": title,
                "content": content
            }
        )
        .execute()
    )


def get_notes():

    response = (
        supabase
        .table("notes")
        .select("*")
        .order("id", desc=True)
        .execute()
    )

    return response.data


def update_note(note_id, title, content):

    return (
        supabase
        .table("notes")
        .update(
            {
                "title": title,
                "content": content
            }
        )
        .eq("id", note_id)
        .execute()
    )


def delete_note(note_id):

    return (
        supabase
        .table("notes")
        .delete()
        .eq("id", note_id)
        .execute()
    )

# =====================================
# PAGE CONFIG
# =====================================

st.set_page_config(
    page_title="Supabase Notes",
    page_icon="📝",
    layout="wide"
)

# =====================================
# CSS
# =====================================

st.markdown("""
<style>

.main {
    padding-top: 1rem;
}

div[data-baseweb="input"] input {
    font-size:16px;
}

textarea {
    font-size:16px;
}

</style>
""", unsafe_allow_html=True)

# =====================================
# HEADER
# =====================================

st.title("📝 Notes Manager")
st.caption("Supabase CRUD Notes Application")

# =====================================
# CONNECTION TEST
# =====================================

try:

    test = (
        supabase
        .table("notes")
        .select("id")
        .limit(1)
        .execute()
    )

    st.success("Connected to Supabase")

except Exception as e:

    st.error(f"Supabase Connection Error: {e}")
    st.stop()

# =====================================
# CREATE NOTE
# =====================================

st.subheader("➕ Create Note")

with st.form("create_form"):

    title = st.text_input(
        "Title"
    )

    content = st.text_area(
        "Note Content",
        height=200
    )

    submitted = st.form_submit_button(
        "💾 Save Note"
    )

    if submitted:

        if title.strip() and content.strip():

            try:

                add_note(
                    title,
                    content
                )

                st.success(
                    "Note saved successfully."
                )

                st.rerun()

            except Exception as e:

                st.error(
                    f"Insert Error: {e}"
                )

        else:

            st.warning(
                "Please enter both title and content."
            )

# =====================================
# LOAD NOTES
# =====================================

st.divider()

st.subheader("📚 My Notes")

try:

    notes = get_notes()

except Exception as e:

    st.error(
        f"Fetch Error: {e}"
    )

    notes = []

# =====================================
# STATS
# =====================================

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Total Notes",
        len(notes)
    )

with col2:
    st.metric(
        "Database",
        "Supabase"
    )

# =====================================
# DEBUG VIEW
# =====================================

with st.expander("🔍 Raw Database Data"):

    st.write(notes)

# =====================================
# NOTES DISPLAY
# =====================================

if not notes:

    st.info(
        "No notes found."
    )

for note in notes:

    note_id = note["id"]

    with st.expander(
        f"📌 {note['title']}"
    ):

        st.write(
            note["content"]
        )

        st.caption(
            f"Created: {note['created_at']}"
        )

        st.markdown("---")

        edit_title = st.text_input(
            "Edit Title",
            value=note["title"],
            key=f"title_{note_id}"
        )

        edit_content = st.text_area(
            "Edit Content",
            value=note["content"],
            key=f"content_{note_id}"
        )

        col1, col2 = st.columns(2)

        with col1:

            if st.button(
                "💾 Update",
                key=f"update_{note_id}"
            ):

                try:

                    update_note(
                        note_id,
                        edit_title,
                        edit_content
                    )

                    st.success(
                        "Note Updated"
                    )

                    st.rerun()

                except Exception as e:

                    st.error(
                        f"Update Error: {e}"
                    )

        with col2:

            if st.button(
                "🗑 Delete",
                key=f"delete_{note_id}"
            ):

                try:

                    delete_note(
                        note_id
                    )

                    st.success(
                        "Note Deleted"
                    )

                    st.rerun()

                except Exception as e:

                    st.error(
                        f"Delete Error: {e}"
                    )

# =====================================
# SIDEBAR
# =====================================

with st.sidebar:

    st.header("Supabase Notes")

    st.write(
        f"Total Notes: {len(notes)}"
    )

    st.markdown("---")

    st.markdown("""
### Features

✅ Create Notes

✅ View Notes

✅ Update Notes

✅ Delete Notes

✅ Cloud Storage

✅ Supabase Backend

✅ Persistent Data

✅ Debug Viewer
""")