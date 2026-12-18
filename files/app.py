import base64
import html
from pathlib import Path

import streamlit as st

BASE = Path(__file__).parent

# ============================================================
#  ✏️ แก้ไขข้อมูลของคุณตรงนี้ส่วนเดียว แล้วเว็บจะอัปเดตเอง
# ============================================================
PROFILE = {
    "name": "ณัฐพล เยาวลักษณ์",
    "title": "Computer Engineering Graduate · สนใจตำแหน่ง Technical Support Engineer",
    "tagline": "จบวิศวกรรมคอมพิวเตอร์ มหาวิทยาลัยนครพนม ชอบทำงานลุยๆ ออกนอกสถานที่ มีความรับผิดชอบ พร้อมรับความรู้ใหม่ๆ ตลอดเวลา",
    "photo": "me.jpg",  # ชื่อไฟล์รูป (วางไว้ข้าง app.py) หรือ URL — เว้นว่างได้
    "about": (
        "จบจากคณะวิศวกรรมศาสตร์ สาขาวิศวกรรมคอมพิวเตอร์ มหาวิทยาลัยนครพนม "
        "สนใจสมัครงานในตำแหน่ง Technical Support Engineer "
        "ชอบทำงานลุยๆ ออกนอกสถานที่ มีความรับผิดชอบ พร้อมรับความรู้ใหม่ๆ ตลอดเวลา"
    ),
    "about_photo": "",  # รูปประกอบส่วนเกี่ยวกับฉัน (เว้นว่างได้)
    "resume_url": "",   # ลิงก์เรซูเม่ (เว้นว่างได้)
}

# ใส่เป็นรายการชื่อ = แสดงเป็นป้าย
# ถ้าอยากได้แถบระดับ ให้ใส่เป็นตัวเลข 0-100 เช่น {"Python": 80}
SKILLS = {
    "ซอฟต์แวร์": ["Microsoft Office (พื้นฐาน)", "VS Code", "YOLO", "Cisco Packet Tracer"],
    "ทักษะการทำงาน": [
        "ใช้งานโปรแกรมคอมพิวเตอร์ได้ดี",
        "การสื่อสาร",
        "การทำงานเป็นทีม",
        "ความอดทน",
        "มีวินัย",
    ],
}

PROJECTS = [
    {
        "name": "ระบบตรวจจับ แจ้งเตือนและแสดงผลเรือและคนบนเรือโดยใช้ YOLOv8 และ ByteTrack",
        "description": "ระบบตรวจจับ แจ้งเตือนและแสดงผลเรือและคนบนเรือโดยใช้ YOLOv8 และ ByteTrack นี้ ได้รับการพัฒนาขึ้นเพื่อเพิ่มประสิทธิภาพในการตรวจสอบและเก็บข้อมูลการเดินทางทางน้ำ โดยเน้นการตรวจจับเรือและคนบนเรือ",
        "tags": ["Python", "YOLOv8", "ByteTrack", "Streamlit"],
        "link": "https://github.com/klimz2543/Project2yolo",
        "image": "",  # ชื่อไฟล์รูปตัวอย่างผลงาน เช่น "project1.png"
        "pdf": "project.pdf",
    },
]

# เรียงจากล่าสุดไปเก่าสุด
EXPERIENCE = [
    {
        "role": "Admin O2O",
        "org": "บริษัท ซีพี แอ็กซ์ตร้า จำกัด (มหาชน)",
        "period": "ก.ค. 2567 – ม.ค. 2568",
        "detail": "ดูแลระบบออเดอร์ออนไลน์ (แอปโลตัส) · แก้ปัญหา order error และ payment issue ให้ผู้ใช้งานผ่านระบบหลังบ้าน · ประสานงานกับลูกค้าและสาขา",
    },
    {
        "role": "นักศึกษาฝึกงาน",
        "org": "บริษัท ไอชิพ เซอร์วิส จำกัด",
        "period": "เม.ย. 2565 – มิ.ย. 2565",
        "detail": "พัฒนาแอปพลิเคชันสำหรับลงชื่อเข้างาน · พัฒนาด้าน Backend ของแอปพลิเคชัน",
    },
    {
        "role": "นักศึกษาฝึกงาน",
        "org": "ร้านประสิทธิแอร์",
        "period": "เม.ย. 2561 – มิ.ย. 2561",
        "detail": "ติดตั้งและซ่อมแซมเครื่องใช้ไฟฟ้าและระบบไฟฟ้าภายในบ้าน",
    },
]

