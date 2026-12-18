import base64
import datetime
import html
from pathlib import Path

import streamlit as st

BASE = Path(__file__).parent

# ============================================================
#  ✏️ แก้ไขข้อมูลของคุณตรงนี้ส่วนเดียว แล้วเว็บจะอัปเดตเอง
#  หลักการภาษา: หัวข้อ/ตำแหน่ง/ทักษะ = อังกฤษ, เรื่องส่วนตัว/คำอธิบาย = ไทย
# ============================================================
PROFILE = {
    "name": "ณัฐพล เยาวลักษณ์",
    "name_en": "NATTHAPHON YAOWALAK",
    # ข้อความที่สลับขึ้นลงใต้ชื่อ (ใส่กี่ข้อก็ได้)
    "roles": [
        "Computer Engineering Graduate",
        "Aspiring Technical Support Engineer",
        "Backend & App Development Intern",
    ],
    "tagline": "มีความรับผิดชอบ พร้อมรับความรู้ใหม่ๆ ตลอดเวลา",
    "photo": "me.jpg",  # ชื่อไฟล์รูป (วางไว้ข้าง app.py) หรือ URL — เว้นว่างได้
    "about": (
        "เกิดวันที่ 9 พฤษภาคม 2543\n"
        "อายุ 26 ปี\n"
        "บ้านเลขที่ 10/9 หมู่ 3 แขวงโคกแผด เขตหนองจอก กรุงเทพมหานคร"
    ),
    "about_photo": "image10.jpg",  # รูปประกอบส่วน About (เว้นว่างได้)
    "resume_url": "",   # ลิงก์เรซูเม่ (เว้นว่างได้)
}

# ใส่เป็นรายการชื่อ = แสดงเป็นป้าย
# ถ้าอยากได้แถบระดับ ให้ใส่เป็นตัวเลข 0-100 เช่น {"Python": 80}
SKILLS = {
    "Software & Tools": ["Microsoft Office (Basic)", "VS Code", "YOLO", "Cisco Packet Tracer"],
    "Core Skills": [
        "Computer Proficiency",
        "Communication",
        "Teamwork",
        "Patience",
        "Discipline",
    ],
}

PROJECTS = [
    {
        "name": "Vessel & Onboard Person Detection, Alert and Display System",
        "name_th": "ระบบตรวจจับ แจ้งเตือนและแสดงผลเรือและคนบนเรือโดยใช้ YOLOv8 และ ByteTrack",
        "description": "ระบบตรวจจับ แจ้งเตือนและแสดงผลเรือและคนบนเรือโดยใช้ YOLOv8 และ ByteTrack นี้ ได้รับการพัฒนาขึ้นเพื่อเพิ่มประสิทธิภาพในการตรวจสอบและเก็บข้อมูลการเดินทางทางน้ำ โดยเน้นการตรวจจับเรือและคนบนเรือ",
        "tags": ["Python", "YOLOv8", "ByteTrack", "Streamlit"],
        "link": "https://github.com/klimz2543/Project2yolo",
        "images": ["image1.png", "image2.png", "image3.png"],  # ชื่อไฟล์รูปได้สูงสุด 3 รูป
        "pdf": "project.pdf",
    },
]

# เรียงจากล่าสุดไปเก่าสุด
EXPERIENCE = [
    {
        "role": "Admin O2O",
        "org": "บริษัท ซีพี แอ็กซ์ตร้า จำกัด (มหาชน)",
        "period": "Jul 2024 – Jan 2025",
        "detail": "ดูแลระบบออเดอร์ออนไลน์ (แอปโลตัส) · แก้ปัญหา order error และ payment issue ให้ผู้ใช้งานผ่านระบบหลังบ้าน · ประสานงานกับลูกค้าและสาขา",
    },
    {
        "role": "Intern — App & Backend Development",
        "org": "บริษัท ไอชิพ เซอร์วิส จำกัด",
        "period": "Apr 2022 – Jun 2022",
        "detail": "พัฒนาแอปพลิเคชันสำหรับลงชื่อเข้างาน · พัฒนาด้าน Backend ของแอปพลิเคชัน",
    },
    {
        "role": "Intern — Electrical Installation & Repair",
        "org": "ร้านประสิทธิแอร์",
        "period": "Apr 2018 – Jun 2018",
        "detail": "ติดตั้งและซ่อมแซมเครื่องใช้ไฟฟ้าและระบบไฟฟ้าภายในบ้าน",
    },
]

