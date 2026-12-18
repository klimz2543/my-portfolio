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
    "name_en": "NATTHAPHON YAOWALAK",
    "title": "Computer Engineering",
    "tagline": "มีความรับผิดชอบ พร้อมรับความรู้ใหม่ๆ ตลอดเวลา",
    "photo": "me.jpg",  # ชื่อไฟล์รูป (วางไว้ข้าง app.py) หรือ URL — เว้นว่างได้
    "about": (
        "เกิดวันที่ 9 พฤษภาคม 2543\n"
        "อายุ 26 ปี\n"
        "บ้านเลขที่ 10/9 หมู่ 3 แขวงโคกแผด เขตหนองจอก กรุงเทพมหานคร"
    ),
    "about_photo": "image10.jpg",  # รูปประกอบส่วนเกี่ยวกับฉัน (เว้นว่างได้)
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
        "images": ["image1.png", "image2.png", "image3.png"],  # ชื่อไฟล์รูปได้สูงสุด 3 รูป เช่น ["p1.png", "p2.png", "p3.png"]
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

# รูปกิจกรรมและจิตอาสา: "group" ใช้จัดหมวด, "image" คือชื่อไฟล์รูปที่วางข้าง app.py
# ต้องการเพิ่มรูป ให้คัดลอกบล็อก {...} ต่อท้ายได้เลย
ACTIVITIES = [
    {"group": "กิจกรรม", "title": "TESA TOPGUN RALLY ", "caption": "ครั้งที่ 15", "image": "image4.jpg"},
    {"group": "กิจกรรม", "title": "TESA TOPGUN RALLY", "caption": "ครั้งที่ 15", "image": "image5.jpg"},
    {"group": "กิจกรรม", "title": "TESA TOPGUN RALLY", "caption": "ครั้งที่ 15", "image": "image6.jpg"},
    {"group": "จิตอาสา", "title": "ช่วยเหลือผู้ประสบภัยน้ำท่วม", "caption": "จังหวัดอยุธยา", "image": "image9.jpg"},
    {"group": "จิตอาสา", "title": "ช่วยเหลือผู้ประสบภัยน้ำท่วม", "caption": "จังหวัดอยุธยา", "image": "image8.jpg"},
    {"group": "จิตอาสา", "title": "ช่วยเหลือผู้ประสบภัยน้ำท่วม", "caption": "จังหวัดอยุธยา", "image": "image7.jpg"},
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


def pill(anchor, text):
    return f"<div id='{anchor}' class='anchor'></div><div class='pill on-dark'>{esc(text)}</div>"


# ---------- Style (โทนเดียวกับเรซูเม่: เขียวหม่น / น้ำตาลอ่อน / ครีม) ----------
st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Prompt:wght@400;500;600;700;800&display=swap');
:root {--dark:#3d5055; --tan:#cdbba1; --cream:#ebe3d7; --ink:#2f3e41;}
html, body, [data-testid="stApp"], .block-container * {font-family:'Prompt',sans-serif;}
[data-testid="stApp"] {background:var(--tan);}
[data-testid="stMain"] {scroll-behavior:smooth;}
header[data-testid="stHeader"] {display:none;}
.block-container, [data-testid="stMainBlockContainer"] {
  max-width:1000px !important; background:#fff; color:var(--ink);
  border-radius:40px; border:10px solid #efeae2;
  margin:5.2rem auto 2rem auto; padding:2rem 2rem 2.5rem 2rem !important;}
.block-container :is(p,span,li,div,h1,h2,h3,h4,label,small) {color:inherit;}
.on-dark, .on-dark * {color:#fff !important;}
.anchor {scroll-margin-top:84px; height:0;}

/* Navigation bar */
.navbar {position:fixed; top:0; left:0; right:0; z-index:1000000; height:58px; padding:0 1.5rem;
  display:flex; align-items:center; justify-content:space-between;
  background:rgba(61,80,85,.96); backdrop-filter:blur(8px); box-shadow:0 2px 14px rgba(0,0,0,.18);}
.navbar .brand {font-weight:800; font-size:1.05rem; white-space:nowrap; color:#fff !important;}
.navbar .links {display:flex; gap:.3rem; overflow-x:auto;}
.navbar .links a {color:var(--cream) !important; text-decoration:none; font-size:.9rem; white-space:nowrap;
  padding:.35rem .8rem; border-radius:999px; transition:.2s;}
.navbar .links a:hover {background:var(--tan); color:var(--dark) !important;}

/* Hero */
.hero {display:grid; grid-template-columns:280px 1fr; gap:1.2rem; align-items:stretch;}
.hero-photo {background:var(--dark); border-radius:44px 44px 44px 44px; padding:1.6rem 1rem;
  display:flex; align-items:center; justify-content:center;}
.avatar {width:220px; height:220px; border-radius:50%; object-fit:cover; object-position:center 15%;
  border:6px solid var(--cream); background:rgba(255,255,255,.12);
  display:flex; align-items:center; justify-content:center; text-align:center; font-size:2.4rem; line-height:1.3;}
.avatar small {display:block; font-size:.75rem; opacity:.85;}
.hero-info {display:flex; flex-direction:column; gap:.9rem; justify-content:center;}
.name-pill {background:var(--dark); border-radius:30px; padding:1.1rem 1.5rem; text-align:center;
  font-size:2.3rem; font-weight:800; line-height:1.15;}
.name-en {text-align:center; font-weight:800; font-size:1.35rem; letter-spacing:.1em; color:var(--dark) !important;}
.role-card {background:var(--cream); border-radius:30px; padding:1.2rem 1.5rem; text-align:center;}
.role-card b {font-size:1.1rem; color:var(--dark) !important;}
.role-card p {margin:.5rem 0 0 0; opacity:.85; line-height:1.6;}

/* Section pill header */
.pill {background:var(--dark); border-radius:999px; text-align:center; font-weight:700; font-size:1.2rem;
  padding:.7rem 1rem; margin:2.4rem 0 1.1rem 0;}

/* Panels */
.panel {background:var(--cream); border-radius:30px; padding:1.3rem 1.5rem;}
.panel.dark {background:var(--dark);}
.about {display:flex; gap:1.5rem; align-items:center; flex-wrap:wrap;}
.about img, .about .ph {width:200px; height:200px; border-radius:24px; object-fit:cover; flex-shrink:0;}
.about p {flex:1; min-width:240px; font-size:1.05rem; line-height:1.8; margin:0;}

/* Placeholder รูป */
.ph {display:flex; flex-direction:column; align-items:center; justify-content:center; gap:.3rem; text-align:center;
  background:repeating-linear-gradient(45deg,rgba(205,187,161,.35),rgba(205,187,161,.35) 12px,rgba(205,187,161,.55) 12px,rgba(205,187,161,.55) 24px);
  border:2px dashed var(--dark); color:var(--dark) !important; font-size:.9rem;}
.ph * {color:var(--dark) !important;}
.ph big {font-size:2rem;}

/* Skills */
.skill-card {background:var(--cream); border-radius:26px; padding:1.1rem 1.3rem; height:100%;}
.skill-card h4 {margin:0 0 .6rem 0; color:var(--dark) !important; font-weight:700;}
.skill-row {display:flex; justify-content:space-between; font-size:.88rem; margin-top:.6rem;}
.bar {height:9px; border-radius:99px; background:rgba(61,80,85,.18); overflow:hidden; margin-top:.25rem;}
.bar i {display:block; height:100%; border-radius:99px; background:var(--dark);}
.tag {display:inline-block; padding:4px 13px; margin:4px 4px 2px 0; border-radius:999px;
  background:var(--dark); color:#fff !important; font-size:.8rem;}

/* Projects */
.block-container [data-testid="stVerticalBlockBorderWrapper"] {background:var(--cream); border:none !important; border-radius:28px; padding:.7rem;}
.pgrid {display:grid; grid-template-columns:repeat(3, 1fr); gap:.6rem; margin-bottom:.8rem;}
.pgrid > * {width:100%; height:200px; min-height:0; border-radius:16px; object-fit:cover; display:block;}
.pgrid .ph {display:flex; font-size:.8rem;}
.pgrid .ph big {font-size:1.6rem;}
.ptitle {font-weight:700; font-size:1.1rem; margin:.2rem 0 .4rem 0; color:var(--dark) !important;}
.pdesc {font-size:.93rem; opacity:.9; line-height:1.65; margin-bottom:.4rem;}
.ptags {margin:.5rem 0 1.2rem 0;}

/* ปุ่ม Streamlit */
.block-container [data-testid^="stBase"] {background:var(--dark) !important; border:none !important; border-radius:999px !important;}
.block-container [data-testid^="stBase"], .block-container [data-testid^="stBase"] * {color:#fff !important;}
.block-container [data-testid^="stBase"]:hover {filter:brightness(1.25);}

/* Timeline (ประสบการณ์ / การศึกษา) */
.rows {background:var(--cream); border-radius:30px; padding:.4rem 1.5rem;}
.ritem {display:grid; grid-template-columns:140px 1fr; gap:1rem; padding:1.1rem 0; border-bottom:1px solid rgba(61,80,85,.35);}
.ritem:last-child {border-bottom:none;}
.ritem .period {font-weight:700; color:var(--dark) !important;}
.ritem .role {font-weight:700; font-size:1.05rem;}
.ritem .org {opacity:.8; font-size:.93rem; margin-bottom:.25rem;}
.ritem .detail {font-size:.92rem; line-height:1.65;}

/* Gallery กิจกรรม / จิตอาสา */
.gtag {display:inline-block; background:var(--tan); color:var(--dark) !important; font-weight:700;
  padding:.3rem 1.1rem; border-radius:999px; margin:.9rem 0 .7rem 0;}
.gallery {display:grid; grid-template-columns:repeat(auto-fill,minmax(210px,1fr)); gap:1rem;}
.gitem {background:var(--cream); border-radius:24px; padding:.6rem .6rem .9rem .6rem;}
.gimg {width:100%; height:170px; border-radius:18px; object-fit:cover; display:block; margin-bottom:.6rem;}
.gtitle {font-weight:700; padding:0 .4rem; color:var(--dark) !important;}
.gcap {font-size:.84rem; opacity:.8; padding:.1rem .4rem 0 .4rem;}

/* Contact */
.contact {display:flex; gap:1rem; flex-wrap:wrap;}
.ccard {flex:1; min-width:210px; padding:1.1rem 1.3rem; border-radius:26px; background:var(--dark);
  text-decoration:none !important; transition:.2s;}
.ccard:hover {transform:translateY(-4px); background:#2f4144;}
.ccard .ic {font-size:1.6rem;}
.ccard b {display:block; margin-top:.2rem;}
.ccard span {font-size:.82rem; opacity:.8; word-break:break-all;}

/* Footer */
.footer {margin-top:2.6rem; padding:.9rem; text-align:center; border-radius:999px; background:var(--dark); font-size:.88rem;}

@media (max-width:700px) {
  .hero {grid-template-columns:1fr;}
  .name-pill {font-size:1.7rem;}
  .ritem {grid-template-columns:1fr; gap:.2rem;}
  .pgrid > * {height:110px;}
  .navbar .brand {display:none;}
}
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
    <a href="#activities" target="_self">กิจกรรม</a>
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
  <div class="hero-photo on-dark">{avatar}</div>
  <div class="hero-info">
    <div class="name-pill on-dark">{esc(PROFILE['name'])}</div>
    <div class="name-en">{esc(PROFILE.get('name_en', ''))}</div>
    <div class="role-card"><b>{esc(PROFILE['title'])}</b><p>{esc(PROFILE['tagline'])}</p></div>
  </div>
</div>
"""
    ),
    unsafe_allow_html=True,
)
if PROFILE.get("resume_url"):
    st.link_button("📄 ดาวน์โหลดเรซูเม่", PROFILE["resume_url"])

# ---------- About ----------
st.markdown(pill("about", "เกี่ยวกับฉัน"), unsafe_allow_html=True)
about_img = img_src(PROFILE.get("about_photo", ""))
about_pic = (
    f"<img src='{about_img}'>"
    if about_img
    else "<div class='ph'><big>🖼️</big>ใส่รูปประกอบ<br>about_photo</div>"
)
st.markdown(
    H(f"<div class='panel dark on-dark about'>{about_pic}<p>{esc(PROFILE['about']).replace(chr(10), '<br>')}</p></div>"),
    unsafe_allow_html=True,
)

# ---------- Skills ----------
st.markdown(pill("skills", "ทักษะและความสามารถ"), unsafe_allow_html=True)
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
st.markdown(pill("projects", "ผลงานทางวิชาการ"), unsafe_allow_html=True)
for i in range(0, len(PROJECTS), 2):
    row = st.columns(len(PROJECTS[i : i + 2]))
    for col, p in zip(row, PROJECTS[i : i + 2]):
        with col.container(border=True):
            imgs = p.get("images") or ([p["image"]] if p.get("image") else [])
            imgs = (list(imgs) + ["", "", ""])[:3]
            cells = ""
            for n, name in enumerate(imgs, 1):
                src = img_src(name)
                cells += (
                    f"<img src='{src}'>"
                    if src
                    else f"<div class='ph'><big>🖼️</big>รูปที่ {n}</div>"
                )
            pic = f"<div class='pgrid'>{cells}</div>"
            st.markdown(
                H(
                    f"""
{pic}
<div class="ptitle">{esc(p['name'])}</div>
<div class="pdesc">{esc(p.get('description', ''))}</div>
<div class="ptags">{tags_html(p.get('tags', []))}</div>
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


def rows_html(entries):
    out = ""
    for e in entries:
        detail = f"<div class='detail'>{esc(e['detail'])}</div>" if e.get("detail") else ""
        out += (
            f"<div class='ritem'><div class='period'>{esc(e['period'])}</div>"
            f"<div><div class='role'>{esc(e['role'])}</div><div class='org'>{esc(e['org'])}</div>{detail}</div></div>"
        )
    return f"<div class='rows'>{out}</div>"


# ---------- Experience ----------
st.markdown(pill("experience", "ประสบการณ์การทำงาน / ฝึกงาน"), unsafe_allow_html=True)
st.markdown(H(rows_html(EXPERIENCE)), unsafe_allow_html=True)

# ---------- Education ----------
st.markdown(pill("education", "ประวัติการศึกษา"), unsafe_allow_html=True)
st.markdown(H(rows_html(EDUCATION)), unsafe_allow_html=True)

# ---------- Activities ----------
st.markdown(pill("activities", "กิจกรรมและจิตอาสา"), unsafe_allow_html=True)
groups = {}
for a in ACTIVITIES:
    groups.setdefault(a.get("group", "กิจกรรม"), []).append(a)
for g, items in groups.items():
    cards = ""
    for a in items:
        src = img_src(a.get("image", ""))
        pic = (
            f"<img class='gimg' src='{src}'>"
            if src
            else "<div class='gimg ph'><big>🖼️</big>ใส่รูปที่ \"image\"</div>"
        )
        cap = f"<div class='gcap'>{esc(a['caption'])}</div>" if a.get("caption") else ""
        cards += f"<div class='gitem'>{pic}<div class='gtitle'>{esc(a['title'])}</div>{cap}</div>"
    st.markdown(H(f"<div class='gtag'>{esc(g)}</div><div class='gallery'>{cards}</div>"), unsafe_allow_html=True)

# ---------- Contact ----------
st.markdown(pill("contact", "ติดต่อ"), unsafe_allow_html=True)
ICONS = {"Email": "✉️", "GitHub": "🐙", "Facebook": "📘", "LinkedIn": "💼", "Line": "💬", "Instagram": "📸"}
cards = ""
for label, value in CONTACT.items():
    href = value if value.startswith("http") else f"mailto:{value}" if "@" in value else "#"
    cards += (
        f"<a class='ccard on-dark' href='{esc(href)}' target='_blank'>"
        f"<div class='ic'>{ICONS.get(label, '🔗')}</div><b>{esc(label)}</b><span>{esc(value)}</span></a>"
    )
st.markdown(H(f"<div class='contact'>{cards}</div>"), unsafe_allow_html=True)

# ---------- Footer ----------
st.markdown(f"<div class='footer on-dark'>© {esc(PROFILE['name'])} · Portfolio</div>", unsafe_allow_html=True)