from pathlib import Path
import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st
ROOT=Path(__file__).resolve().parents[1]/"client_drops"/"mahmoud"
st.set_page_config(page_title="Mahmoud · Yalla Hooks",page_icon="🎬",layout="wide")
st.title("🎬 Mahmoud · Yalla Agency Hooks"); st.caption("Short-form creator performance · organic and paid delivery")
def load(label,name):
 f=st.sidebar.file_uploader(label,type="csv",key=name)
 return pd.read_csv(f) if f else pd.read_csv(ROOT/name)
st.sidebar.header("Client drop overrides")
h=load("Raw hooks export","tiktok_reels_hooks_raw.csv"); p=load("Paid whitelisting","paid_whitelisting_sheet.csv"); a=load("Approval tracker","approval_tracker.csv")
for d in [h,p,a]: d.columns=d.columns.str.strip().str.lower()
for col in ["views_3s","views","avg_watch_sec","video_len_sec","completion_rate","saves","shares","comments"]: h[col]=pd.to_numeric(h[col],errors="coerce")
if h.completion_rate.max()>1: h.completion_rate=h.completion_rate/100
h["hook_rate"]=h.views_3s/h.views.replace(0,np.nan); h["watch_pct"]=h.avg_watch_sec/h.video_len_sec.replace(0,np.nan)
for col in ["spend","conversions","revenue","cpa","roas"]: p[col]=pd.to_numeric(p[col].astype(str).str.replace(",","",regex=False),errors="coerce")
for col in ["brief_sent_date","shoot_date","agency_review_date"]: a[col]=pd.to_datetime(a[col],format="mixed",errors="coerce")
a["revision_rounds"]=pd.to_numeric(a.revision_rounds,errors="coerce")
df=h.merge(p,on="asset_id",how="left").merge(a,on="asset_id",how="left"); df["delivery_type"]=np.where(df.spend.notna(),"Paid whitelisting","Organic only"); df["status"]=df.status.fillna("No tracker row"); df["turnaround_days"]=(df.agency_review_date-df.brief_sent_date).dt.days
paid=df[df.spend.notna()]; c=st.columns(5); c[0].metric("3s hook rate",f"{df.views_3s.sum()/df.views.sum():.1%}" if df.views.sum() else "—"); c[1].metric("Avg watch time",f"{df.avg_watch_sec.sum()/df.video_len_sec.sum():.1%} of clip" if df.video_len_sec.sum() else "—"); c[2].metric("Completion rate",f"{df.completion_rate.mean():.1%}"); c[3].metric("Paid ROAS",f"{paid.revenue.sum()/paid.spend.sum():.2f}×" if paid.spend.sum() else "—"); c[4].metric("Median turnaround",f"{df.turnaround_days.median():.0f} days")
st.subheader("Hook & retention leaderboard"); x,y,z=st.columns(3); formats=["All"]+sorted(df.format.dropna().unique()); langs=["All"]+sorted(df.language.dropna().unique()); tones=["All"]+sorted(df.tone.dropna().unique()); sf=x.selectbox("Format",formats); sl=y.selectbox("Language",langs); stn=z.selectbox("Tone",tones); view=df.copy()
if sf!="All": view=view[view.format==sf]
if sl!="All": view=view[view.language==sl]
if stn!="All": view=view[view.tone==stn]
leader=view.sort_values("hook_rate",ascending=False)[["asset_id","format","language","tone","views_3s","views","hook_rate","watch_pct","completion_rate","delivery_type"]]; st.dataframe(leader.style.format({"hook_rate":"{:.1%}","watch_pct":"{:.1%}","completion_rate":"{:.1%}"}),use_container_width=True,hide_index=True)
l,r=st.columns(2)
with l:
 st.subheader("Paid vs. organic"); comp=df.groupby("delivery_type",as_index=False).agg(Hook_Rate=("hook_rate","mean"),Watch_Time=("watch_pct","mean")); st.plotly_chart(px.bar(comp,x="delivery_type",y=["Hook_Rate","Watch_Time"],barmode="group",title="Average hook and watch rates"),use_container_width=True)
with r:
 st.subheader("Brief-to-approval pipeline"); cols=["asset_id","brief_sent_date","shoot_date","agency_review_date","revision_rounds","status","turnaround_days"]; st.dataframe(df[cols].style.applymap(lambda v:"background-color:#ffe0e0;color:#9b1c1c;font-weight:bold" if v=="Stuck in Client Revision" else "",subset=["status"]),use_container_width=True,hide_index=True); stuck=(df.status=="Stuck in Client Revision").sum()
 if stuck: st.error(f"⚠️ {stuck} asset(s) stuck in client revision")
recap=f"Yalla weekly recap: {len(df)} clips, {df.views_3s.sum()/df.views.sum():.1%} blended 3-second hook rate, {df.avg_watch_sec.sum()/df.video_len_sec.sum():.1%} average watch time as share of clip length, {paid.revenue.sum()/paid.spend.sum():.2f}× paid ROAS across {len(paid)} assets, and {stuck} clip(s) stuck in revision."
if len(df):
 top=df.sort_values("hook_rate",ascending=False).iloc[0]; recap+=f" Top hook: {top.asset_id} ({top.format}, {top.language}) at {top.hook_rate:.1%}."
st.subheader("Weekly recap"); st.text_area("Copy this recap",recap,height=100)
with st.expander("Normalization notes"): st.write("Organic hooks are the base table; paid and approval records left-join by asset_id. Organic-only assets receive a clear label, and missing approval rows are labeled No tracker row. Hook and watch rates are derived from source counts and clip length.")