EDUCATION = [
    {
        "role": "Bachelor's Degree — Computer Engineering",
        "org": "มหาวิทยาลัยนครพนม · Nakhon Phanom University",
        "period": "2025",
        "detail": "",
    },
    {
        "role": "High Vocational Certificate — Electronics",
        "org": "วิทยาลัยธาตุพนม",
        "period": "2020",
        "detail": "",
    },
    {
        "role": "Secondary Education",
        "org": "โรงเรียนอุ่นเหม้าประชาสรรค์",
        "period": "2017",
        "detail": "",
    },
]

# รูปกิจกรรมและจิตอาสา: "group" ใช้จัดหมวด, "image" คือชื่อไฟล์รูปที่วางข้าง app.py
# ต้องการเพิ่มรูป ให้คัดลอกบล็อก {...} ต่อท้ายได้เลย
ACTIVITIES = [
    {"group": "Activities", "title": "TESA TOPGUN RALLY", "caption": "ครั้งที่ 15", "image": "image4.jpg"},
    {"group": "Activities", "title": "TESA TOPGUN RALLY", "caption": "ครั้งที่ 15", "image": "image5.jpg"},
    {"group": "Activities", "title": "TESA TOPGUN RALLY", "caption": "ครั้งที่ 15", "image": "image6.jpg"},
    {"group": "Volunteering", "title": "ช่วยเหลือผู้ประสบภัยน้ำท่วม", "caption": "จังหวัดอยุธยา", "image": "image9.jpg"},
    {"group": "Volunteering", "title": "ช่วยเหลือผู้ประสบภัยน้ำท่วม", "caption": "จังหวัดอยุธยา", "image": "image8.jpg"},
    {"group": "Volunteering", "title": "ช่วยเหลือผู้ประสบภัยน้ำท่วม", "caption": "จังหวัดอยุธยา", "image": "image7.jpg"},
]

CONTACT = {
    "Email": "limxis5555@gmail.com",
    "GitHub": "https://github.com/klimz2543",
    "Facebook": "https://web.facebook.com/natthaphon.yaowalux",
}
# ============================================================
#  ส่วนล่างนี้คือโค้ดแสดงผล ไม่ต้องแก้ก็ได้
# ============================================================

NAME_EN = PROFILE.get("name_en", PROFILE["name"]).title()
st.set_page_config(page_title=f"{NAME_EN} | Portfolio", page_icon="💻", layout="wide")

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


def chips(items, cls="chip"):
    return "".join(f"<span class='{cls}'>{esc(t)}</span>" for t in items)


def sec(anchor, en, th):
    return (
        f"<div id='{anchor}' class='anchor'></div>"
        f"<div class='sec rv'><span class='eyebrow'>{esc(th)}</span>"
        f"<div class='sec-title'>{esc(en)}</div><i class='sec-line'></i></div>"
    )


