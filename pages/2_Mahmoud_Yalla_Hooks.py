from pathlib import Path
import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st

ROOT = Path(__file__).resolve().parents[1] / "client_drops" / "mahmoud"
st.set_page_config(page_title="Mahmoud · Yalla Hooks", page_icon="🎬", layout="wide")
st.title("🎬 Mahmoud · Yalla Agency Hooks")
st.caption("Short-form creator performance · organic and paid delivery")

def load(label, name):
    file = st.sidebar.file_uploader(label, type="csv", key=name)
    return pd.read_csv(file) if file else pd.read_csv(ROOT / name)

st.sidebar.header("Client drop overrides")
hooks = load("Raw hooks export", "tiktok_reels_hooks_raw.csv")
paid = load("Paid whitelisting", "paid_whitelisting_sheet.csv")
approval = load("Approval tracker", "approval_tracker.csv")
for frame in (hooks, paid, approval):
    frame.columns = frame.columns.str.strip().str.lower()

for column in ["views_3s", "views", "avg_watch_sec", "video_len_sec", "completion_rate", "saves", "shares", "comments"]:
    hooks[column] = pd.to_numeric(hooks[column], errors="coerce")
if hooks.completion_rate.max() > 1:
    hooks.completion_rate /= 100
hooks["hook_rate"] = hooks.views_3s / hooks.views.replace(0, np.nan)
hooks["watch_pct"] = hooks.avg_watch_sec / hooks.video_len_sec.replace(0, np.nan)

for column in ["spend", "conversions", "revenue", "cpa", "roas"]:
    paid[column] = pd.to_numeric(paid[column].astype(str).str.replace(",", "", regex=False), errors="coerce")
for column in ["brief_sent_date", "shoot_date", "agency_review_date"]:
    approval[column] = pd.to_datetime(approval[column], format="mixed", errors="coerce")
approval["revision_rounds"] = pd.to_numeric(approval.revision_rounds, errors="coerce")

df = hooks.merge(paid, on="asset_id", how="left").merge(approval, on="asset_id", how="left")
df["delivery_type"] = np.where(df.spend.notna(), "Paid whitelisting", "Organic only")
df["status"] = df.status.fillna("No tracker row")
df["turnaround_days"] = (df.agency_review_date - df.brief_sent_date).dt.days
paid_rows = df[df.spend.notna()]
stuck = int((df.status == "Stuck in Client Revision").sum())

metrics = st.columns(5)
metrics[0].metric("3s hook rate", f"{df.views_3s.sum()/df.views.sum():.1%}" if df.views.sum() else "—")
metrics[1].metric("Avg watch time", f"{df.avg_watch_sec.sum()/df.video_len_sec.sum():.1%} of clip" if df.video_len_sec.sum() else "—")
metrics[2].metric("Completion rate", f"{df.completion_rate.mean():.1%}" if df.completion_rate.notna().any() else "—")
metrics[3].metric("Paid ROAS", f"{paid_rows.revenue.sum()/paid_rows.spend.sum():.2f}×" if paid_rows.spend.sum() else "—")
metrics[4].metric("Median turnaround", f"{df.turnaround_days.median():.0f} days" if df.turnaround_days.notna().any() else "—")

st.subheader("Hook & retention leaderboard")
x, y, z = st.columns(3)
formats = ["All"] + sorted(df.format.dropna().unique())
languages = ["All"] + sorted(df.language.dropna().unique())
tones = ["All"] + sorted(df.tone.dropna().unique())
format_filter = x.selectbox("Format", formats)
language_filter = y.selectbox("Language", languages)
tone_filter = z.selectbox("Tone", tones)
view = df.copy()
if format_filter != "All": view = view[view.format == format_filter]
if language_filter != "All": view = view[view.language == language_filter]
if tone_filter != "All": view = view[view.tone == tone_filter]
leader = view.sort_values("hook_rate", ascending=False)[["asset_id", "format", "language", "tone", "views_3s", "views", "hook_rate", "watch_pct", "completion_rate", "delivery_type"]]
st.dataframe(leader.style.format({"hook_rate": "{:.1%}", "watch_pct": "{:.1%}", "completion_rate": "{:.1%}"}), use_container_width=True, hide_index=True)

left, right = st.columns(2)
with left:
    st.subheader("Paid vs. organic")
    comparison = df.groupby("delivery_type", as_index=False).agg(Hook_Rate=("hook_rate", "mean"), Watch_Time=("watch_pct", "mean"))
    comparison_long = comparison.melt(id_vars="delivery_type", var_name="Metric", value_name="Rate")
    st.plotly_chart(px.bar(comparison_long, x="delivery_type", y="Rate", color="Metric", barmode="group", title="Average hook and watch rates"), use_container_width=True)
with right:
    st.subheader("Brief-to-approval pipeline")
    columns = ["asset_id", "brief_sent_date", "shoot_date", "agency_review_date", "revision_rounds", "status", "turnaround_days"]
    styled = df[columns].style.map(
        lambda value: "background-color:#ffe0e0;color:#9b1c1c;font-weight:bold" if value == "Stuck in Client Revision" else "",
        subset=["status"],
    )
    st.dataframe(styled, use_container_width=True, hide_index=True)
    if stuck:
        st.error(f"⚠️ {stuck} asset(s) stuck in client revision")
    else:
        st.success("No assets currently stuck in client revision.")

hook_rate = df.views_3s.sum() / df.views.sum() if df.views.sum() else 0
watch_pct = df.avg_watch_sec.sum() / df.video_len_sec.sum() if df.video_len_sec.sum() else 0
roas = paid_rows.revenue.sum() / paid_rows.spend.sum() if paid_rows.spend.sum() else 0
recap = f"Yalla weekly recap: {len(df)} clips, {hook_rate:.1%} blended 3-second hook rate, {watch_pct:.1%} average watch time as share of clip length, {roas:.2f}× paid ROAS across {len(paid_rows)} assets, and {stuck} clip(s) stuck in revision."
if len(df):
    top = df.sort_values("hook_rate", ascending=False).iloc[0]
    recap += f" Top hook: {top.asset_id} ({top.format}, {top.language}) at {top.hook_rate:.1%}."
st.subheader("Weekly recap")
st.text_area("Copy this recap", recap, height=100)
with st.expander("Normalization notes"):
    st.write("Organic hooks are the base table; paid and approval records left-join by asset_id. Organic-only assets receive a clear label, and missing approval rows are labeled No tracker row. Hook and watch rates are derived from source counts and clip length.")
