#!/usr/bin/env python3
"""Scan all installed SKILL.md files and build skills-data.json for the Skills Handbook web app."""

import json
import os
import re
import shutil
from datetime import datetime

from thai_catalog import THAI_CATALOG

OUTPUT_DIR = os.path.dirname(os.path.abspath(__file__))

# Ordered by priority: earlier roots win when the same skill name exists in multiple places
SKILL_ROOTS = [
    ("personal", "ส่วนตัว (.agents)", "/Users/dovyqwe/.agents/skills"),
    ("claude-plugin", "Claude Skills", "/Users/dovyqwe/.gemini/config/plugins/claude-skills/skills"),
    ("claude-local", "Claude Local", "/Users/dovyqwe/.claude/skills"),
    ("superpowers", "Superpowers", "/Users/dovyqwe/.gemini/config/plugins/superpowers/skills"),
    ("canva", "Canva", "/Users/dovyqwe/.gemini/config/plugins/canva/skills"),
    ("chrome-devtools", "Chrome DevTools", "/Users/dovyqwe/.gemini/config/plugins/chrome-devtools-plugin/skills"),
    ("google", "Google Workspace", "/Users/dovyqwe/.gemini/config/plugins/gcalendar/skills"),
    ("google", "Google Workspace", "/Users/dovyqwe/.gemini/config/plugins/gdocs/skills"),
    ("google", "Google Workspace", "/Users/dovyqwe/.gemini/config/plugins/gdrive/skills"),
    ("google", "Google Workspace", "/Users/dovyqwe/.gemini/config/plugins/gmail/skills"),
    ("google", "Google Workspace", "/Users/dovyqwe/.gemini/config/plugins/gsheets/skills"),
]