CSS = """
@import url('https://fonts.googleapis.com/css2?family=Prompt:wght@300;400;500;600;700;800&family=Space+Grotesk:wght@500;700&display=swap');
:root {--bg:#0a0f1f; --c1:#22d3ee; --c2:#8b5cf6; --c3:#f472b6; --text:#e8ecf8; --muted:#9aa6c7;
  --glass:rgba(255,255,255,.06); --stroke:rgba(255,255,255,.13);}
html, body, [data-testid="stApp"], .block-container * {font-family:'Prompt','Space Grotesk',sans-serif;}
[data-testid="stApp"] {color:var(--text); background-color:var(--bg);
  background-image:
    radial-gradient(1100px 560px at 8% -8%, rgba(139,92,246,.28), transparent 60%),
    radial-gradient(900px 500px at 100% 8%, rgba(34,211,238,.20), transparent 60%),
    linear-gradient(rgba(255,255,255,.035) 1px, transparent 1px),
    linear-gradient(90deg, rgba(255,255,255,.035) 1px, transparent 1px);
  background-size:auto, auto, 46px 46px, 46px 46px; background-attachment:fixed;}
[data-testid="stApp"]::before, [data-testid="stApp"]::after {content:""; position:fixed; z-index:0; pointer-events:none;
  border-radius:50%; filter:blur(90px); animation:drift 18s ease-in-out infinite alternate;}
[data-testid="stApp"]::before {width:420px; height:420px; background:var(--c2); opacity:.35; top:40%; left:-8%;}
[data-testid="stApp"]::after {width:380px; height:380px; background:var(--c1); opacity:.25; bottom:-8%; right:-6%; animation-delay:-8s;}
@keyframes drift {to {transform:translate(70px,-60px) scale(1.25);}}
[data-testid="stMain"] {scroll-behavior:smooth;}
header[data-testid="stHeader"] {display:none;}
.block-container, [data-testid="stMainBlockContainer"] {max-width:1080px !important; background:transparent; color:var(--text);
  padding:6.2rem 1.5rem 3rem 1.5rem !important; position:relative; z-index:1;}
.block-container :is(p,span,li,div,h1,h2,h3,h4,label,small,a) {color:inherit;}
.anchor {scroll-margin-top:92px; height:0;}

/* Navigation */
.navbar {position:fixed; top:14px; left:50%; transform:translateX(-50%); z-index:1000000;
  width:min(1040px, calc(100% - 24px)); height:56px; padding:0 .8rem 0 1.3rem;
  display:flex; align-items:center; justify-content:space-between; border-radius:999px;
  background:rgba(14,20,42,.66); backdrop-filter:blur(14px); border:1px solid var(--stroke);
  box-shadow:0 10px 40px -10px rgba(0,0,0,.65);}
.logo {font-family:'Space Grotesk',sans-serif; font-weight:700; font-size:1.25rem;
  background:linear-gradient(90deg,var(--c1),var(--c2)); -webkit-background-clip:text; background-clip:text; color:transparent !important;}
.links {display:flex; gap:.15rem; overflow-x:auto; scrollbar-width:none;}
.links a {color:var(--muted) !important; text-decoration:none; font-size:.88rem; white-space:nowrap;
  padding:.42rem .9rem; border-radius:999px; transition:.25s;}
.links a:hover {color:#fff !important; background:linear-gradient(90deg,rgba(34,211,238,.28),rgba(139,92,246,.35));}

/* Effects: เนื้อหาค่อยๆ โผล่ตอนเลื่อน */
@keyframes rise {from {opacity:0; translate:0 44px; scale:.96;} to {opacity:1; translate:0 0; scale:1;}}
@keyframes fadein {from {opacity:0; translate:0 26px;} to {opacity:1; translate:0 0;}}
@supports (animation-timeline: view()) {
  .rv, .block-container [data-testid="stVerticalBlockBorderWrapper"] {
    animation:rise linear both; animation-timeline:view(); animation-range:entry 0% cover 30%;}
}

/* Hero */
.hero {display:grid; grid-template-columns:1.25fr 1fr; gap:2rem; align-items:center; min-height:68vh;}
.hero-text > * {animation:fadein .9s ease both;}
.hero-text > *:nth-child(2) {animation-delay:.12s;} .hero-text > *:nth-child(3) {animation-delay:.24s;}
.hero-text > *:nth-child(4) {animation-delay:.36s;} .hero-text > *:nth-child(5) {animation-delay:.48s;}
.hero-text > *:nth-child(6) {animation-delay:.6s;}
.hello {color:var(--c1) !important; font-weight:600; margin-bottom:.4rem;}
.h-name {font-family:'Space Grotesk','Prompt',sans-serif; font-weight:700; font-size:clamp(2.6rem,6vw,4.6rem); line-height:1.02; margin:0 0 .5rem 0;}
.grad {background:linear-gradient(90deg,var(--c1),var(--c2),var(--c3),var(--c1)); background-size:300% auto;
  -webkit-background-clip:text; background-clip:text; color:transparent !important; animation:shine 7s linear infinite;}
@keyframes shine {to {background-position:300% center;}}
.th-name {font-size:1.25rem; color:var(--muted) !important; margin-bottom:1rem;}
.rotator {position:relative; height:2.3rem; font-size:1.4rem; font-weight:600; margin-bottom:.9rem;}
.rotator span {position:absolute; left:0; top:0; opacity:0; white-space:nowrap; animation-name:rot;
  animation-iteration-count:infinite; animation-fill-mode:backwards;}
.rotator span::before {content:"› "; color:var(--c1);}
.tagline {color:var(--muted) !important; font-size:1.08rem; max-width:520px; line-height:1.7; margin-bottom:1.4rem;}
.cta {display:flex; gap:.8rem; flex-wrap:wrap;}
.btn {display:inline-block; padding:.75rem 1.6rem; border-radius:999px; font-weight:600; text-decoration:none !important; transition:.3s;}
.btn.primary {background:linear-gradient(90deg,var(--c1),var(--c2)); color:#06101f !important;}
.btn.ghost {border:1px solid var(--stroke); background:var(--glass);}
.btn:hover {transform:translateY(-3px); box-shadow:0 14px 32px -12px var(--c2);}
.avatar-wrap {position:relative; width:320px; height:320px; margin:auto; display:grid; place-items:center; animation:float 6s ease-in-out infinite;}
@keyframes float {50% {transform:translateY(-16px);}}
.ring {position:absolute; inset:0; border-radius:50%; background:conic-gradient(var(--c1),var(--c2),var(--c3),var(--c1)); animation:spin 9s linear infinite;}
.ring.glow {filter:blur(26px); opacity:.7;}
@keyframes spin {to {transform:rotate(360deg);}}
.avatar {position:relative; width:296px; height:296px; border-radius:50%; object-fit:cover; object-position:center 15%;
  border:7px solid var(--bg); background:#141b34; display:flex; align-items:center; justify-content:center; text-align:center; font-size:2.6rem;}

/* Marquee */
.marquee {overflow:hidden; margin:1rem 0 0 0; -webkit-mask-image:linear-gradient(90deg,transparent,#000 10%,#000 90%,transparent);
  mask-image:linear-gradient(90deg,transparent,#000 10%,#000 90%,transparent);}
.track {display:flex; width:max-content; animation:scroll 30s linear infinite;}
.marquee:hover .track {animation-play-state:paused;}
.track span {margin-right:.9rem; padding:.45rem 1.2rem; border-radius:999px; font-size:.9rem; color:var(--muted) !important;
  border:1px solid var(--stroke); background:var(--glass); white-space:nowrap;}
@keyframes scroll {to {transform:translateX(-50%);}}

/* Section header */
.sec {margin:4.6rem 0 1.5rem 0;}
.eyebrow {color:var(--c1) !important; font-size:.9rem; font-weight:600;}
.sec-title {font-family:'Space Grotesk','Prompt',sans-serif; font-size:clamp(1.9rem,4vw,2.7rem); font-weight:700; line-height:1.15;}
.sec-line {display:block; height:4px; width:70px; border-radius:9px; margin-top:.6rem; transition:width .5s;
  background:linear-gradient(90deg,var(--c1),var(--c2),var(--c3));}
.sec:hover .sec-line {width:150px;}

/* Glass card */
.glass {background:var(--glass); border:1px solid var(--stroke); border-radius:26px; backdrop-filter:blur(10px);
  transition:transform .35s, border-color .35s, box-shadow .35s;}
.glass:hover {transform:translateY(-6px); border-color:rgba(34,211,238,.55); box-shadow:0 24px 60px -26px rgba(34,211,238,.5);}

/* Placeholder */
.ph {display:flex; flex-direction:column; align-items:center; justify-content:center; gap:.3rem; text-align:center;
  border:2px dashed rgba(34,211,238,.45); background:rgba(34,211,238,.06); color:var(--muted) !important; font-size:.85rem;}
.ph big {font-size:1.8rem;}

/* About */
.about {display:grid; grid-template-columns:260px 1fr; gap:1.8rem; align-items:center;}
.frame {padding:4px; border-radius:30px; background:linear-gradient(135deg,var(--c1),var(--c2),var(--c3)); transform:rotate(-3deg); transition:.5s;}
.frame:hover {transform:rotate(0) scale(1.04);}
.frame img, .frame .ph {display:flex; width:100%; aspect-ratio:4/5; object-fit:cover; border-radius:26px; background:var(--bg);}
.about-card {padding:1.8rem 2rem; font-size:1.08rem; line-height:2;}

/* Skills */
.skill-card {padding:1.4rem 1.5rem; height:100%;}
.skill-card h4 {margin:0 0 .9rem 0; font-size:1.05rem; font-weight:700; color:var(--c1) !important;}
.chip {display:inline-block; margin:0 .45rem .6rem 0; padding:.42rem 1rem; border-radius:999px; font-size:.86rem;
  background:rgba(139,92,246,.16); border:1px solid rgba(139,92,246,.45); transition:.25s;}
.chip:hover {transform:translateY(-3px) scale(1.07); background:rgba(34,211,238,.18); border-color:var(--c1); box-shadow:0 10px 24px -10px var(--c1);}
.skill-row {display:flex; justify-content:space-between; font-size:.88rem; margin-top:.6rem;}
.bar {height:9px; border-radius:99px; background:rgba(255,255,255,.1); overflow:hidden; margin-top:.25rem;}
.bar i {display:block; height:100%; border-radius:99px; background:linear-gradient(90deg,var(--c1),var(--c2));}

/* Projects */
.block-container [data-testid="stVerticalBlockBorderWrapper"] {background:var(--glass); border:1px solid var(--stroke) !important;
  border-radius:28px; padding:1rem; backdrop-filter:blur(10px); transition:transform .35s, border-color .35s, box-shadow .35s;}
.block-container [data-testid="stVerticalBlockBorderWrapper"]:hover {transform:translateY(-6px); border-color:rgba(139,92,246,.6);
  box-shadow:0 26px 64px -26px rgba(139,92,246,.6);}
.pgrid {display:grid; grid-template-columns:repeat(3,1fr); gap:.7rem; margin-bottom:1.1rem;}
.pcell {height:200px; border-radius:16px; overflow:hidden;}
.pcell img {width:100%; height:100%; object-fit:cover; display:block; transition:transform .6s;}
.pcell:hover img {transform:scale(1.1);}
.pcell.ph {border-radius:16px;}
.ptitle {font-family:'Space Grotesk','Prompt',sans-serif; font-weight:700; font-size:1.35rem; line-height:1.3;}
.pth {color:var(--muted) !important; font-size:.88rem; margin:.15rem 0 .6rem 0;}
.pdesc {color:var(--muted) !important; font-size:.95rem; line-height:1.75; margin-bottom:.4rem;}
.ptags {margin:.8rem 0 1.3rem 0;}
.tag {display:inline-block; margin:0 .4rem .4rem 0; padding:.28rem .85rem; border-radius:999px; font-size:.78rem; font-weight:500;
  background:linear-gradient(90deg,rgba(34,211,238,.2),rgba(139,92,246,.25)); border:1px solid rgba(255,255,255,.15);}

/* ปุ่ม Streamlit */
.block-container [data-testid^="stBase"] {background:linear-gradient(90deg,var(--c2),var(--c3)) !important; border:none !important;
  border-radius:999px !important; transition:.25s;}
.block-container [data-testid^="stBase"], .block-container [data-testid^="stBase"] * {color:#fff !important;}
.block-container [data-testid^="stBase"]:hover {transform:translateY(-2px); filter:brightness(1.12); box-shadow:0 12px 28px -10px var(--c2);}

/* Timeline */
.tl {position:relative; margin-left:.7rem; padding-left:1.9rem; border-left:2px solid rgba(255,255,255,.14);}
.tl-item {position:relative; padding-bottom:1.3rem;}
.tl-item::before {content:""; position:absolute; left:-2.5rem; top:1.5rem; width:15px; height:15px; border-radius:50%;
  background:linear-gradient(135deg,var(--c1),var(--c2)); box-shadow:0 0 0 5px rgba(34,211,238,.16), 0 0 20px var(--c1);}
.tl-card {padding:1.3rem 1.6rem;}
.period {display:inline-block; padding:.2rem .85rem; border-radius:999px; font-size:.8rem; font-weight:600; margin-bottom:.55rem;
  color:var(--c1) !important; background:rgba(34,211,238,.12); border:1px solid rgba(34,211,238,.35);}
.role {font-size:1.12rem; font-weight:700;}
.org {color:var(--muted) !important; font-size:.93rem; margin:.1rem 0 .4rem 0;}
.detail {font-size:.94rem; line-height:1.75;}

/* Gallery */
.gtag {display:inline-block; margin:1.4rem 0 .9rem 0; padding:.35rem 1.3rem; border-radius:999px; font-weight:700;
  background:linear-gradient(90deg,var(--c1),var(--c2)); color:#06101f !important;}
.gallery {display:grid; grid-template-columns:repeat(auto-fill,minmax(240px,1fr)); gap:1rem;}
.gitem {position:relative; border-radius:22px; overflow:hidden; aspect-ratio:4/3; border:1px solid var(--stroke);
  transition:transform .4s, box-shadow .4s, border-color .4s;}
.gitem:hover {transform:translateY(-6px); border-color:rgba(244,114,182,.6); box-shadow:0 22px 50px -24px rgba(244,114,182,.7);}
.gitem img {width:100%; height:100%; object-fit:cover; display:block; transition:transform .7s;}
.gitem:hover img {transform:scale(1.12) rotate(.6deg);}
.gitem.ph {border-radius:22px;}
.gcap {position:absolute; left:0; right:0; bottom:0; padding:2.4rem 1rem .85rem 1rem; background:linear-gradient(transparent,rgba(5,8,20,.92));}
.gcap b {display:block; font-size:.98rem;}
.gcap small {color:var(--c1) !important;}

/* Contact */
.lead {color:var(--muted) !important; font-size:1.05rem; margin:0 0 1.2rem 0;}
.contact {display:grid; grid-template-columns:repeat(auto-fit,minmax(240px,1fr)); gap:1rem;}
.ccard {display:flex; align-items:center; gap:1rem; padding:1.2rem 1.3rem; text-decoration:none !important;}
.cic {width:54px; height:54px; flex-shrink:0; border-radius:16px; display:grid; place-items:center; font-size:1.5rem;
  background:linear-gradient(135deg,var(--c1),var(--c2));}
.ctext b {display:block; font-size:1.02rem;}
.ctext span {color:var(--muted) !important; font-size:.82rem; word-break:break-all;}

/* Footer */
.footer {margin-top:4.5rem; padding:1.5rem 0 0 0; text-align:center; color:var(--muted) !important; font-size:.88rem; border-top:1px solid var(--stroke);}

@media (max-width:800px) {
  .hero {grid-template-columns:1fr; text-align:center; min-height:auto;}
  .avatar-wrap {order:-1; width:250px; height:250px;}
  .avatar {width:230px; height:230px;}
  .rotator span {left:50%; transform:translateX(-50%);}
  .tagline {margin-left:auto; margin-right:auto;}
  .cta {justify-content:center;}
  .about {grid-template-columns:1fr;}
  .frame {max-width:240px; margin:0 auto;}
  .pcell {height:110px;}
  .tl {margin-left:.3rem; padding-left:1.4rem;}
  .tl-item::before {left:-2.0rem;}
}
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {animation:none !important; transition:none !important;}
  .rotator span:first-child {opacity:1 !important;}
}
"""

