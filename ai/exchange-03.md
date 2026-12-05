---
id: 3
date: 2026-12-06
tool: ChatGPT
model: GPT-6.2
stage: testing
---
## Prompt summary
The student supplied the requested Version 3 export for independent browser regression checks. The preceding assistant instruction was to send the latest ZIP, after which testing and review documentation would be prepared.

## Exact prompt
The actual user turn contained **no typed text**. It consisted of the attached file `project-bolt-sb1-77qodecm (2).zip`. This is an attachment-based exchange; no artificial textual prompt has been reconstructed. The relevant preceding instruction was: “**Отправь только последний ZIP.** Дополнительные скриншоты пока не нужны.”

## Complete response
Original visible final response transcribed below, with cards and progress graphics rendered as ordinary text and the original downloadable artifact identified by filename. The live progress commentary is separately reproduced here for provenance:

- Проверю последнюю версию исходников, переключение языков и навигацию. Затем соберу результаты для Task 06 и Task 07, не расходуя токены Bolt.
- Архив содержит именно третью версию. Сейчас проверяю её в Chromium на ширине 375, 1024, 1320 и 1440 px. Отдельно отмечу обязательные проверки, которые нельзя подтвердить до публикации или без второго человека.
- Оба исправления подтвердились: на шести проверенных ширинах логотип не перекрывается, меню закрывается при переходе на мобильный экран. Нашёл небольшую недоработку доступности: название области навигации для экранных дикторов остаётся английским. Включу её в отчёт отдельно.

### Final response

**ZIP третьей версии проверен.** Оба основных бага исправлены. Повторно отправлять промпты в Bolt для их исправления не нужно.

# Этап 7 — Task 06: Testing, Security and Quality

Я дополнительно проверил исходники в Chromium 144.

- Ключи перевода: 38/38. В каждом из трёх языков.
- Разделы сайта: 8/8.
- Ошибки JavaScript: 0. При проверенных действиях.
- Размер исходных файлов: 23,4 КБ. Лимит по плану — 500 КБ.

| Проверка | Результат |
|---|---|
| English / Russian / Kazakh | PASS |
| Desktop Navigation | PASS |
| Mobile Navigation | PASS |
| Ширина 375, 440, 1024, 1319, 1320 и 1440 px | PASS |
| Закрытие меню при прокрутке | PASS |
| Закрытие меню при выборе раздела | PASS |
| Закрытие меню через Escape | PASS |
| Управление клавиатурой | PASS — проверенные действия |
| Наложение текста на логотип | PASS |
| Переход Desktop → Mobile | PASS |
| Название навигации для экранных дикторов | Требуется перевод |
| Contact Link | Пока отсутствует |
| HTTPS и опубликованный сайт | Предстоит проверить |

Браузерные проверки выполнены с локальным содержимым HTML, CSS и JavaScript, загруженным непосредственно в Chromium. Проверка реального хостинга и сетевой загрузки файлов ещё не проводилась.

## 1. Скачай подготовленные файлы

**Скачать TSIS — Task 06 и Task 07** [original attachment: TSIS_Task06_07_Verification.zip]

В архиве:

- docs/ — 04_testing.md, 05_ai_review.md, tests.csv
- evidence/ — Скриншоты тестирования; Результаты браузерных проверок JSON; Скрипт автоматического тестирования; Первоначальный промпт; Первая версия исходников
- ai/ — exchange-02.md, exchange-04.md, exchange-05.md

Подготовлены 20 тестовых сценариев, покрывающих все 14 Acceptance Criteria, и таблица AI Review с тремя принятыми, одним исправленным и одним отклонённым предложением.

Незавершённые проверки и недостающие полные ответы Bolt отмечены в документах. Выдуманных результатов нет.

## 2. Загрузи третью версию сайта в GitHub

Перенеси четыре файла из последнего ZIP Bolt в папку `tsis01-StudentID/src/` с заменой.

В терминале MacBook выполни:

```bash
git add src/
git commit -m "Fix responsive navigation and viewport synchronization"
git push
```

## 3. Загрузи документацию

Распакуй мой новый архив. Перенеси содержимое папок `docs` и `ai` в соответствующие папки основного проекта. Не удаляй предыдущие документы.

Проверь скриншоты и документы на наличие личных данных перед загрузкой в публичный репозиторий.

```bash
git add docs/04_testing.md docs/tests.csv docs/05_ai_review.md docs/evidence/ ai/
git status
git commit -m "Task 06 and 07: Record testing and AI code review"
git push
```

## 4. Обязательное ручное тестирование

Преподаватель требует провести тестирование хотя бы с одним другим человеком. Попроси друга открыть сайт, переключить язык, открыть и закрыть мобильное меню и перейти в другой раздел. Запиши его реальные замечания — имя друга не нужно.

Также для Task 07 потребуется дополнить записи полными текстами AI-обменов.

## 5. Текущий прогресс

1. GitHub Repository & First Commit — completed provisionally
2. Task 01 — Requirements and Agile Plan — completed provisionally
3. Task 02 — Content, Privacy and Ethics — completed provisionally
4. Task 03 — Software Design and UML — completed provisionally
5. Task 04 — Vibe-Coded Implementation — completed provisionally
6. Task 05 — Three-Language Experience — completed provisionally
7. Task 06 — Testing, Security and Quality — in progress
8. Task 07 — AI Workflow and Code Review — in progress
9. Task 08 — InfinityFree Deployment — pending
10. Final Report and Presentation — pending
11. GitHub Release v1.0 — pending
12. Microsoft Forms Submission — pending

6 из 12 этапов пройдены предварительно, ещё 2 в процессе.

**Сейчас отправь скриншот GitHub с новыми коммитами.** После этого закончим оставшиеся проверки и перейдём к InfinityFree.

Расход токенов Bolt: **0**.

## Output used
Version 3 regression observations, test CSV, browser evidence and preliminary AI review. The testing scope was isolated local Chromium, not HTTP delivery or live HTTPS.

## Problems found
The navigation landmark label was not localized; the approved Contact link was not yet present. The test suite did not establish complete accessibility, live networking or independent peer results at that point.

## Changes made
The findings were carried into Version 4, where the student approved the GitHub link and requested translated accessible navigation labels. Version 4 was independently retested (40/40 recorded observations); that is later evidence, not part of the original Version 3 result.

## Verification sources
docs/evidence/v3-browser-check.py; docs/evidence/v3-browser-results.json; docs/evidence/v3-static-checks.txt; docs/04_testing.md; docs/tests.csv; docs/evidence/v4-browser-results.json; ai/exchange-07.md. Version 3: 34 of 35 recorded observations passed, as documented in the testing report.