# Core / flagship Thai summaries & custom quick-start prompts for Sakdinan's main workflows
FEATURED_META = {
    "minecraft-3d-viral-cover": {
        "cat": "core",
        "thai": "แม่แบบปกคลิป 3D Minecraft Shader 9:16 ระดับไวรัล High-CTR (เรนเดอร์ฉาก 3D สดไร้ HUD + Bokeh + พาดหัว JUNGLE SMP 3D สองสี + วงแดงเรืองแสง + ลูกศรโค้งขอบขาว + สติกเกอร์ไอเทมพิกเซลขอบขาว + ชื่อคลิป แคปชั่น และคอมเมนต์ปักหมุด)",
        "prompt": "ใช้สกิล minecraft-3d-viral-cover ทำปก 3D แนวตั้ง 9:16 สไตล์ไวรัล High-CTR 3 แบบ พร้อมชื่อคลิป แคปชั่น และคอมเมนต์ปักหมุดให้คลิปนี้ครับ",
    },
    "minecraft-shader-clone-16x9": {
        "cat": "core",
        "thai": "แม่แบบ Prompt ชุดเต็ม 8 ขั้นตอนสำหรับหัวหน้าทีม Motion Graphics / Shader — ทำคลิปแนวนอน 16:9 สไตล์ Minecraft Shader โดยโคลนท่าทาง Storytelling การเคลื่อนกล้อง จังหวะการตัด และ Transition ให้เหมือนคลิปต้นฉบับ 100%",
        "prompt": "ใช้สกิล minecraft-shader-clone-16x9 ทำคลิปแนวนอน 16:9 Minecraft Shader โดยโคลน Storytelling และ Transition 100% ตามขั้นตอน 1-8 จากคลิปต้นฉบับนี้ครับ",
    },
    "minecraft-stickman": {
        "cat": "core",
        "thai": "สร้างคลิป Minecraft 2.5D สติ๊กแมน 9:16 60fps (ตัวละคร Style 3 + เท็กซ์เจอร์ & เสียงเกม Mojang แท้ + Top-Safe YouTube Shorts HUD + ซับ Kanit Black 1-2 คำ + ซิงก์เสียง ElevenLabs)",
        "prompt": "ใช้สกิล minecraft-stickman ทำคลิป Minecraft 2.5D สติ๊กแมน 9:16 60fps เรื่อง... ส่งบทพากย์ ElevenLabs มาให้เจนก่อนเลยครับ",
    },
    "minecraft-stickman-cover": {
        "cat": "core",
        "thai": "ออกแบบปกคลิป 9:16 สไตล์ C (Minimal Clean Editorial) พาดหัวขาวคลีน LINE Seed TH ไร้ขอบดำ + ป้ายแคปซูลเรืองแสง + สติกเกอร์ไอเทมพิกเซล Minecraft แท้ พร้อมชื่อคลิป แคปชั่น และคอมเมนต์ปักหมุด",
        "prompt": "ใช้สกิล minecraft-stickman-cover ทำปก 9:16 สไตล์ C + ชื่อคลิปและแคปชั่น YouTube Shorts ให้คลิปนี้ครับ",
    },
    "ai100dohype": {
        "cat": "core",
        "thai": "ตัดต่อคลิปพูดหน้ากล้อง + โมชั่น 9:16 60fps ด้วย HyperFrames + GSAP สไตล์ ai100dohype (ตัดช่องว่าง -14 LUFS, ซับ Rising Blur-In, 7 ซีนโมชั่น)",
        "prompt": "ใช้สกิล ai100dohype ตัดต่อคลิปพูดหน้ากล้องนี้เป็น 9:16 60fps พร้อมซับ Rising Blur-In และการ์ดโมชั่นครบชุด",
    },
    "shopee100ai": {
        "cat": "core",
        "thai": "ทำคลิป Shopee Affiliate / รีวิวสินค้า 9:16 60fps หลายโหมด (Standard, สารคดี Vox, Voxel 3D, Pixel Art, Noir, Three.js Diorama) พร้อมซับคาราโอเกะ + สคริปต์ VO",
        "prompt": "ใช้สกิล shopee100ai สร้างคลิปรีวิวสินค้า 9:16 60fps จากข้อมูลสินค้านี้",
    },
    "tiktok-workflow": {
        "cat": "core",
        "thai": "ตัดต่อคลิปรีวิวสินค้า TikTok ใน CapCut (macOS) ตามสไตล์บ้าน 1214 (คัดฟุตเทจ, Hook 2 บรรทัด, Key Points, ซับ Rising Blur-In, โทนสี + LUT + BGM/SFX)",
        "prompt": "ใช้สกิล tiktok-workflow วิเคราะห์ฟุตเทจและจัดไทม์ไลน์ใน CapCut ตามสไตล์เดิมพร้อมสคริปต์พากย์ไทย",
    },
    "tiktok-team": {
        "cat": "core",
        "thai": "รันทีมตัดต่อ TikTok Affiliate 7 คน (ซี มายด์ ชาร์ป ใบเตย ต้น พาฝัน ปุกกี้) จากคลิปพูดหน้ากล้องดิบ จบครบ .srt ตัดต่อ ซับ 1-2 คำ และแคปชั่น",
        "prompt": "ใช้สกิล tiktok-team รันทีม 7 คนตัดต่อคลิปดิบนี้พร้อมซับไทยและแคปชั่น",
    },
    "kinetic-talking-head": {
        "cat": "core",
        "thai": "ตัดคลิปพูดหน้ากล้องสไตล์พลังสูงใน CapCut (โคลนสไตล์ 1214-4): Jump-cut แน่น ซูมสลับ 1.0x/1.22x กล่องไฮไลต์เหลือง + การ์ด PiP B-roll",
        "prompt": "ใช้สกิล kinetic-talking-head ตัดคลิปพูดหน้ากล้องใน CapCut พร้อมซูมสลับและข้อความไฮไลต์เหลือง",
    },
    "capcut-edit": {
        "cat": "core",
        "thai": "แต่งและตัดคลิปใน CapCut Desktop (macOS) ตามสไตล์ส่วนตัว — คัดช็อต ฟิลเตอร์ รีทัชหน้า วิกเนตต์ และตรวจ draft file",
        "prompt": "ใช้สกิล capcut-edit แต่งคลิปใน CapCut ใส่ฟิลเตอร์ รีทัช และวิกเนตต์แบบเดิม",
    },
    "capcut-edit-jianying": {
        "cat": "core",
        "thai": "อ่านและแก้ไขไฟล์โปรเจกต์ CapCut / JianYing (draft_content.json) โดยตรง — ซับไตเติล ไทม์มิ่ง ความเร็ว เสียง แอนิเมชัน และตัดคลิปยาวเป็นสั้น",
        "prompt": "ใช้สกิล capcut-edit-jianying แก้ไขซับไตเติลและไทม์ไลน์ในโปรเจกต์ CapCut นี้",
    },
    "product-motion-styles": {
        "cat": "core",
        "thai": "คลัง 4 สไตล์โมชั่นรีวิวสินค้า 9:16 (Dark Glass Bento, Editorial Magazine, Kinetic Typography, Interactive UI) สำหรับเอาไปวางลง CapCut พากย์เสียง",
        "prompt": "ใช้สกิล product-motion-styles ทำคลิปโมชั่นสินค้า 9:16 สไตล์ Dark Glass Bento",
    },
    "doorless-explainer-video": {
        "cat": "core",
        "thai": "สร้างคลิป 3D & แอนิเมชันสไตล์ช่อง YouTube ดังกว่า 132 แบบ (Vox, Kurzgesagt, Fern, 3Blue1Brown, Johnny Harris, LEMMiNO) ด้วย Three.js/Canvas ฟรี 100%",
        "prompt": "ใช้สกิล doorless-explainer-video สร้างคลิปอธิบาย 1080p สไตล์ Vox / Kurzgesagt เรื่อง...",
    },
    "animate": {
        "cat": "core",
        "thai": "สร้างแอนิเมชันสั้นด้วยโค้ด Canvas ไฟล์เดียวพร้อมดนตรีสังเคราะห์ มีหลายสไตล์ (cut paper, crosshatch ink, riso print, sketchbook, pixel art, isometric)",
        "prompt": "ใช้สกิล animate สร้างคลิปแอนิเมชันสั้นสไตล์ sketchbook อธิบายเรื่อง...",
    },
    "scroll-craft": {
        "cat": "core",
        "thai": "สร้างเว็บ Landing Page แบบเลื่อนจอเล่าเรื่อง (Scrollytelling / Apple-style Hero) แยกเลเยอร์ลึกและปรับคอมโพสสำหรับมือถือโดยเฉพาะ",
        "prompt": "ใช้สกิล scroll-craft สร้างหน้าเว็บ scrollytelling พรีเมียมสำหรับแบรนด์...",
    },
    "cinematic-scroll-site": {
        "cat": "core",
        "thai": "ถอดแบบวิดีโอเว็บเลื่อนจอระดับภาพยนตร์ (curtain reveal, zoom-through, blueprint draw) แล้วสร้างใหม่ให้สินค้าของคุณ",
        "prompt": "ใช้สกิล cinematic-scroll-site ถอดแบบและสร้างเว็บเลื่อนจอสำหรับสินค้านี้",
    },
    "humanizer": {
        "cat": "core",
        "thai": "เกลาข้อความภาษาเขียนให้เป็นธรรมชาติเหมือนคนเขียนจริง ตัดสำนวน AI ฟุ่มเฟือย โดยไม่เปลี่ยนความหมายเดิม",
        "prompt": "ใช้สกิล humanizer เกลาข้อความนี้ให้อ่านลื่นเป็นธรรมชาติเหมือนคนเขียนจริง",
    },
    "rex": {
        "cat": "core",
        "thai": "สั่งงาน Rex CLI เพื่อจัดการเซสชัน เปิดแท็บ จัดหน้าต่างเทอร์มินัล รันคำสั่ง และดูผลลัพธ์จากแอปที่เชื่อมต่อ",
        "prompt": "ใช้สกิล rex เปิดแท็บและรันคำสั่งในเซสชัน Rex",
    },
    "zernio-publish": {
        "cat": "core",
        "thai": "โพสต์ ตั้งเวลา หรือบันทึก Draft คลิปวิดีโอไปยัง Instagram, TikTok และ YouTube Shorts ผ่าน Zernio",
        "prompt": "ใช้สกิล zernio-publish ตั้งเวลาลงคลิปนี้บน TikTok และ Reels",
    },
    "hyperframes": {
        "cat": "motion",
        "thai": "คู่มือหลักในการสร้าง อนิเมต และเรนเดอร์วิดีโอทุกชนิดจาก HTML ด้วย HyperFrames (Launch film, Explainer, คลิปแนวตั้ง, ซับ, กราฟ)",
        "prompt": "ใช้สกิล hyperframes สร้างและเรนเดอร์วิดีโอ MP4 จาก HTML เรื่อง...",
    },
    "hyperframes-registry": {
        "cat": "motion",
        "thai": "คลังบล็อก HyperFrames สำเร็จรูปกว่า 450 ชิ้น (Transitions, Overlays, Kinetic Type, CRT, Glitch, Charts, 3D Camera) ติดตั้งแก้ไขโค้ดได้ทันที",
        "prompt": "ใช้สกิล hyperframes-registry ค้นหาและติดตั้งบล็อกโมชั่นจากคลัง",
    },
    "ghost-editor": {
        "cat": "video",
        "thai": "ชุดเครื่องมือตัดต่อ Ghost Editor สำหรับทำคลิปสั้นและรีลอัตโนมัติพร้อมเอฟเฟกต์",
        "prompt": "ใช้สกิล ghost-editor ตัดต่อคลิปนี้เป็นรีลพร้อมเอฟเฟกต์",
    },
    "no-edit": {
        "cat": "dev",
        "thai": "โหมด No Edit — AI จะไม่แก้ไฟล์หรือลงมือทำอะไรเองจนกว่าคุณจะสั่งชัดเจนทุกขั้นตอน",
        "prompt": "/no-edit",
    },
    "morning": {
        "cat": "docs",
        "thai": "สรุปข่าวสาร ตารางงาน และแผนประจำวันเป็นหน้า HTML สรุปยามเช้า (Morning Brief)",
        "prompt": "/morning",
    },
}

