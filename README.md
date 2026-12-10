# KuRemote

โปรแกรมรีโมทเดสก์ท็อปฟรี ใช้แทน AnyDesk ได้ ดาวน์โหลดแล้วใช้ได้ทันที ไม่ต้องตั้งค่า ไม่ต้องจ่ายเงิน และไม่ต้องดูแลเซิร์ฟเวอร์

KuRemote สร้างจาก [RustDesk](https://github.com/rustdesk/rustdesk) ซึ่งเป็นโอเพนซอร์ส (AGPL-3.0) โดยเปลี่ยนชื่อและไอคอน ส่วนการเชื่อมต่อใช้เซิร์ฟเวอร์สาธารณะฟรีของ RustDesk

## ดาวน์โหลด

ไปที่ **[Releases → nightly](https://github.com/tragool-c/KuRemote/releases/tag/nightly)** แล้วเลือกไฟล์ตามเครื่อง:

| เครื่อง | ไฟล์ |
|---|---|
| Windows 10/11 (64 บิต) | `KuRemote-windows-x64.exe` |
| มือถือ Android | `KuRemote-android-arm64.apk` |

## ลงโปรแกรม

**Windows**
1. ดับเบิลคลิก `KuRemote-windows-x64.exe`
2. ถ้า Windows ขึ้นจอเตือนสีฟ้า ให้กด **More info → Run anyway** (ขึ้นเพราะโปรแกรมไม่มีลายเซ็นดิจิทัลที่ต้องซื้อ)
3. ถ้าจะใช้เครื่องนี้เป็น**เครื่องที่ถูกควบคุม**ตลอด ให้ทำเพิ่ม:
   - กด **ติดตั้ง** ในโปรแกรม (ต้องใช้สิทธิ์ Admin) เพื่อให้เปิดเองทุกครั้งที่เปิดเครื่อง
   - ไปที่ **ตั้งค่า → ความปลอดภัย → รหัสผ่านถาวร** แล้วตั้งรหัสที่ยาวและเดายาก จะเข้าได้โดยไม่ต้องมีคนกดรับ

**Android**
1. เปิดไฟล์ `KuRemote-android-arm64.apk` ถ้าระบบถาม ให้อนุญาต "ติดตั้งแอปจากแหล่งที่ไม่รู้จัก"
2. ถ้าใช้มือถือควบคุมคอมอย่างเดียว ไม่ต้องตั้งอะไรเพิ่ม

## ใช้งาน

1. ดู **ID** (ตัวเลข 9–10 หลัก) ที่หน้าแรกของ KuRemote บน**เครื่องที่จะถูกควบคุม**
2. บน**เครื่องที่ใช้ควบคุม** เปิด KuRemote พิมพ์ ID นั้น แล้วกด **เชื่อมต่อ**
3. ใส่**รหัสผ่าน** แล้วจะเห็นหน้าจออีกเครื่องและควบคุมได้ทันที

**บนมือถือ**
- แตะ = คลิก
- แตะค้าง = คลิกขวา
- ลากสองนิ้ว = เลื่อนจอ
- มีปุ่มคีย์บอร์ดด้านล่าง

นอกจากนี้ยังส่งไฟล์ แชท และสลับจอได้จากแถบเมนูด้านบน

ถ้าจะให้**มือถือถูกควบคุม** ให้กด "เริ่มบริการ" ในแอป แล้วอนุญาต "บันทึกหน้าจอ" และ "การเข้าถึง (Accessibility)"

## ข้อควรรู้

- **เซิร์ฟเวอร์ฟรีของ RustDesk:** ทำหน้าที่จับคู่เครื่องและส่งต่อข้อมูลที่เข้ารหัสไว้ตลอดทาง เซิร์ฟเวอร์อ่านหน้าจอเราไม่ได้ ถ้าสองเครื่องต่อกันตรง ๆ ได้จะเร็วมาก ถ้าต้องส่งผ่านเซิร์ฟเวอร์ ความเร็วอาจถูกจำกัดในช่วงที่คนใช้เยอะ บริการนี้ RustDesk ให้ฟรี และอาจเปลี่ยนเงื่อนไขได้ในอนาคต
- **ความปลอดภัย:** ใครรู้ ID กับรหัสผ่านก็เข้าเครื่องได้ จึงควรตั้งรหัสผ่านถาวรให้ยาว และห้ามบอกใคร
- **อัปเดตแอป Android:** แต่ละเวอร์ชันเซ็นด้วยกุญแจคนละชุด จึงต้องถอนแอปเก่าก่อนลงตัวใหม่
- **เครือข่ายบริษัท:** proxy หรือไฟร์วอลล์ของบริษัทอาจบล็อกการเชื่อมต่อ และการใช้โปรแกรมรีโมทกับเครื่องบริษัทควรขออนุญาตฝ่าย IT ก่อน

## ให้คนอื่นใช้

ส่งลิงก์หน้า Releases ให้ได้เลย ใช้ได้ฟรีเหมือนกัน การเข้าเครื่องใครก็ต้องรู้ ID และรหัสผ่านของเครื่องนั้น

## (ไม่บังคับ) ใช้เซิร์ฟเวอร์ของตัวเอง

ถ้าวันหนึ่งอยากได้ความเร็วเต็มที่ หรือไม่อยากพึ่งเซิร์ฟเวอร์ของ RustDesk ให้ตั้งเซิร์ฟเวอร์ของตัวเองได้ เช่น VPS เดือนละ 100–200 บาท หรือ Oracle Cloud แบบฟรี

1. เข้าเครื่องเซิร์ฟเวอร์ Linux (Ubuntu) ด้วย SSH แล้วรัน:
   ```bash
   curl -fsSL https://raw.githubusercontent.com/tragool-c/KuRemote/main/server/install.sh | sudo bash
   ```
   สคริปต์จะแสดงค่า `KUREMOTE_SERVER` และ `KUREMOTE_KEY` ตอนจบ ถ้าผู้ให้บริการคลาวด์มีไฟร์วอลล์ของตัวเอง ต้องเปิดพอร์ต TCP 21115–21117 และ UDP 21116 ด้วย
2. ใน GitHub ไปที่ **Settings → Secrets and variables → Actions → Variables** แล้วเพิ่ม `KUREMOTE_SERVER` และ `KUREMOTE_KEY`
3. ไปที่ **Actions → Build KuRemote → Run workflow** รอราว 40 นาที ไฟล์ใหม่จะขึ้นที่ Releases

ถ้าอยากให้แอป Android อัปเดตทับได้โดยไม่ต้องถอนก่อน ให้ใส่กุญแจเซ็นแอปของตัวเองเป็น **Secrets** ชื่อ `ANDROID_SIGNING_KEY`, `ANDROID_ALIAS`, `ANDROID_KEY_STORE_PASSWORD` และ `ANDROID_KEY_PASSWORD`

## In English

KuRemote is a rebranded [RustDesk](https://github.com/rustdesk/rustdesk). Download it from Releases → nightly (Windows x64, Android arm64); it works out of the box through RustDesk's free public server.
To use your own server instead, run `server/install.sh` on a Linux VPS, set the repository variables `KUREMOTE_SERVER` and `KUREMOTE_KEY` (contents of `id_ed25519.pub`), and run the **Build KuRemote** workflow. AGPL-3.0.

## โครงสร้าง

| ที่อยู่ | คืออะไร |
|---|---|
| `src/`, `libs/`, `flutter/` | ซอร์สโค้ดตัวโปรแกรม (จาก RustDesk) |
| `libs/hbb_common/src/config.rs` | ชื่อแอปและเซิร์ฟเวอร์ที่ฝังตอน build |
| `res/kuremote/make_icons.py` | สคริปต์วาดไอคอน KuRemote |
| `server/` | ไฟล์ติดตั้งเซิร์ฟเวอร์ (ไม่บังคับ) |
| `.github/workflows/kuremote-build.yml` | ขั้นตอน build อัตโนมัติ |
| `docs/superpowers/specs/` | เอกสารออกแบบ |

## ลิขสิทธิ์

KuRemote เป็นงานดัดแปลงจาก RustDesk © Purslane Tech Pte. Ltd. และผู้ร่วมพัฒนา เผยแพร่ภายใต้ **GNU AGPL-3.0** (ดู [LICENCE](LICENCE)) ใครนำไปแก้ไขหรือแจกต่อต้องเปิดซอร์สโค้ดตามเงื่อนไขนี้ README เดิมของ RustDesk อยู่ที่ [docs/README-RustDesk.md](docs/README-RustDesk.md)
