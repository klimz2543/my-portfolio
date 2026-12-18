import streamlit as st
import base64
from pathlib import Path

# ============================================================
#  ✏️ แก้ไขข้อมูลของคุณตรงนี้ส่วนเดียว แล้วเว็บจะอัปเดตเอง
# ============================================================
PROFILE = {
    "name": "Natthaphon Yaowalak",
    "title": "ตำแหน่ง / สิ่งที่คุณทำ เช่น Data Analyst",
    "tagline": "ประโยคสั้น ๆ แนะนำตัวคุณ",
    "photo": "",  # ใส่ path รูป เช่น "me.jpg" หรือ URL (เว้นว่างได้)
    "about": (
        "เขียนแนะนำตัวเองที่นี่ 2-4 ประโยค เช่น ประสบการณ์ ความสนใจ "
        "และสิ่งที่คุณกำลังมองหา"
    ),
    "resume_url": "",  # ลิงก์ดาวน์โหลดเรซูเม่ (เว้นว่างได้)
}

SKILLS = {
    "Programming": ["Python", "SQL", "JavaScript"],
    "Tools": ["Git", "Excel", "Figma"],
    "Soft skills": ["Communication", "Teamwork"],
}

PROJECTS = [
    {
        "name": "ระบบตรวจจับ แจ้งเตือนและแสดงผลเรือและคนบนเรือโดยใช้ YOLOv8 และ ByteTrack",
        "description": "ระบบตรวจจับ แจ้งเตือนและแสดงผลเรือและคนบนเรือโดยใช้ YOLOv8 และ ByteTrack นี้ ได้รับการพัฒนาขึ้นเพื่อเพิ่มประสิทธิภาพในการตรวจสอบและเก็บข้อมูลการเดินทางทางน้ำ โดยเน้นการตรวจจับเรือและคนบนเรือ",
        "tags": ["Python", "Streamlit"],
        "link": "https://github.com/yourname/project1", 
        "image": "",
        "pdf": "project.pdf",
    },
    {
        "name": "ชื่อโปรเจกต์ 2",
        "description": "อธิบายโปรเจกต์ที่สอง",
        "tags": ["SQL", "Dashboard"],
        "link": "",
        "image": "",
        "pdf": "",
    },
]

EXPERIENCE = [
    {
        "role": "ตำแหน่ง",
        "org": "บริษัท / มหาวิทยาลัย",
        "period": "2023 – ปัจจุบัน",
        "detail": "สิ่งที่คุณทำและความสำเร็จหลัก",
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

st.markdown(
    """
    <style>
    .block-container {max-width: 1000px; padding-top: 2.5rem;}
    .tag {display:inline-block; padding:2px 10px; margin:2px 4px 2px 0;
          border-radius:999px; background:rgba(120,120,255,.15); font-size:.8rem;}
    .hero-title {font-size:2.8rem; font-weight:800; line-height:1.1; margin-bottom:.2rem;}
    .hero-sub {font-size:1.2rem; opacity:.75;}
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------- Hero ----------
if PROFILE["photo"]:
    c1, c2 = st.columns([1, 3], vertical_alignment="center")
    c1.image(PROFILE["photo"], use_container_width=True)
    hero = c2
else:
    hero = st.container()

with hero:
    st.markdown(f"<div class='hero-title'>{PROFILE['name']}</div>", unsafe_allow_html=True)
    st.markdown(f"<div class='hero-sub'>{PROFILE['title']}</div>", unsafe_allow_html=True)
    st.write(PROFILE["tagline"])
    if PROFILE["resume_url"]:
        st.link_button("📄 ดาวน์โหลดเรซูเม่", PROFILE["resume_url"])

st.divider()

# ---------- About ----------
st.header("เกี่ยวกับฉัน")
st.write(PROFILE["about"])

# ---------- Skills ----------
st.header("ทักษะ")
cols = st.columns(len(SKILLS))
for col, (group, items) in zip(cols, SKILLS.items()):
    with col:
        st.subheader(group)
        st.markdown("".join(f"<span class='tag'>{s}</span>" for s in items), unsafe_allow_html=True)

# ---------- Projects ----------
st.header("ผลงาน")
for i in range(0, len(PROJECTS), 2):
    row = st.columns(2)
    for col, p in zip(row, PROJECTS[i:i + 2]):
        with col.container(border=True):
            if p["image"]:
                st.image(p["image"], use_container_width=True)
            st.subheader(p["name"])
            st.write(p["description"])
            st.markdown("".join(f"<span class='tag'>{t}</span>" for t in p["tags"]), unsafe_allow_html=True)
            if p["link"]:
                st.link_button("ดูผลงาน →", p["link"])

            # ---- ส่วน PDF (เพิ่มใหม่) ----
            if p.get("pdf"):
                pdf_file = Path(__file__).parent / p["pdf"]
                if pdf_file.exists():
                    pdf_bytes = pdf_file.read_bytes()
                    st.download_button(
                        "📄 ดาวน์โหลด PDF",
                        data=pdf_bytes,
                        file_name=p["pdf"],
                        mime="application/pdf",
                        key=f"pdf_{p['name']}",
                    )
                    with st.expander("👁️ ดูตัวอย่างในหน้านี้"):
                        b64 = base64.b64encode(pdf_bytes).decode()
                        st.markdown(
                            f'<iframe src="data:application/pdf;base64,{b64}" '
                            f'width="100%" height="500" type="application/pdf"></iframe>',
                            unsafe_allow_html=True,
                        )
                else:
                    st.caption(f"ไม่พบไฟล์ {p['pdf']}")
# ---------- Experience ----------
st.header("ประสบการณ์")
for e in EXPERIENCE:
    with st.container(border=True):
        st.markdown(f"**{e['role']}** · {e['org']}")
        st.caption(e["period"])
        st.write(e["detail"])

# ---------- Contact ----------
st.header("ติดต่อ")
for label, value in CONTACT.items():
    if value.startswith("http"):
        st.markdown(f"- **{label}:** [{value}]({value})")
    else:
        st.markdown(f"- **{label}:** {value}")

st.divider()
st.caption(f"© {PROFILE['name']}")