CATEGORIES = [
    {"id": "all", "label": "ทั้งหมด", "icon": "📚", "desc": "รวมทุกสกิลที่ติดตั้งไว้บนเครื่องนี้"},
    {"id": "core", "label": "สกิลหลัก & ส่วนตัว", "icon": "⭐", "desc": "สกิลเรือธงของ Sakdinan (ai100dohype, shopee100ai, tiktok, CapCut, Animate, Scroll Craft)"},
    {"id": "video", "label": "ตัดต่อ & คลิปสั้น", "icon": "🎬", "desc": "ตัดต่อวิดีโอ, คลิปสั้น, B-roll, พากย์/แปลเสียง, โพสต์ลงโซเชียล และ FFmpeg"},
    {"id": "motion", "label": "Motion, Remotion & GSAP", "icon": "✨", "desc": "HyperFrames, Remotion, GSAP, Kinetic Typography, ซับไตเติล และกราฟเคลื่อนไหว"},
    {"id": "explainer", "label": "Explainer & สไตล์ช่องดัง", "icon": "🎞️", "desc": "เทมเพลต Explainer สไตล์ช่อง YouTube ดัง (Vox, Kurzgesagt, 3D, Noir, Music Video)"},
    {"id": "3d", "label": "Three.js, 3D & Shaders", "icon": "🧊", "desc": "งาน 3D WebGL/WebGPU, GLSL Shaders, Particle Systems และ Generative Art"},
    {"id": "design", "label": "ออกแบบ, UI & Canva", "icon": "🎨", "desc": "Canva ครบชุด, Figma, Frontend Design, โปสเตอร์, แบรนด์ และสร้างภาพ"},
    {"id": "docs", "label": "Google Workspace & เอกสาร", "icon": "📄", "desc": "Gmail, Calendar, Drive, Docs, Sheets, PDF, Word, PowerPoint, Excel"},
    {"id": "dev", "label": "Dev, Debug & Superpowers", "icon": "🛠️", "desc": "วางแผนงาน, TDD, Debug, Chrome DevTools, สร้างสกิล และวิจัยเชิงลึก"},
]