EDUCATION = [
    {
        "role": "ปริญญาตรี สาขาวิศวกรรมคอมพิวเตอร์",
        "org": "มหาวิทยาลัยนครพนม",
        "period": "2568",
        "detail": "",
    },
    {
        "role": "ประกาศนียบัตรวิชาชีพชั้นสูง (ปวส.) สาขาวิชาอิเล็กทรอนิกส์",
        "org": "วิทยาลัยธาตุพนม",
        "period": "2563",
        "detail": "",
    },
    {
        "role": "ระดับมัธยมศึกษา",
        "org": "โรงเรียนอุ่นเหม้าประชาสรรค์",
        "period": "2560",
        "detail": "",
    },
]

CONTACT = {
    "Email": "limxis5555@gmail.com",
    "GitHub": "https://github.com/klimz2543",
    "Facebook": "https://web.facebook.com/natthaphon.yaowalux",
}
# ============================================================
#  ส่วนล่างนี้คือโค้ดแสดงผล ไม่ต้องแก้ก็ได้
# ============================================================

st.set_page_config(page_title=f"{PROFILE['name']} | Portfolio", page_icon="👋", layout="wide")

esc = html.escape


def H(s: str) -> str:
    """ตัดการเยื้องบรรทัดออก กันไม่ให้ markdown มองเป็นโค้ด"""
    return "".join(line.strip() for line in s.splitlines())


def img_src(path: str) -> str:
    if not path:
        return ""
    if path.startswith("http"):
        return path
    f = BASE / path
    if not f.exists():
        return ""
    ext = f.suffix.lower().lstrip(".") or "png"
    ext = "jpeg" if ext == "jpg" else ext
    return f"data:image/{ext};base64,{base64.b64encode(f.read_bytes()).decode()}"


def tags_html(tags):
    return "".join(f"<span class='tag'>{esc(t)}</span>" for t in tags)


