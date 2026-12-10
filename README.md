# KuRemote

โปรแกรมรีโมทเดสก์ท็อปส่วนตัว ใช้แทน AnyDesk ได้ ทำงานผ่านเซิร์ฟเวอร์ของเราเอง ไม่ผ่านบริษัทใด

KuRemote สร้างจาก [RustDesk](https://github.com/rustdesk/rustdesk) ซึ่งเป็นโอเพนซอร์ส (AGPL-3.0) โดยเปลี่ยนชื่อ ไอคอน และฝังที่อยู่เซิร์ฟเวอร์ของเราไว้ในตัวโปรแกรม เปิดแล้วใช้ได้ทันที ไม่ต้องตั้งค่า

| เครื่อง | ไฟล์ |
|---|---|
| Windows 10/11 (64 บิต) | `KuRemote-windows-x64.exe` ไฟล์เดียว เปิดใช้ได้เลย หรือกดติดตั้งในโปรแกรม |
| Android (มือถือรุ่นใหม่ทั่วไป) | `KuRemote-android-arm64.apk` |

ดาวน์โหลดได้ที่หน้า **Releases → nightly** ของ repo นี้

---

## ตั้งค่าครั้งแรก (ทำครั้งเดียว)

### 1. ตั้งเซิร์ฟเวอร์

ต้องมีเครื่องเซิร์ฟเวอร์ Linux (Ubuntu) ที่มี IP สาธารณะ 1 เครื่อง เช่น VPS เดือนละ 100–200 บาท หรือ Oracle Cloud แบบฟรี

เข้าเครื่องเซิร์ฟเวอร์ด้วย SSH แล้วรัน:

```bash
curl -fsSL https://raw.githubusercontent.com/tragool-c/KuRemote/main/server/install.sh | sudo bash
```

สคริปต์จะติดตั้ง Docker เปิดเซิร์ฟเวอร์ และแสดงค่า 2 ค่าตอนจบ:

```
 KUREMOTE_SERVER = 203.0.113.10
 KUREMOTE_KEY    = AbCd...=
```

> ถ้าผู้ให้บริการคลาวด์มีไฟร์วอลล์ของตัวเอง (Oracle, AWS, Google Cloud ฯลฯ) ต้องเปิดพอร์ต **TCP 21115–21117** และ **UDP 21116** ในหน้าเว็บของผู้ให้บริการด้วย
>
> สำรองไฟล์ `/opt/kuremote-server/data/id_ed25519` ไว้ และห้ามให้ใครเด็ดขาด ถ้ากุญแจหาย ต้อง build โปรแกรมใหม่

### 2. ใส่ค่าเซิร์ฟเวอร์ใน GitHub

ใน repo นี้ไปที่ **Settings → Secrets and variables → Actions → แท็บ Variables → New repository variable** แล้วเพิ่ม 2 ตัว:

| Name | Value |
|---|---|
| `KUREMOTE_SERVER` | IP หรือโดเมนของเซิร์ฟเวอร์ |
| `KUREMOTE_KEY` | กุญแจจากข้อ 1 |

### 3. สั่ง build

ไปที่ **Actions → Build KuRemote → Run workflow** (หรือ push โค้ดใหม่) รอประมาณ 1 ชั่วโมง แล้วไฟล์จะขึ้นที่ **Releases → nightly**

---

## วิธีใช้

- **เครื่องที่จะถูกควบคุม:** เปิด KuRemote จะเห็น **ID** และ **รหัสผ่าน** ถ้าจะเข้าได้ตลอดโดยไม่ต้องมีคนกดรับ ให้กด **ติดตั้ง** และตั้ง **รหัสผ่านถาวร** ในหน้าตั้งค่า
- **เครื่องที่ใช้ควบคุม:** เปิด KuRemote ใส่ ID ของอีกเครื่อง แล้วใส่รหัสผ่าน
- บน Android ถ้าจะให้คนอื่นควบคุมมือถือ ต้องอนุญาต "การเข้าถึง (Accessibility)" และ "บันทึกหน้าจอ" ตามที่แอปถาม

## ให้คนอื่นใช้ KuRemote

repo นี้เป็นสาธารณะ ทุกคนดาวน์โหลดโปรแกรมและซอร์สโค้ดได้ แบ่งให้คนอื่นใช้ได้ 2 แบบ:

**แบบที่ 1: ใช้เซิร์ฟเวอร์ของเรา** ส่งลิงก์หน้า Releases ให้เขาดาวน์โหลดได้เลย
- ทุกคนที่ใช้ไฟล์จากที่นี่จะต่อผ่านเซิร์ฟเวอร์ของเรา ถ้าต่อตรงไม่ได้ ข้อมูลภาพจะวิ่งผ่านเซิร์ฟเวอร์ ทำให้ใช้เน็ตของ VPS เพิ่มขึ้น
- ความปลอดภัยไม่ลดลง การเข้าเครื่องไหนต้องรู้ ID และรหัสผ่านของเครื่องนั้นเสมอ เซิร์ฟเวอร์ทำหน้าที่แค่จับคู่และส่งต่อข้อมูลที่เข้ารหัสแล้ว

**แบบที่ 2: ให้เขาใช้เซิร์ฟเวอร์ของตัวเอง** ไม่กินเน็ตของเรา
1. กด **Fork** repo นี้ไปที่บัญชี GitHub ของเขา
2. ตั้งเซิร์ฟเวอร์ตามข้อ 1 ด้านบน (เปลี่ยน `tragool-c/KuRemote` ในคำสั่งเป็นชื่อ repo ของเขา)
3. ใส่ `KUREMOTE_SERVER` กับ `KUREMOTE_KEY` ใน repo ของเขา แล้วเปิด **Actions → Build KuRemote → Run workflow**

ใครนำไปแก้ไขหรือแจกต่อ ต้องเปิดซอร์สโค้ดตามสัญญาอนุญาต AGPL-3.0 เหมือนกัน

### In English

KuRemote is a rebranded [RustDesk](https://github.com/rustdesk/rustdesk) that connects to a self-hosted server baked in at build time.
To run your own: fork this repository, start the server with `server/install.sh` on a Linux VPS,
set the repository variables `KUREMOTE_SERVER` (server address) and `KUREMOTE_KEY` (contents of `id_ed25519.pub`),
then run the **Build KuRemote** workflow. Windows x64 and Android arm64 builds appear under Releases → nightly. AGPL-3.0.

## แอป Android กับการอัปเดต

ตอนนี้แอป Android เซ็นด้วยกุญแจชั่วคราวที่สร้างใหม่ทุกครั้งที่ build จึงต้องถอนแอปเก่าก่อนลงตัวใหม่ ถ้าอยากอัปเดตทับได้เลย ให้สร้างกุญแจของตัวเองแล้วใส่เป็น **Secrets** ชื่อ `ANDROID_SIGNING_KEY`, `ANDROID_ALIAS`, `ANDROID_KEY_STORE_PASSWORD` และ `ANDROID_KEY_PASSWORD`

## โครงสร้าง

| ที่อยู่ | คืออะไร |
|---|---|
| `src/`, `libs/`, `flutter/` | ซอร์สโค้ดตัวโปรแกรม (จาก RustDesk) |
| `libs/hbb_common/src/config.rs` | ชื่อแอปและที่อยู่เซิร์ฟเวอร์ที่ฝังตอน build |
| `res/kuremote/make_icons.py` | สคริปต์วาดไอคอน KuRemote |
| `server/` | ไฟล์ติดตั้งเซิร์ฟเวอร์ |
| `.github/workflows/kuremote-build.yml` | ขั้นตอน build อัตโนมัติ |
| `docs/superpowers/specs/` | เอกสารออกแบบ |

## ลิขสิทธิ์

KuRemote เป็นงานดัดแปลงจาก RustDesk © Purslane Tech Pte. Ltd. และผู้ร่วมพัฒนา เผยแพร่ภายใต้ **GNU AGPL-3.0** (ดู [LICENCE](LICENCE)) ซอร์สโค้ดทั้งหมดรวมถึงส่วนที่แก้ไขต้องเปิดเผยตามเงื่อนไขนี้ README เดิมของ RustDesk อยู่ที่ [docs/README-RustDesk.md](docs/README-RustDesk.md)