def classify_skill(skill_id: str, src: str, desc: str) -> str:
    if skill_id in FEATURED_META:
        return FEATURED_META[skill_id]["cat"]
    low = skill_id.lower()
    if src == "personal":
        return "core"
    if src == "canva" or low.startswith("canva-") or low in {
        "figma", "frontend-design", "canvas-design", "brand-guidelines",
        "theme-factory", "codex-images", "slideshow",
    }:
        return "design"
    if src == "google" or low in {"docx", "pdf", "pptx", "xlsx", "morning"}:
        return "docs"
    if src in {"superpowers", "chrome-devtools"} or low in {
        "skill-creator", "deep-research", "grill-me", "no-edit", "rex",
    }:
        return "dev"
    if low.startswith("explainer-") or low.endswith("-music-video") or low in {
        "vox", "x-posts-news-reel", "repo-launch-video",
    }:
        return "explainer"
    if low.startswith("threejs-") or low in {
        "shader-glsl", "particle-system", "algorithmic-art",
    }:
        return "3d"
    if (
        low.startswith("remotion-")
        or low.startswith("gsap-")
        or low.startswith("hyperframes")
        or low in {
            "animated-infographic", "animation-principles", "caption-animation",
            "captions-overlay", "chart-animation", "color-motion", "countdown-video",
            "cut-the-curve", "javascript-animation", "kinetic-typography",
            "lower-thirds", "motion-art-direction", "motion-background",
            "motion-doctrine", "orbit-card", "seam-craft", "shot-composition",
            "video-shotcraft", "claude-code-skill-creatomate",
        }
    ):
        return "motion"
    if low in {
        "beat-sync-editing", "broll", "capcut-edit", "capcut-edit-jianying",
        "claude-awesome-video-creation", "clips", "editing", "ffmpeg-skill",
        "ghost-editor", "insta-audit", "kinetic-talking-head", "media-use",
        "outliers", "pourquoi-acheter-editing-ia-pro", "publish",
        "short-editing", "short-form-video", "short-translate",
        "short-video-distribution", "steal", "studio-script", "studio-setup",
        "talking-head-b-roll", "tiktok-team", "tiktok-workflow",
        "vertical-reels", "video-editing", "video-use", "watch", "youtube-editing",
    }:
        return "video"
    # Fallback heuristics by description
    d = desc.lower()
    if "three.js" in d or "shader" in d or "webgl" in d:
        return "3d"
    if "remotion" in d or "hyperframes" in d or "gsap" in d or "animation" in d:
        return "motion"
    if "video" in d or "capcut" in d or "tiktok" in d or "reel" in d or "ffmpeg" in d:
        return "video"
    return "dev"


