# คลังคู่มือ Skills ทั้งหมด (Skills Handbook)

เว็บคู่มือรวมทุก AI Skill ที่ติดตั้งไว้บนเครื่อง (220+ สกิล) แยกหมวดหมู่ชัดเจน ค้นหาไว กดคัดลอกคำสั่งใช้งานได้ในคลิกเดียว และอ่านคู่มือ `SKILL.md` ฉบับเต็มได้ในหน้าเดียว

## รันดูบนเครื่อง (`http://localhost:4173/`)

```bash
cd /Users/dovyqwe/skills-manual
python3 -m http.server 4173
```

## อัปเดตข้อมูลสกิลใหม่

เมื่อติดตั้งหรือแก้ไข `SKILL.md` ใหม่ ให้รันสคริปต์นี้เพื่อสร้าง `skills-index.json` และโฟลเดอร์ `manuals/` ใหม่ทั้งหมด:

```bash
python3 /Users/dovyqwe/skills-manual/build_skills.py
```

## นำขึ้น GitHub Pages

โปรเจกต์เป็นไฟล์ Static 100% มี `.nojekyll` พร้อมสำหรับ GitHub Pages (`Settings → Pages → Branch: main / root`):

```bash
git remote add origin https://github.com/<your-username>/skills-manual.git
git push -u origin main
```