# keyframes สำหรับข้อความที่สลับขึ้นลง (คำนวณตามจำนวนข้อความ)
roles = PROFILE.get("roles") or []
N = max(len(roles), 1)
STEP = 3.2
slot = 100 / N
rot_css = (
    f"@keyframes rot{{0%{{opacity:0;translate:0 14px}}"
    f"{slot * 0.08:.2f}%{{opacity:1;translate:0 0}}"
    f"{slot * 0.86:.2f}%{{opacity:1;translate:0 0}}"
    f"{slot:.2f}%{{opacity:0;translate:0 -14px}}100%{{opacity:0}}}}"
)
if N == 1:
    rot_css += ".rotator span{opacity:1 !important;animation:none !important;}"

st.markdown(f"<style>{CSS}{rot_css}</style>", unsafe_allow_html=True)

# ---------- Navbar ----------
initials = "".join(w[0] for w in NAME_EN.split()[:2]) or "ME"
st.markdown(
    H(
        f"""
<div class="navbar">
  <div class="logo">{esc(initials)}.</div>
  <div class="links">
    <a href="#home" target="_self">Home</a>
    <a href="#about" target="_self">About</a>
    <a href="#skills" target="_self">Skills</a>
    <a href="#projects" target="_self">Projects</a>
    <a href="#experience" target="_self">Experience</a>
    <a href="#education" target="_self">Education</a>
    <a href="#activities" target="_self">Activities</a>
    <a href="#contact" target="_self">Contact</a>
  </div>
</div>
"""
    ),
    unsafe_allow_html=True,
)

