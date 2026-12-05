---
id: 1
date: 2026-12-05
tool: ChatGPT
model: GPT-6.2
stage: planning
---
## Prompt summary
Start the assignment step by step, follow all criteria, collect screenshots and begin with the repository and planning rather than immediately generating code. Context already supplied: course TSIS ZIP, submission guide, repository template and form screenshots.

## Exact prompt

```text
Так, теперь будем начинать всё сначала, потихоньку, потихоньку. Короче, надо сделать всё. Прям по критериям, всё, что нужно. Мы должны сделать. Ты что? С чего начнём? Всё скажи пошагово. Я тебе отвечу, ты задаешь вопрос, отвечу, там так-так. Нужны скрины, скажешь, сделаем так-так, короче
```

## Complete response
Original visible ChatGPT response, transcribed in Markdown; interface cards, copy buttons, progress indicators and checkboxes are represented as ordinary text. No hidden reasoning is included. Original language retained.

Начинаем с нуля и строго по критериям преподавателя. Работаем так же, как с предыдущими Assignment: я говорю, куда заходить, что нажимать, какой код или промпт вставлять и какой скриншот делать. Ты отправляешь результат, я проверяю, и только потом переходим дальше.

Все документы будем оформлять на английском, а инструкции я буду объяснять на русском. Токены Bolt будем экономить.

## Общий план TSIS 01

TSIS 01 — Progress: 0/12

1. Создание GitHub Repository
2. Requirements and Agile Plan
3. Content, Privacy and Ethics
4. Software Design and UML
5. Создание сайта в Bolt.new
6. Поддержка трёх языков
7. Testing, Security and Quality
8. AI Workflow and Agentic Code Review
9. Публикация на InfinityFree
10. Финальный отчёт и презентация
11. GitHub Release v1.0
12. Сдача через Microsoft Forms

# Этап 1. Создание GitHub Repository

По Submission Guide преподаватель требует создать публичный репозиторий из предоставленного шаблона **в самом начале работы** и регулярно сохранять изменения отдельными коммитами.

Поэтому пока Bolt не открываем.

### Шаг 1. Зайди на GitHub

Открой [github.com/new](https://github.com/new).

### Шаг 2. Заполни настройки репозитория

Create a new repository

Repository name: `tsis01-24B031028`

Description: TSIS 01 — Vibe-Coded Personal Website

Public — Обязательное требование преподавателя

Private (not selected)

Add README: OFF

Add .gitignore: None

Add license: None

Create repository

README пока не добавляй, поскольку он уже есть в шаблоне преподавателя. В публичный репозиторий не будем загружать лишние персональные данные, пароли или ключи доступа.

### Шаг 3. Сделай скриншот №1

Нажми **Create repository**. Когда откроется новый репозиторий, сделай скриншот через `Command + Shift + 4`.

На скриншоте должны быть видны название репозитория, статус Public и адресная строка браузера.

### Шаг 4. Подготовь шаблон

В Finder открой распакованную папку `Soft TSIS` и найди внутри неё:

**tsis01-template 1.zip**

Оригинальный шаблон преподавателя

Дважды нажми на архив, чтобы распаковать его. Пока ничего внутри не изменяй и не загружай.

---

**Сейчас от тебя нужно только:**

- [ ] Создать репозиторий.
- [ ] Распаковать шаблон преподавателя.
- [ ] Отправить мне скриншот №1.

После этого перейдём к загрузке шаблона через терминал, сделаем первый commit и начнём Task 01. Тогда я задам тебе вопросы о содержании персонального сайта.

**Расход токенов Bolt на данном этапе: 0.**

## Output used
The staged plan, official template, early repository initialization and subsequent requirements/design documents. This exchange records the planning decision, not the later implementation.

## Problems found
The first later attempt to rename an empty Git branch failed; the initial commit had to be created first. SSH authentication also required configuration. No teacher checkpoint approval follows from the planning response.

## Changes made
Student created the repository, configured SSH, initialized the official template and made the first commit. The requirements and design were committed separately before the initial Bolt implementation.

## Verification sources
Repository history (initial template commit 1bd29c2); docs/01_requirements.md; docs/requirements.csv; docs/03_design.md; docs/08_checkpoints.md. Repository setup was confirmed in the conversation screenshots; teacher approval was not confirmed.
