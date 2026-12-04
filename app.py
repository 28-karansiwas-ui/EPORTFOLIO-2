
import streamlit as st
from pathlib import Path
import base64

st.set_page_config(page_title="Karan Siwas | Finance Portfolio", page_icon="◈", layout="wide", initial_sidebar_state="collapsed")

ROOT = Path(__file__).parent
ASSETS = ROOT / "assets"
CERTS = ASSETS / "certificates"

# ---------- Styling ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap');
:root { --ink:#17251f; --muted:#78847d; --paper:#f5f5ef; --card:#fffefa; --line:#e4e8df; --green:#315b49; --gold:#b99555; }
html, body, [class*="css"] { font-family:'DM Sans',sans-serif; color:var(--ink); }
.stApp { background:var(--paper); }
.block-container { max-width:1180px; padding-top:1.5rem; padding-bottom:4rem; }
header[data-testid="stHeader"] { background:transparent; }
[data-testid="stToolbar"] { right:1rem; }
section[data-testid="stSidebar"] { background:#edf0e8; }
.hero { position:relative; overflow:hidden; background:#17251f; color:#f7f4e9; border-radius:28px; padding:clamp(28px,5vw,62px); min-height:410px; }
.hero:before { content:""; position:absolute; inset:0; opacity:.13; background-image:linear-gradient(90deg,transparent 49%,#b7c7b5 50%,transparent 51%),linear-gradient(transparent 49%,#b7c7b5 50%,transparent 51%); background-size:54px 54px; mask-image:linear-gradient(90deg,transparent,#000); }
.hero:after { content:"₹  %  01  24  26  8.4"; position:absolute; right:-20px; bottom:8px; font:500 clamp(30px,5vw,64px) 'DM Mono'; letter-spacing:10px; color:#fff; opacity:.045; transform:rotate(-8deg); white-space:nowrap; }
.hero-inner { position:relative; z-index:2; display:grid; grid-template-columns:1.4fr .8fr; gap:35px; align-items:center; }
.eyebrow { color:#c9b17d; font:500 11px 'DM Mono'; letter-spacing:2.5px; text-transform:uppercase; }
.hero h1 { font:800 clamp(42px,7vw,76px)/.98 Manrope; letter-spacing:-3px; margin:18px 0 15px; color:#f7f4e9; }
.hero h1 span { color:#c8b27e; }
.hero p { color:#d1d9d0; line-height:1.75; max-width:630px; font-size:16px; }
.hero img { width:100%; max-width:275px; aspect-ratio:4/5; object-fit:cover; border-radius:20px; border:1px solid #718276; box-shadow:18px 18px 0 #b69a62; justify-self:end; }
.hero-meta { display:flex; flex-wrap:wrap; gap:10px; margin-top:25px; }
.hero-meta span { border:1px solid #64776b; border-radius:99px; padding:8px 12px; color:#e5e9df; font:11px 'DM Mono'; }
.section-kicker { color:var(--gold); font:500 11px 'DM Mono'; letter-spacing:2px; text-transform:uppercase; margin-bottom:7px; }
.section-title { font:700 clamp(27px,4vw,38px) Manrope; letter-spacing:-1.4px; margin:0 0 8px; color:var(--ink); }
.section-sub { color:var(--muted); margin:0 0 25px; line-height:1.65; }
.rule { height:1px; background:var(--line); margin:54px 0 42px; }
.info-card { background:var(--card); border:1px solid var(--line); border-radius:18px; padding:22px; height:100%; }
.info-card h3 { font:700 17px Manrope; margin:0 0 9px; }
.info-card p { color:var(--muted); line-height:1.65; font-size:14px; }
.metric { color:var(--green); font:700 27px Manrope; }
.metric-label { color:var(--muted); font:10px 'DM Mono'; letter-spacing:1px; text-transform:uppercase; }
.tag { display:inline-block; border:1px solid #d9e0d6; background:#f3f6f0; color:#476251; padding:5px 9px; border-radius:99px; font:10px 'DM Mono'; margin:3px 4px 3px 0; }
.project-card { background:var(--card); border:1px solid var(--line); border-radius:20px; padding:23px; height:100%; display:flex; flex-direction:column; }
.project-no { font:11px 'DM Mono'; color:var(--gold); letter-spacing:1.5px; }
.project-card h3 { font:700 20px Manrope; margin:12px 0 8px; }
.project-card p { color:var(--muted); line-height:1.65; font-size:14px; flex:1; }
.project-card .meta { color:#58705f; font:10px 'DM Mono'; text-transform:uppercase; letter-spacing:1px; margin-bottom:8px; }
a.port-link { display:inline-block; text-decoration:none; border:1px solid #b8c6b9; color:#315b49; border-radius:99px; padding:9px 13px; margin:5px 7px 0 0; font-size:12px; font-weight:700; }
a.port-link:hover { background:#315b49; color:#fff; }
.timeline { border-left:1px solid #c8d2c6; margin-left:7px; padding-left:22px; }
.timeline-item { position:relative; margin:0 0 25px; }
.timeline-item:before { content:""; position:absolute; left:-28px; top:6px; width:10px; height:10px; background:#b99555; border-radius:50%; border:3px solid var(--paper); }
.timeline-item h4 { margin:0 0 5px; font:700 16px Manrope; }
.timeline-item p { color:var(--muted); font-size:14px; line-height:1.6; margin:0; }
.cert-grid { display:grid; grid-template-columns:repeat(4,minmax(0,1fr)); gap:13px; }
.cert-grid img { width:100%; height:190px; object-fit:contain; background:#fff; border:1px solid var(--line); border-radius:12px; padding:6px; }
.cert-caption { color:var(--muted); font-size:11px; line-height:1.4; margin-top:5px; }
.footer { background:#17251f; color:#dce4db; border-radius:20px; padding:28px; margin-top:48px; }
.footer a { color:#d7c18f; }
div[data-testid="stDownloadButton"] button, .stLinkButton a { border-radius:99px !important; }
@media(max-width:760px) { .hero-inner {grid-template-columns:1fr;} .hero img {justify-self:start; max-width:190px;} .cert-grid {grid-template-columns:repeat(2,minmax(0,1fr));} }
</style>
""", unsafe_allow_html=True)

def section(kicker, title, subtitle=""):
    st.markdown(f'<div class="section-kicker">{kicker}</div><h2 class="section-title">{title}</h2><p class="section-sub">{subtitle}</p>', unsafe_allow_html=True)

def local_download(label, filename, mime=None):
    p=ASSETS/filename
    if p.exists():
        st.download_button(label, p.read_bytes(), file_name=filename, mime=mime, use_container_width=False)
    else:
        st.caption(f"{filename} is not present in the assets folder.")

def link(label, url):
    st.markdown(f'<a class="port-link" href="{url}" target="_blank" rel="noopener noreferrer">{label} ↗</a>', unsafe_allow_html=True)

# ---------- Hero ----------
photo = ASSETS / "karan_profile.webp"
img64 = base64.b64encode(photo.read_bytes()).decode() if photo.exists() else ""
st.markdown(f"""
<div class="hero"><div class="hero-inner">
<div>
<div class="eyebrow">Portfolio · Finance · PGDM</div>
<h1>Karan<br><span>Siwas.</span></h1>
<p>Curious about the decisions behind the numbers. I’m a PGDM student building my foundation in financial analysis, credit and risk management through academic work, practical projects and continuous learning.</p>
<div class="hero-meta"><span>PGDM · FIIB</span><span>Finance & Risk</span><span>Delhi NCR, India</span></div>
</div>
<img src="data:image/webp;base64,{img64}" alt="Karan Siwas professional portrait"/>
</div></div>
""", unsafe_allow_html=True)

# Navigation
st.markdown("<div style='height:16px'></div>", unsafe_allow_html=True)
nav=st.columns(6)
for c,(txt,anchor) in zip(nav,[("ABOUT","about"),("SKILLS","skills"),("PROJECTS","projects"),("EXPERIENCE","experience"),("CERTIFICATES","certificates"),("BEYOND CLASS","beyond")]):
    with c: st.markdown(f'<a class="port-link" href="#{anchor}">{txt}</a>',unsafe_allow_html=True)

# About
st.markdown('<div id="about"></div>',unsafe_allow_html=True)
st.markdown('<div class="rule"></div>',unsafe_allow_html=True)
section("01 / The person behind the work","A little about me","Creative in how I think. Curious in how I learn. Practical in how I apply.")
a,b=st.columns([1.5,1])
with a:
    st.markdown("""
    <div class="info-card">
    <h3>From scientific thinking to financial thinking</h3>
    <p>I completed a B.Sc. (Hons.) in Chemistry and am currently pursuing a PGDM at FIIB. My academic journey has shaped the way I approach problems: question the result, understand what drives it, and use evidence before reaching a conclusion.</p>
    <p>I’m increasingly drawn to finance because every number reflects a business decision. I’m especially interested in credit analysis, risk management and understanding whether business growth is financially sustainable.</p>
    <span class="tag">Analytical thinking</span><span class="tag">Financial fundamentals</span><span class="tag">Problem solving</span>
    </div>""",unsafe_allow_html=True)
with b:
    st.markdown("""
    <div class="info-card">
    <div class="metric">8.4</div><div class="metric-label">B.Sc. Chemistry · CGPA</div><hr>
    <div class="metric">90.6%</div><div class="metric-label">Class XII</div><hr>
    <div class="metric">89.6%</div><div class="metric-label">Class X</div><hr>
    <div class="metric">80th</div><div class="metric-label">XAT percentile · as listed in portfolio</div>
    </div>""",unsafe_allow_html=True)

# Education and skills
st.markdown('<div id="skills"></div>',unsafe_allow_html=True)
st.markdown('<div class="rule"></div>',unsafe_allow_html=True)
section("02 / Learning foundation","Education & skills","A mix of scientific training, business learning and skills currently in development.")
c1,c2=st.columns(2)
with c1:
    st.markdown("""
    <div class="info-card"><h3>Education</h3>
    <p><b>PGDM · Finance</b><br>Fortune Institute of International Business (FIIB)<br><span class="tag">Current</span></p>
    <p><b>B.Sc. (Hons.) Chemistry</b><br>Manav Rachna University · 2025<br>CGPA: 8.4</p>
    <p><b>Senior Secondary</b><br>St. John's School · 2022 · 90.6%</p>
    <p><b>Secondary</b><br>St. John's School · 2020 · 89.6%</p></div>
    """,unsafe_allow_html=True)
with c2:
    st.markdown("""
    <div class="info-card"><h3>Skills in practice</h3>
    <p><b>Current strengths</b></p><span class="tag">Data interpretation</span><span class="tag">Business problem-solving</span><span class="tag">Financial fundamentals</span><span class="tag">Communication</span><span class="tag">Presentation design</span>
    <p style="margin-top:18px"><b>Work in progress</b></p><span class="tag">Excel & data handling</span><span class="tag">Financial modelling</span><span class="tag">Credit analysis</span><span class="tag">Risk management</span><span class="tag">Financial storytelling</span>
    </div>""",unsafe_allow_html=True)

# Projects
st.markdown('<div id="projects"></div>',unsafe_allow_html=True)
st.markdown('<div class="rule"></div>',unsafe_allow_html=True)
section("03 / Selected work","Projects & analysis","Projects that connect data, business questions and financial decision-making.")
p1,p2=st.columns(2)
with p1:
    st.markdown("""
    <div class="project-card"><div class="project-no">PROJECT 01 · BUSINESS DATA ANALYTICS</div><div class="meta">Jio Telecom · Customer churn</div>
    <h3>Understanding why customers leave</h3>
    <p>Analysed 7,043 customer records using Python and SQL. Cleaned the data, explored churn patterns, compared customer groups and built regression models. The analysis highlighted higher churn among pay-as-you-go customers (42.71%) and customers with shorter tenure.</p>
    <p><b>My contribution:</b> data cleaning, exploratory analysis, visualisations, regression model comparison and SQL queries.</p>
    <div><a class="port-link" href="https://github.com/28-karansiwas-ui/Individual-Assignment--JIO-CHURN" target="_blank">GitHub repository ↗</a><a class="port-link" href="https://colab.research.google.com/drive/1FuR6QRZMRL781Z-DmTbxzyABzJxgvb3V#scrollTo=6afdf25c" target="_blank">Python notebook ↗</a></div></div>
    """,unsafe_allow_html=True)
    local_download("Download project report","Jio_Churn_Analysis_Report.docx")
with p2:
    st.markdown("""
    <div class="project-card"><div class="project-no">PROJECT 02 · PROTOTYPE / WORK IN PROGRESS</div><div class="meta">Bausch + Lomb · SmartGuide</div>
    <h3>A guided eye-care information prototype</h3>
    <p>Created a concept prototype to help users explore lens basics, discover product information, use a prescription companion flow and identify a next step for professional guidance. The prototype includes a chat-style interface and a nearby-store lookup concept.</p>
    <p><b>My contribution:</b> prototype concept, user journey and front-end HTML implementation.</p>
    <div><span class="tag">HTML prototype included in portfolio assets</span></div></div>
    """,unsafe_allow_html=True)
    local_download("Open / download prototype HTML","bausch_lomb_smartguide_prototype.html","text/html")

p3,p4=st.columns(2)
with p3:
    st.markdown("""
    <div class="project-card"><div class="project-no">PROJECT 03 · FINANCIAL STATEMENT ANALYSIS</div><div class="meta">QSR industry · FY22–FY25</div>
    <h3>Beyond the Counter: The financial story of India’s QSRs</h3>
    <p>Compared Jubilant FoodWorks, Westlife Foodworld and Sapphire Foods across profitability, return on equity and debt-to-equity trends. The project focuses on what the financial ratios reveal about operating performance, capital structure and business risk.</p>
    <p><b>My contribution:</b> company comparison, financial ratio interpretation and identifying key risks from multi-year trends.</p>
    <a class="port-link" href="https://drive.google.com/drive/folders/1bMw-slXXAeekZ8bSpBB275j45RE4Dx2M?usp=sharing" target="_blank">QSR report & dashboard folder ↗</a></div>
    """,unsafe_allow_html=True)
with p4:
    st.markdown("""
    <div class="project-card"><div class="project-no">PROJECT 04 · GLOBAL ECONOMICS · GROUP 11</div><div class="meta">RBI · Rupee movement & reserves</div>
    <h3>Is the RBI defending the rupee?</h3>
    <p>Built a dashboard using weekly foreign-exchange reserve and USD/INR data from 3 July to 13 November 2026. The group's conclusion: the RBI appeared to be managing market pressure and smoothing sharp movements rather than defending one fixed exchange-rate level. The decision note also discusses reserve valuation effects and the limits of correlation.</p>
    <p><b>My contribution:</b> dashboard and decision-note work as part of Group 11.</p>
    </div>
    """,unsafe_allow_html=True)
    local_download("Download dashboard workbook","RBI_Rupee_Dashboard_Group11.xlsx")
    local_download("Download decision note","RBI_Rupee_Decision_Note_Group11.docx")

p5=st.columns(1)[0]
with p5:
    st.markdown("""
    <div class="project-card"><div class="project-no">PROJECT 05 · CORPORATE FINANCE</div><div class="meta">Fortis Healthcare · FY22–FY26</div>
    <h3>Five-year financial health analysis</h3>
    <p>Reviewed revenue growth, profitability, liquidity, solvency, operating cash flow and working-capital efficiency. Revenue increased from ₹5,717.6 crore in FY22 to ₹9,127.8 crore in FY26, while EBITDA margin improved from 19.2% to 23.4%. The overall view is strong, with leverage and cash conversion requiring continued monitoring.</p>
    <p><b>My contribution:</b> financial statement analysis, ratio calculations, trend interpretation and recommendations.</p></div>
    """,unsafe_allow_html=True)
    dl1,dl2,dl3=st.columns(3)
    with dl1: local_download("Financial health report","Fortis_Financial_Health_Report.docx")
    with dl2: local_download("5-year workbook","Fortis_5_Year_Analysis_Workbook.xlsx")
    with dl3: local_download("Calculation dashboard","Fortis_Calculation_Dashboard.xlsx")

# Experience
st.markdown('<div id="experience"></div>',unsafe_allow_html=True)
st.markdown('<div class="rule"></div>',unsafe_allow_html=True)
section("04 / Professional experience","Learning through work","A first-hand look at how customer behaviour, communication and performance connect.")
left,right=st.columns([1.25,1])
with left:
    st.markdown("""
    <div class="info-card"><div class="section-kicker">February 2025 – March 2025 · Delhi, India</div>
    <h3>Digital Marketing Intern · Cook n Klean</h3>
    <p>Worked on social media content, online promotion, SEO and audience engagement. Co-led campaigns for Holi and Women’s Day.</p>
    <ul style="color:#78847d;line-height:1.8;font-size:14px">
    <li>Conducted website audits and keyword research, contributing to a 15% increase in organic search visibility within two months.</li>
    <li>Helped build a social media content calendar, contributing to a 10% increase in weekly post engagement.</li>
    </ul>
    <p><b>What I took away:</b> customer understanding, performance thinking, business perspective and clear communication.</p></div>
    """,unsafe_allow_html=True)
with right:
    cert12=CERTS/'certificate_12.jpg'
    if cert12.exists():
        st.image(str(cert12),caption="Cook n Klean · Internship completion certificate",use_container_width=True)
    else:
        st.info("Cook n Klean internship certificate is included in the certificate collage below.")

# Certificates
st.markdown('<div id="certificates"></div>',unsafe_allow_html=True)
st.markdown('<div class="rule"></div>',unsafe_allow_html=True)
section("05 / Continuous learning","Certifications & training","Selected course certificates and participation credentials. Open any image to view it more closely.")
st.markdown("**Featured learning**")
cc1,cc2,cc3=st.columns(3)
with cc1:
    st.markdown('<div class="info-card"><h3>NPTEL · Environmental Economics</h3><p>12-week course · Jan–Apr 2024</p></div>',unsafe_allow_html=True)
with cc2:
    st.markdown('<div class="info-card"><h3>NPTEL · AI in Marketing</h3><p>12-week course · Jan–Apr 2025 · Elite certificate</p></div>',unsafe_allow_html=True)
with cc3:
    st.markdown('<div class="info-card"><h3>UNESCO-MGIEP · SELF</h3><p>Self-directed Emotional Learning for Empathy and Kindness</p></div>',unsafe_allow_html=True)

cert_files=sorted(CERTS.glob("*.jpg"))
# Certificate images are intentionally shown as a collage, including NPTEL, SELF and campus/event certificates.
for start in range(0,len(cert_files),4):
    cols=st.columns(4)
    for col,fp in zip(cols,cert_files[start:start+4]):
        with col:
            st.image(str(fp),use_container_width=True)
            st.caption(fp.stem.replace("_"," ").title())

# Beyond the classroom
st.markdown('<div id="beyond"></div>',unsafe_allow_html=True)
st.markdown('<div class="rule"></div>',unsafe_allow_html=True)
section("06 / Beyond the classroom","Experiences, curiosity & community","The experiences that shape how I work with people, ideas and the world around me.")
l,r=st.columns(2)
with l:
    st.markdown("""
    <div class="info-card"><h3>Leadership & event coordination</h3>
    <p><b>3rd International Conference on Green and Sustainable Chemistry</b><br>Co-hosted and coordinated logistics, speaker scheduling and on-ground support for 100+ delegates.</p>
    <p><b>Flagship Idea Pitching Event · Sustainathon</b><br>Co-organised and hosted the event at Manav Rachna University's annual tech fest, supporting stage flow and student teams pitching sustainable ideas.</p>
    <p><b>Academic & quiz achievements</b><br>O.P. Bhalla Merit Scholarship recipient; 3rd position in the national-level Wisdom Warrior Quiz.</p></div>
    """,unsafe_allow_html=True)
with r:
    st.markdown("""
    <div class="info-card"><h3>Community, creativity & interests</h3>
    <p><b>PVR INOX × Garima Greh</b><br>Participated in a digital training session covering Excel, Canva, AI, LinkedIn, ChatGPT and PowerPoint, followed by a community survey in Naraina.</p>
    <p><b>Creative interests</b><br>Creative writing, photography, music business and management.</p>
    <p><b>Languages</b><br>English (Fluent), Hindi (Native), French (Beginner).</p></div>
    """,unsafe_allow_html=True)

st.markdown("""
<div class="footer">
<div class="eyebrow">Let’s connect</div>
<h2 style="font:700 27px Manrope;color:#f7f4e9;margin:9px 0">Curious. Analytical. Committed to learning.</h2>
<p style="color:#d1d9d0">Open to learning opportunities, finance projects and conversations around credit, risk and business analysis.</p>
<a href="https://www.linkedin.com/in/karan-siwas/" target="_blank">LinkedIn ↗</a> &nbsp; · &nbsp;
<a href="mailto:karansiwas@gmail.com">Email ↗</a>
<p style="font:10px 'DM Mono';color:#92a298;margin-top:22px">KARAN SIWAS · FINANCE PORTFOLIO</p>
</div>
""",unsafe_allow_html=True)