# ---------- Hero ----------
photo = img_src(PROFILE["photo"])
avatar = (
    f"<img class='avatar' src='{photo}'>"
    if photo
    else "<div class='avatar'><div>📷<br><small>ใส่รูปที่ PROFILE['photo']</small></div></div>"
)
rot = "".join(
    f"<span style='animation-duration:{N * STEP:.1f}s;animation-delay:{i * STEP:.1f}s'>{esc(r)}</span>"
    for i, r in enumerate(roles)
)
first, _, rest = NAME_EN.partition(" ")
resume_btn = (
    f"<a class='btn ghost' href='{esc(PROFILE['resume_url'])}' target='_blank'>Résumé</a>"
    if PROFILE.get("resume_url")
    else ""
)
st.markdown(
    H(
        f"""
<div id="home" class="anchor"></div>
<div class="hero">
  <div class="hero-text">
    <div class="hello">สวัสดี 👋 Hello, I'm</div>
    <div class="h-name grad">{esc(first)}<br>{esc(rest)}</div>
    <div class="th-name">{esc(PROFILE['name'])}</div>
    <div class="rotator">{rot}</div>
    <div class="tagline">{esc(PROFILE['tagline'])}</div>
    <div class="cta"><a class="btn primary" href="#projects" target="_self">View Projects</a>
    <a class="btn ghost" href="#contact" target="_self">Contact Me</a>{resume_btn}</div>
  </div>
  <div class="avatar-wrap"><div class="ring glow"></div><div class="ring"></div>{avatar}</div>
</div>
"""
    ),
    unsafe_allow_html=True,
)