def parse_frontmatter(raw: str):
    """Parse YAML-ish frontmatter cleanly without requiring PyYAML."""
    meta = {}
    body = raw
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n?", raw, re.S)
    if not m:
        return meta, body
    fm = m.group(1)
    body = raw[m.end():].lstrip("\n")

    lines = fm.splitlines()
    current_key = None
    buf = []

    def flush():
        nonlocal current_key, buf
        if current_key is not None:
            val = "\n".join(buf).strip()
            if (val.startswith('"') and val.endswith('"')) or (val.startswith("'") and val.endswith("'")):
                val = val[1:-1]
            meta[current_key] = re.sub(r"\s+", " ", val).strip()
        current_key = None
        buf = []

    for line in lines:
        km = re.match(r"^([A-Za-z0-9_-]+)\s*:\s*(.*)$", line)
        if km and not line.startswith(" ") and not line.startswith("\t"):
            flush()
            current_key = km.group(1).strip().lower()
            rest = km.group(2).strip()
            if rest in (">", "|", ">-", "|-"):
                buf = []
            else:
                buf = [rest]
        elif current_key is not None:
            buf.append(line.strip())
    flush()
    return meta, body


def extract_triggers(skill_id: str, desc: str) -> list:
    triggers = [f"/{skill_id}"]
    # Find quoted phrases after "says", "asks", "Use when"
    for q in re.findall(r'"([^"]{2,48})"', desc):
        q_clean = q.strip()
        if q_clean and q_clean not in triggers and not q_clean.startswith("http"):
            triggers.append(q_clean)
        if len(triggers) >= 6:
            break
    return triggers


def extract_headings(markdown: str) -> list:
    headings = []
    in_code = False
    for line in markdown.splitlines():
        if line.strip().startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        m = re.match(r"^(#{1,3})\s+(.+?)\s*$", line)
        if m:
            level = len(m.group(1))
            text = re.sub(r"[`*_~]", "", m.group(2)).strip()
            slug = re.sub(r"[^\w\u0E00-\u0E7F-]+", "-", text.lower()).strip("-")
            if text and len(headings) < 28:
                headings.append({"level": level, "text": text, "id": slug or f"h-{len(headings)}"})
    return headings


def list_subfiles(skill_dir: str) -> list:
    out = []
    for root, dirs, files in os.walk(skill_dir):
        dirs[:] = [d for d in sorted(dirs) if not d.startswith(".") and d != "node_modules" and d != "__pycache__"]
        for fn in sorted(files):
            if fn.startswith(".") or fn == "SKILL.md":
                continue
            rel = os.path.relpath(os.path.join(root, fn), skill_dir)
            out.append(rel)
            if len(out) >= 30:
                return out
    return out


