# Priyadarshi Edutech Current Affairs Portal (v7 Complete)

![Modules](https://img.shields.io/badge/Modules-98_Tests_+_98_PDFs-1e3a8a?style=flat-square)
![Question Bank](https://img.shields.io/badge/Question_Bank-2,450+_MCQs-0f766e?style=flat-square)
![Exam Tools](https://img.shields.io/badge/Exam_Tools-OMR_Print_+_Time_Traps_+_Rapid_Fire-b91c1c?style=flat-square)
![Auto-Sync](https://img.shields.io/badge/GitHub_Actions_+_Cloud_Sync-Ready-15803d?style=flat-square)

A complete, zero-backend, static UPSC & BPSC Prelims preparation portal under **PRIYADARSHI EDUTECH — रुक जाना नहीं**, combining **98 Current Affairs Quizzes (2,450 MCQs)**, **98 Searchable Annotated PDFs**, a **Random Mock Builder with OMR Print & Time-Trap Detector**, **5-Minute Rapid-Fire Mode**, **Master Notes & Starred Pages Hub**, **Direct Wrong / Skipped / Bookmarked Vault**, **Exam Countdown & Daily Goals**, **Spaced Repetition**, **Free Cloud Sync**, and **Master Reset**.

---

## Complete Feature Suite (v7)

### 1. Exam-Hall Mock Builder, Time-Trap Detector & Printable OMR (`mock.html`)
- **Per-Question Time Tracker ("Time-Trap Detector")**: Records exact seconds spent on each question, computes Average Speed (`sec/Q`), flags slow+wrong Time-Traps (`≥60s & Wrong`), and provides a dedicated review filter.
- **🖨 Printable Question Paper + Blank OMR Sheet (A4)**: Export any custom 25 / 50 / 100 / 150-Q mock as a clean A4 Question Paper + Blank 4-Column OMR Bubble Sheet + Self-Check Answer Key.
- **🩺 1-Click "Fix My Weakest Subject" Drill**: Auto-detects your lowest-accuracy subject and launches a targeted 25-Q drill prioritizing wrong, skipped, and unattempted MCQs.
- **🎯 Direct Wrong / Skipped / Bookmarked Vault + 🔒 Strict Exam Mode + 📈 Visual Score Trend Graph**.
- **🏆 Per-Test Best Score Badges**: Completing a single test in Tracked Mode saves your best % right on the homepage card.

### 2. 5-Minute Rapid-Fire / One-Liner Revision (`rapid.html`)
- Fast keyboard-friendly flash/swipe revision (`Space` to reveal, `←/→` navigate, `B` bookmark, `F` save to Flashcards) across all 2,450+ MCQs (auto-includes future 2025 / 2026_99+ questions).
- Includes **5:00 Sprint Timer**, **One-Liner Mode**, and **8s Auto-Slide** mode.

### 3. Master "My Notes, Starred Pages & Flashcards" Hub (`notes.html`)
- Aggregates every **Sticky Note**, **Added/Edited Text**, **Starred PDF Page**, and **Flashcard** across all 98 PDFs in one searchable hub with 1-click **Jump to PDF Page** and **🖨 Print / Save Clean A4 Notes PDF**.

### 4. Pro PDF Reader & Annotator (`reader.html`)
- Selectable Text + 1-Click Flashcard, **🔊 Audio Read-Aloud (TTS 0.85x–2x)**, **🗂 Page Thumbnails & ★ Star Page**, Highlight, **Always-Straight H/V Underline**, Pen, Text, Edit Text, Sticky Notes, Insert Image, Move, Eraser, Undo/Redo, **Download Clean & Annotated PDF**, and **Split-Screen (PDF + Quiz)**.

### 5. Exam Countdown, Daily Goals, Spaced Repetition, Cloud Sync & Master Reset (`index.html`)
- **🎯 Exam Countdown + Daily Goal Bars** (editable target exam date + daily PDFs & MCQs quota).
- **🔔 Spaced Repetition (3 → 7 → 21 days)**, **⏱ Pomodoro Timer**, **🟩 84-Day Study Streak Heatmap**, **🔍 Global All-PDF Content Search**, **☁ Private GitHub Gist Cloud Sync**, and **🧨 2-Step Complete Website Master Reset**.

---

## Repository Structure

```text
.
├── .github/workflows/update-catalog.yml   # Auto-updates catalog, question bank & PDF search on push
├── index.html                             # Main Portal, Exam Countdown, Vault, Global PDF Search & Reset
├── mock.html                              # Random Mock Builder, Time-Trap Detector, OMR Print & Vault
├── rapid.html                             # 5-Minute Rapid-Fire & One-Liner Revision Mode
├── notes.html                             # Master Hub for All PDF Notes, Starred Pages & Flashcards
├── reader.html                            # Built-in PDF Reader, Annotator, TTS & Split-Screen
├── quizzes.json / quizzes-data.js         # Auto-generated catalog
├── questions-bank.js                      # Auto-generated Master MCQ Bank (2,450+ MCQs)
├── search-index.js                        # Auto-generated Global All-PDF Search Index
├── update_quizzes.py                      # Local/CI auto-indexer script
├── Start_Local_Server.bat                 # 1-click Windows offline server (Python + PowerShell fallback)
├── CNAME.example                          # Rename to CNAME for custom subdomain on GitHub Pages
├── manifest.json / sw.js / favicon.svg    # Installable PWA app support
├── Quizes/                                # 2026_01.html .. 2026_98.html (+ future 2025 / 2026_99+)
└── PDFs/                                  # 2026_01.pdf  .. 2026_98.pdf  (+ future 2025 / 2026_99+)
```