# ---------- Marquee ----------
flat = []
for v in SKILLS.values():
    flat += list(v.keys()) if isinstance(v, dict) else list(v)
flat += [t for p in PROJECTS for t in p.get("tags", [])]
flat = list(dict.fromkeys(flat))
loop = "".join(f"<span>{esc(t)}</span>" for t in flat)
st.markdown(f"<div class='marquee'><div class='track'>{loop}{loop}</div></div>", unsafe_allow_html=True)

# ---------- About ----------
st.markdown(sec("about", "About Me", "เกี่ยวกับฉัน"), unsafe_allow_html=True)
about_img = img_src(PROFILE.get("about_photo", ""))
about_pic = (
    f"<img src='{about_img}'>"
    if about_img
    else "<div class='ph'><big>🖼️</big>ใส่รูปที่ about_photo</div>"
)
st.markdown(
    H(
        f"<div class='about rv'><div class='frame'>{about_pic}</div>"
        f"<div class='about-card glass'>{esc(PROFILE['about']).replace(chr(10), '<br>')}</div></div>"
    ),
    unsafe_allow_html=True,
)

# ---------- Skills ----------
st.markdown(sec("skills", "Skills", "ทักษะและความสามารถ"), unsafe_allow_html=True)
cols = st.columns(len(SKILLS))
for col, (group, items) in zip(cols, SKILLS.items()):
    if isinstance(items, dict):
        body = "".join(
            f"<div class='skill-row'><span>{esc(n)}</span><span>{int(v)}%</span></div>"
            f"<div class='bar'><i style='width:{max(0, min(100, int(v)))}%'></i></div>"
            for n, v in items.items()
        )
    else:
        body = chips(items)
    col.markdown(
        H(f"<div class='rv' style='height:100%'><div class='skill-card glass'><h4>{esc(group)}</h4>{body}</div></div>"),
        unsafe_allow_html=True,
    )