def build():
    seen = {}
    for src_id, src_label, root_dir in SKILL_ROOTS:
        if not os.path.isdir(root_dir):
            continue
        for entry in sorted(os.listdir(root_dir)):
            if entry.startswith("."):
                continue
            skill_dir = os.path.join(root_dir, entry)
            skill_md = os.path.join(skill_dir, "SKILL.md")
            if not os.path.isfile(skill_md):
                continue
            if entry in seen:
                continue

            try:
                raw = open(skill_md, "r", encoding="utf-8", errors="replace").read()
            except Exception:
                continue

            meta, body = parse_frontmatter(raw)
            name = meta.get("name") or entry
            desc = meta.get("description") or ""
            cat = classify_skill(entry, src_id, desc)
            fmeta = FEATURED_META.get(entry, {})
            tcat = THAI_CATALOG.get(entry)
            if tcat:
                title_th, what_th, when_th, sample_prompt, preview_type, accent, preview_caption = tcat
            else:
                title_th = name
                what_th = fmeta.get("thai", "") or desc
                when_th = ""
                sample_prompt = fmeta.get("prompt") or f"ใช้สกิล {entry} ช่วยทำ..."
                preview_type = "workflow"
                accent = "#2563eb"
                preview_caption = entry
            triggers = extract_triggers(entry, desc)
            headings = extract_headings(body)
            subfiles = list_subfiles(skill_dir)
            mtime = datetime.fromtimestamp(os.path.getmtime(skill_md)).strftime("%Y-%m-%d")

            seen[entry] = {
                "id": entry,
                "name": name,
                "titleTh": title_th,
                "category": cat,
                "source": src_label,
                "sourceId": src_id,
                "featured": entry in FEATURED_META or src_id == "personal",
                "thaiSummary": what_th,
                "whenTh": when_th,
                "description": desc,
                "triggers": triggers,
                "samplePrompt": sample_prompt,
                "previewType": preview_type,
                "accent": accent,
                "previewCaption": preview_caption,
                "headings": headings,
                "files": subfiles,
                "path": os.path.realpath(skill_md),
                "updatedAt": mtime,
                "lineCount": len(raw.splitlines()),
                "markdown": body,
            }

    # Sort: featured core first, then alphabetical by id
    cat_order = {c["id"]: i for i, c in enumerate(CATEGORIES)}
    skills = sorted(
        seen.values(),
        key=lambda s: (
            0 if s["featured"] else 1,
            cat_order.get(s["category"], 99),
            s["id"].lower(),
        ),
    )

    manuals_dir = os.path.join(OUTPUT_DIR, "manuals")
    os.makedirs(manuals_dir, exist_ok=True)
    index_skills = []
    for s in skills:
        md_body = s["markdown"]
        with open(os.path.join(manuals_dir, f"{s['id']}.md"), "w", encoding="utf-8") as mf:
            mf.write(md_body)
        entry_copy = {k: v for k, v in s.items() if k != "markdown"}
        index_skills.append(entry_copy)

    payload = {
        "generatedAt": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "totalCount": len(index_skills),
        "categories": CATEGORIES,
        "skills": index_skills,
    }

    out_path = os.path.join(OUTPUT_DIR, "skills-index.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, separators=(",", ":"))

    old_mono = os.path.join(OUTPUT_DIR, "skills-data.json")
    if os.path.exists(old_mono):
        os.remove(old_mono)

    # Copy LINESeedTH font if available so site is 100% self-contained
    font_src = "/Users/dovyqwe/motion-picker/fonts/LINESeedSansTH_A_Bd.otf"
    font_dst_dir = os.path.join(OUTPUT_DIR, "fonts")
    if os.path.isfile(font_src):
        os.makedirs(font_dst_dir, exist_ok=True)
        shutil.copy2(font_src, os.path.join(font_dst_dir, "LINESeedSansTH_A_Bd.otf"))

    # Create .nojekyll for GitHub Pages
    open(os.path.join(OUTPUT_DIR, ".nojekyll"), "a").close()

    size_kb = os.path.getsize(out_path) / 1024
    missing_th = [s["id"] for s in index_skills if s["id"] not in THAI_CATALOG]
    print(f"Generated {out_path} ({size_kb:.1f} KB) + {len(index_skills)} manuals in manuals/.")
    print(f"Thai catalog coverage: {len(index_skills) - len(missing_th)}/{len(index_skills)} (missing: {missing_th})")
    counts = {}
    for s in index_skills:
        counts[s["category"]] = counts.get(s["category"], 0) + 1
    for c in CATEGORIES:
        if c["id"] != "all":
            print(f"  {c['icon']} {c['label']}: {counts.get(c['id'], 0)}")


if __name__ == "__main__":
    build()
