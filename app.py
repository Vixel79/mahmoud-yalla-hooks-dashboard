import streamlit as st

st.set_page_config(page_title="Mahmoud · Yalla Hooks", page_icon="📊", layout="wide", initial_sidebar_state="expanded")

st.markdown("""
<style>
.stApp { background: #f7f8fc; }
[data-testid="stMetric"] { background: white; border: 1px solid #e8eaf1; padding: 16px; border-radius: 14px; }
div[data-testid="stSidebar"] { background: #111827; }
div[data-testid="stSidebar"] * { color: #f9fafb; }
h1,h2,h3 { letter-spacing: -.02em; }
</style>
""", unsafe_allow_html=True)

st.title("Mahmoud · Yalla Hooks")
st.caption("Marketing and advertising analytics · fictional client workspaces")
st.info("Choose a dashboard from the sidebar. Each page loads the sample client drops by default and accepts CSV overrides for ingestion testing.")
col1, col2 = st.columns(2)
with col1:
    st.subheader("Menna · Creative Narrative")
    st.write("Faculty of Arts campaign performance, audience response, and creative fatigue.")
    st.page_link("pages/2_Mahmoud_Yalla_Hooks.py", label="Open Menna dashboard", icon="🎨")
with col2:
    st.subheader("Mahmoud · Yalla Hooks")
    st.write("Short-form creator hooks, retention, paid outcomes, and approval operations.")
    st.page_link("pages/2_Mahmoud_Yalla_Hooks.py", label="Open Mahmoud dashboard", icon="🎬")
st.divider()
st.caption("Use the sidebar to switch dashboards. Upload client CSVs on each page to replace the bundled examples.")