# ---------- Projects ----------
st.markdown(sec("projects", "Projects", "ผลงานทางวิชาการ"), unsafe_allow_html=True)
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
                    f"<div class='pcell'><img src='{src}'></div>"
                    if src
                    else f"<div class='pcell ph'><big>🖼️</big>รูปที่ {n}</div>"
                )
            th = f"<div class='pth'>{esc(p['name_th'])}</div>" if p.get("name_th") else ""
            st.markdown(
                H(
                    f"""
<div class="pgrid">{cells}</div>
<div class="ptitle">{esc(p['name'])}</div>
{th}
<div class="pdesc">{esc(p.get('description', ''))}</div>
<div class="ptags">{chips(p.get('tags', []), 'tag')}</div>
"""
                ),
                unsafe_allow_html=True,
            )
            b1, b2 = st.columns(2)
            if p.get("link"):
                b1.link_button("View on GitHub →", p["link"], use_container_width=True)
            if p.get("pdf"):
                pdf_file = BASE / p["pdf"]
                if pdf_file.exists():
                    b2.download_button(
                        "📄 Download PDF",
                        data=pdf_file.read_bytes(),
                        file_name=p["pdf"],
                        mime="application/pdf",
                        key=f"pdf_{i}_{p['name']}",
                        use_container_width=True,
                    )
                else:
                    st.caption(f"ไม่พบไฟล์ {p['pdf']}")


