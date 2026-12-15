"""
Exploration mission: a guided path through the app with XP, ranks and badges.

Progress lives in st.session_state. When the app runs on the GitHub Pages demo (stlite), XP and badges
are also sent to the shared "Arcade" progress bar of the page through a tiny same-origin iframe;
anywhere else that call is a silent no-op.
"""
import json
import time

import streamlit as st
import streamlit.components.v1 as components

from .icons import Icons

# key, Material icon, title, where to find it (page, tab hint), xp
STEPS = [
    ("seismic", ":material/earthquake:", "Read a seismic survey", "Multimodal Analysis", "Seismic Data tab", 40),
    ("geophysics", ":material/sensors:", "Process magnetic & gravity maps", "Multimodal Analysis", "Geophysical Data tab", 30),
    ("satellite", ":material/satellite_alt:", "Scan satellite imagery", "Multimodal Analysis", "Satellite Images tab", 30),
    ("text", ":material/article:", "Mine a geological report", "Multimodal Analysis", "Text Analysis tab", 30),
    ("fusion", ":material/merge:", "Fuse all the data", "Multimodal Analysis", "Multimodal Fusion tab", 40),
    ("model3d", ":material/deployed_code:", "Build the 3D subsurface model", "3D Modeling", "", 50),
    ("drilling", ":material/construction:", "Plan the drilling campaign", "Drilling Optimization", "", 60),
    ("report", ":material/assignment:", "Present the final report", "Reports", "", 40),
]
RANKS = [(0, "Intern geologist"), (90, "Field geologist"), (200, "Senior geologist"), (320, "Chief geologist")]
BADGE_FOR = {"model3d": "geo-3d", "drilling": "geo-drill"}

SAMPLE_REPORT = """Field report — Northern Ridge prospect, block NR-7.

Mapping along the eastern flank shows a NE-trending normal fault cutting Jurassic sandstone and a
granodiorite intrusion. Strong sericite and silica alteration is visible within 200 m of the contact,
with disseminated pyrite (2-3%) and quartz–calcite veinlets. Gossan outcrops suggest oxidised sulphides
near surface. Iron-oxide staining matches the satellite anomaly. Recommend IP and magnetic surveys
followed by 3 diamond drill holes targeting the fault–intrusion intersection at 150-400 m depth."""


def _state():
    return st.session_state.setdefault("mission", {"done": [], "xp": 0})


def rank(xp):
    name = RANKS[0][1]
    for need, label in RANKS:
        if xp >= need:
            name = label
    nxt = next((need for need, _ in RANKS if need > xp), None)
    return name, nxt


def _bridge(xp, why, badges):
    """Forward XP and badges to the page's Arcade kit (GitHub Pages demo only)."""
    payload = json.dumps({"xp": xp, "why": why, "badges": badges, "t": time.time()})
    components.html(
        f"""<script>
        try {{
          const p = {payload}, A = window.parent && window.parent.Arcade;
          if (A) {{ p.badges.forEach(b => A.badge(b)); A.xp(p.xp, p.why); }}
        }} catch (e) {{}}
        </script>""",
        height=0,
    )


def complete(key):
    """Mark a mission step as done (once) and celebrate it."""
    s = _state()
    if key in s["done"]:
        return
    step = next(x for x in STEPS if x[0] == key)
    s["done"].append(key)
    s["xp"] += step[5]
    badges = []
    if len(s["done"]) == 1:
        badges.append("geo-first")
    if key in BADGE_FOR:
        badges.append(BADGE_FOR[key])
    st.toast(f"**+{step[5]} XP** · {step[2]}", icon=step[1])
    if len(s["done"]) == len(STEPS):
        badges.append("geo-mission")
        st.balloons()
        st.toast("**Mission complete!** You are now Chief geologist.", icon=":material/military_tech:")
    _bridge(step[5], step[2], badges)


def go_to(page):
    st.session_state["page"] = page


def sidebar(box=None):
    """Mission checklist (in the sidebar by default). Each step is a shortcut to the page where it happens.
    Pass a container created early in the run and call this last, so steps finished during this run show up."""
    box = box or st.sidebar
    s = _state()
    done, total = len(s["done"]), len(STEPS)
    name, nxt = rank(s["xp"])
    box.markdown(
        f"""<div class="mission-card">
          <div class="mission-top"><span style="display:inline-flex;align-items:center;gap:8px">{Icons.html("compass", 18)}Exploration mission</span><b>{done}/{total}</b></div>
          <div class="mission-bar"><i style="width:{done / total * 100:.0f}%"></i></div>
          <div class="mission-rank">{name} · <b>{s["xp"]} XP</b>{f" · {nxt - s['xp']} XP to next rank" if nxt else ""}</div>
        </div>""",
        unsafe_allow_html=True,
    )
    next_step = next((x for x in STEPS if x[0] not in s["done"]), None)
    for key, emoji, title, page, hint, xp in STEPS:
        is_done = key in s["done"]
        label = f"{':material/check_circle:' if is_done else emoji} {title}"
        help_text = f"{page}{' → ' + hint if hint else ''} · +{xp} XP"
        box.button(label, key=f"m_{key}", help=help_text, on_click=go_to, args=(page,), use_container_width=True,
                          type="primary" if next_step and key == next_step[0] else "secondary")
    if next_step:
        box.caption(f"Next: **{next_step[2]}** in *{next_step[3]}{' → ' + next_step[4] if next_step[4] else ''}*.")
    else:
        box.success("Mission complete!", icon=":material/military_tech:")


MISSION_CSS = """
<style>
.mission-card { background: linear-gradient(135deg,#1e3a8a 0%,#6d28d9 100%); color:#fff; border-radius:14px; padding:14px 16px; margin:4px 0 12px; box-shadow:0 8px 24px rgba(30,58,138,.25); }
.mission-top { display:flex; justify-content:space-between; font-weight:700; font-size:15px; }
.mission-bar { height:8px; background:rgba(255,255,255,.25); border-radius:99px; overflow:hidden; margin:10px 0 8px; }
.mission-bar i { display:block; height:100%; background:linear-gradient(90deg,#34d399,#fbbf24); border-radius:99px; transition:width .6s; }
.mission-rank { font-size:13px; opacity:.95; }
section[data-testid="stSidebar"] .stButton button { justify-content:flex-start; text-align:left; border-radius:10px; font-size:14px; }
.stApp [data-testid="stMetric"] { background:rgba(127,127,127,.06); border:1px solid rgba(127,127,127,.15); border-radius:12px; padding:10px 14px; }
.stApp [data-testid="stPlotlyChart"] { border-radius:12px; overflow:hidden; }
.stButton button[kind="primary"] { border-radius:10px; }
.quest { border:1px solid rgba(127,127,127,.2); border-radius:14px; padding:16px 18px; background:linear-gradient(180deg,rgba(99,102,241,.08),transparent); }
.quest h4 { margin:0 0 6px; }
.quest ol { margin:6px 0 0 18px; padding:0; }
</style>
"""