# ---------- Style ----------
st.markdown(
    """
<style>
:root {--accent:#7c83ff; --accent2:#22d3ee;}
[data-testid="stMain"] {scroll-behavior:smooth;}
header[data-testid="stHeader"] {display:none;}
.block-container {max-width:1000px; padding-top:5.5rem; padding-bottom:3rem;}

/* Navigation bar */
.navbar {position:fixed; top:0; left:0; right:0; z-index:1000000; height:56px;
  display:flex; align-items:center; justify-content:space-between; padding:0 1.5rem;
  background:rgba(14,17,23,.85); backdrop-filter:blur(10px);
  border-bottom:1px solid rgba(255,255,255,.08);}
.navbar .brand {font-weight:800; color:#fff; font-size:1.05rem; white-space:nowrap;}
.navbar .links {display:flex; gap:1.1rem; overflow-x:auto;}
.navbar .links a {color:rgba(255,255,255,.75); text-decoration:none; font-size:.92rem; white-space:nowrap;}
.navbar .links a:hover {color:var(--accent2);}
.anchor {scroll-margin-top:80px; height:0;}

/* Hero */
.hero {display:flex; align-items:center; justify-content:space-between; gap:2rem; flex-wrap:wrap;
  padding:2.2rem; border-radius:24px; color:#fff;
  background:linear-gradient(135deg,#4f46e5 0%,#7c83ff 50%,#22d3ee 130%);}
.hero h1 {font-size:2.6rem; font-weight:800; line-height:1.1; margin:0 0 .4rem 0; color:#fff;}
.hero .sub {font-size:1.2rem; opacity:.92; margin-bottom:.4rem;}
.hero .tag-line {opacity:.85;}
.avatar {width:190px; height:190px; border-radius:50%; object-fit:cover; object-position:center 15%; flex-shrink:0;
  border:4px solid rgba(255,255,255,.7); background:rgba(255,255,255,.15);
  display:flex; align-items:center; justify-content:center; text-align:center;
  font-size:2.6rem; line-height:1.3;}
.avatar small {display:block; font-size:.75rem; opacity:.85;}

/* Stats bar */
.stats {display:flex; gap:1rem; margin:1.2rem 0 .5rem 0; flex-wrap:wrap;}
.stat {flex:1; min-width:120px; text-align:center; padding:.9rem .5rem; border-radius:16px;
  background:rgba(124,131,255,.12); border:1px solid rgba(124,131,255,.25);}
.stat b {display:block; font-size:1.7rem; color:var(--accent);}
.stat span {font-size:.85rem; opacity:.75;}

/* Section title */
.sec-title {font-size:1.7rem; font-weight:800; margin:2.4rem 0 1rem 0;
  padding-left:.8rem; border-left:6px solid var(--accent);}

/* About */
.about {display:flex; gap:1.5rem; align-items:center; flex-wrap:wrap;}
.about img, .about .ph {width:220px; height:220px; border-radius:20px; object-fit:cover; flex-shrink:0;}
.about p {flex:1; min-width:240px; font-size:1.05rem; line-height:1.7; margin:0;}

/* Placeholders */
.ph {display:flex; flex-direction:column; align-items:center; justify-content:center; gap:.3rem;
  background:repeating-linear-gradient(45deg,rgba(124,131,255,.10),rgba(124,131,255,.10) 12px,rgba(124,131,255,.17) 12px,rgba(124,131,255,.17) 24px);
  border:2px dashed rgba(124,131,255,.5); color:var(--accent); font-size:.9rem;}
.ph big {font-size:2rem;}

/* Skills */
.skill-card {padding:1rem 1.1rem; border-radius:16px; border:1px solid rgba(128,128,128,.25); height:100%;}
.skill-card h4 {margin:0 0 .8rem 0;}
.skill-row {display:flex; justify-content:space-between; font-size:.88rem; margin-top:.6rem;}
.bar {height:8px; border-radius:99px; background:rgba(128,128,128,.25); overflow:hidden; margin-top:.25rem;}
.bar i {display:block; height:100%; border-radius:99px; background:linear-gradient(90deg,var(--accent),var(--accent2));}

/* Projects */
.pimg {width:100%; height:190px; border-radius:12px; object-fit:cover; margin-bottom:.6rem;}
.ptitle {font-weight:700; font-size:1.1rem; margin:.2rem 0 .4rem 0;}
.pdesc {font-size:.93rem; opacity:.85; line-height:1.55;}
.tag {display:inline-block; padding:2px 10px; margin:6px 4px 2px 0; border-radius:999px;
  background:rgba(124,131,255,.18); color:var(--accent); font-size:.78rem;}

/* Timeline */
.timeline {border-left:3px solid rgba(124,131,255,.4); margin-left:.4rem; padding-left:1.3rem;}
.titem {position:relative; margin-bottom:1.3rem;}
.titem::before {content:""; position:absolute; left:-1.78rem; top:.35rem; width:14px; height:14px;
  border-radius:50%; background:var(--accent); border:3px solid rgba(124,131,255,.3);}
.titem .period {font-size:.82rem; color:var(--accent); font-weight:600;}
.titem .role {font-weight:700; font-size:1.05rem;}
.titem .org {opacity:.75; font-size:.92rem;}

/* Contact */
.contact {display:flex; gap:1rem; flex-wrap:wrap;}
.ccard {flex:1; min-width:200px; padding:1rem 1.1rem; border-radius:16px; text-decoration:none !important;
  border:1px solid rgba(128,128,128,.25); color:inherit !important; transition:.2s;}
.ccard:hover {border-color:var(--accent); transform:translateY(-3px);}
.ccard .ic {font-size:1.5rem;}
.ccard b {display:block; margin-top:.2rem;}
.ccard span {font-size:.82rem; opacity:.7; word-break:break-all;}

/* Footer bar */
.footer {margin-top:3rem; padding:1.1rem; text-align:center; border-radius:16px; font-size:.88rem;
  color:#fff; background:linear-gradient(135deg,#4f46e5,#7c83ff 60%,#22d3ee 130%);}
</style>
""",
    unsafe_allow_html=True,
)