def timeline(entries):
    out = ""
    for e in entries:
        detail = f"<div class='detail'>{esc(e['detail'])}</div>" if e.get("detail") else ""
        out += (
            f"<div class='tl-item rv'><div class='tl-card glass'><span class='period'>{esc(e['period'])}</span>"
            f"<div class='role'>{esc(e['role'])}</div><div class='org'>{esc(e['org'])}</div>{detail}</div></div>"
        )
    return f"<div class='tl'>{out}</div>"


# ---------- Experience ----------
st.markdown(sec("experience", "Experience", "ประสบการณ์การทำงาน / ฝึกงาน"), unsafe_allow_html=True)
st.markdown(H(timeline(EXPERIENCE)), unsafe_allow_html=True)

# ---------- Education ----------
st.markdown(sec("education", "Education", "ประวัติการศึกษา"), unsafe_allow_html=True)
st.markdown(H(timeline(EDUCATION)), unsafe_allow_html=True)

# ---------- Activities ----------
st.markdown(sec("activities", "Activities & Volunteering", "กิจกรรมและจิตอาสา"), unsafe_allow_html=True)
groups = {}
for a in ACTIVITIES:
    groups.setdefault(a.get("group", "Activities"), []).append(a)
for g, items in groups.items():
    cards = ""
    for a in items:
        src = img_src(a.get("image", ""))
        cap = f"<small>{esc(a['caption'])}</small>" if a.get("caption") else ""
        if src:
            cards += (
                f"<div class='gitem'><img src='{src}'>"
                f"<div class='gcap'><b>{esc(a['title'].strip())}</b>{cap}</div></div>"
            )
        else:
            cards += (
                f"<div class='gitem ph'><big>🖼️</big>ใส่รูปที่ \"image\"<br><b>{esc(a['title'].strip())}</b></div>"
            )
    st.markdown(
        H(f"<div class='rv'><div class='gtag'>{esc(g)}</div><div class='gallery'>{cards}</div></div>"),
        unsafe_allow_html=True,
    )

# ---------- Contact ----------
st.markdown(sec("contact", "Contact", "ติดต่อ"), unsafe_allow_html=True)
ICONS = {"Email": "✉️", "GitHub": "🐙", "Facebook": "📘", "LinkedIn": "💼", "Line": "💬", "Instagram": "📸"}
cards = ""
for label, value in CONTACT.items():
    href = value if value.startswith("http") else f"mailto:{value}" if "@" in value else "#"
    cards += (
        f"<a class='ccard glass' href='{esc(href)}' target='_blank'>"
        f"<div class='cic'>{ICONS.get(label, '🔗')}</div>"
        f"<div class='ctext'><b>{esc(label)}</b><span>{esc(value)}</span></div></a>"
    )
st.markdown(
    H(
        f"<div class='rv'><p class='lead'>สนใจร่วมงานหรืออยากสอบถามเพิ่มเติม ติดต่อได้ตามช่องทางด้านล่าง</p>"
        f"<div class='contact'>{cards}</div></div>"
    ),
    unsafe_allow_html=True,
)

# ---------- Footer ----------
st.markdown(
    f"<div class='footer'>© {datetime.date.today().year} {esc(NAME_EN)} · Built with Streamlit</div>",
    unsafe_allow_html=True,
)