# ---------- Navbar ----------
st.markdown(
    H(
        f"""
<div class="navbar">
  <div class="brand">{esc(PROFILE['name'])}</div>
  <div class="links">
    <a href="#home" target="_self">หน้าแรก</a>
    <a href="#about" target="_self">เกี่ยวกับฉัน</a>
    <a href="#skills" target="_self">ทักษะ</a>
    <a href="#projects" target="_self">ผลงาน</a>
    <a href="#experience" target="_self">ประสบการณ์</a>
    <a href="#education" target="_self">การศึกษา</a>
    <a href="#contact" target="_self">ติดต่อ</a>
  </div>
</div>
"""
    ),
    unsafe_allow_html=True,
)

# ---------- Hero ----------
st.markdown("<div id='home' class='anchor'></div>", unsafe_allow_html=True)
photo = img_src(PROFILE["photo"])
avatar = (
    f"<img class='avatar' src='{photo}'>"
    if photo
    else "<div class='avatar'><div>📷<small>ใส่รูปโปรไฟล์<br>ที่ PROFILE['photo']</small></div></div>"
)
st.markdown(
    H(
        f"""
<div class="hero">
  <div>
    <h1>{esc(PROFILE['name'])}</h1>
    <div class="sub">{esc(PROFILE['title'])}</div>
    <div class="tag-line">{esc(PROFILE['tagline'])}</div>
  </div>
  {avatar}
</div>
"""
    ),
    unsafe_allow_html=True,
)
if PROFILE.get("resume_url"):
    st.link_button("📄 ดาวน์โหลดเรซูเม่", PROFILE["resume_url"])

# ---------- Stats bar ----------
n_skills = sum(len(v) for v in SKILLS.values())
st.markdown(
    H(
        f"""
<div class="stats">
  <div class="stat"><b>{len(PROJECTS)}</b><span>ผลงาน</span></div>
  <div class="stat"><b>{n_skills}</b><span>ทักษะ</span></div>
  <div class="stat"><b>{len(EXPERIENCE)}</b><span>ประสบการณ์</span></div>
</div>
"""
    ),
    unsafe_allow_html=True,
)

# ---------- About ----------
st.markdown("<div id='about' class='anchor'></div><div class='sec-title'>เกี่ยวกับฉัน</div>", unsafe_allow_html=True)
about_img = img_src(PROFILE.get("about_photo", ""))
about_pic = (
    f"<img src='{about_img}'>"
    if about_img
    else "<div class='ph'><big>🖼️</big>ใส่รูปประกอบ<br>about_photo</div>"
)
st.markdown(
    H(f"<div class='about'>{about_pic}<p>{esc(PROFILE['about'])}</p></div>"),
    unsafe_allow_html=True,
)

# ---------- Skills ----------
st.markdown("<div id='skills' class='anchor'></div><div class='sec-title'>ทักษะ</div>", unsafe_allow_html=True)
cols = st.columns(len(SKILLS))
for col, (group, items) in zip(cols, SKILLS.items()):
    if isinstance(items, dict):
        rows = "".join(
            f"<div class='skill-row'><span>{esc(name)}</span><span>{int(level)}%</span></div>"
            f"<div class='bar'><i style='width:{max(0, min(100, int(level)))}%'></i></div>"
            for name, level in items.items()
        )
    else:
        rows = tags_html(items)
    col.markdown(
        H(f"<div class='skill-card'><h4>{esc(group)}</h4>{rows}</div>"),
        unsafe_allow_html=True,
    )

# ---------- Projects ----------
st.markdown("<div id='projects' class='anchor'></div><div class='sec-title'>ผลงาน</div>", unsafe_allow_html=True)
for i in range(0, len(PROJECTS), 2):
    row = st.columns(len(PROJECTS[i : i + 2]))
    for col, p in zip(row, PROJECTS[i : i + 2]):
        with col.container(border=True):
            src = img_src(p.get("image", ""))
            pic = (
                f"<img class='pimg' src='{src}'>"
                if src
                else "<div class='pimg ph'><big>🖼️</big>ใส่รูปตัวอย่างผลงาน<br>ที่ \"image\"</div>"
            )
            st.markdown(
                H(
                    f"""
{pic}
<div class="ptitle">{esc(p['name'])}</div>
<div class="pdesc">{esc(p.get('description', ''))}</div>
<div>{tags_html(p.get('tags', []))}</div>
"""
                ),
                unsafe_allow_html=True,
            )
            b1, b2 = st.columns(2)
            if p.get("link"):
                b1.link_button("ดูผลงาน →", p["link"], use_container_width=True)
            if p.get("pdf"):
                pdf_file = BASE / p["pdf"]
                if pdf_file.exists():
                    b2.download_button(
                        "📄 ดาวน์โหลด PDF",
                        data=pdf_file.read_bytes(),
                        file_name=p["pdf"],
                        mime="application/pdf",
                        key=f"pdf_{i}_{p['name']}",
                        use_container_width=True,
                    )
                else:
                    st.caption(f"ไม่พบไฟล์ {p['pdf']}")

# ---------- Experience ----------
st.markdown("<div id='experience' class='anchor'></div><div class='sec-title'>ประสบการณ์</div>", unsafe_allow_html=True)
items = "".join(
    f"<div class='titem'><div class='period'>{esc(e['period'])}</div>"
    f"<div class='role'>{esc(e['role'])}</div><div class='org'>{esc(e['org'])}</div>"
    f"<div>{esc(e['detail'])}</div></div>"
    for e in EXPERIENCE
)
st.markdown(H(f"<div class='timeline'>{items}</div>"), unsafe_allow_html=True)

# ---------- Education ----------
st.markdown("<div id='education' class='anchor'></div><div class='sec-title'>การศึกษา</div>", unsafe_allow_html=True)
edu_items = "".join(
    f"<div class='titem'><div class='period'>{esc(e['period'])}</div>"
    f"<div class='role'>{esc(e['role'])}</div><div class='org'>{esc(e['org'])}</div></div>"
    for e in EDUCATION
)
st.markdown(H(f"<div class='timeline'>{edu_items}</div>"), unsafe_allow_html=True)

# ---------- Contact ----------
st.markdown("<div id='contact' class='anchor'></div><div class='sec-title'>ติดต่อ</div>", unsafe_allow_html=True)
ICONS = {"Email": "✉️", "GitHub": "🐙", "Facebook": "📘", "LinkedIn": "💼", "Line": "💬", "Instagram": "📸"}
cards = ""
for label, value in CONTACT.items():
    href = value if value.startswith("http") else f"mailto:{value}" if "@" in value else "#"
    cards += (
        f"<a class='ccard' href='{esc(href)}' target='_blank'>"
        f"<div class='ic'>{ICONS.get(label, '🔗')}</div><b>{esc(label)}</b><span>{esc(value)}</span></a>"
    )
st.markdown(H(f"<div class='contact'>{cards}</div>"), unsafe_allow_html=True)

# ---------- Footer bar ----------
st.markdown(f"<div class='footer'>© {esc(PROFILE['name'])} · Portfolio</div>", unsafe_allow_html=True)