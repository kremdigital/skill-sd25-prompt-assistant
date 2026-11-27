# Seedance 2.5 Prompt Assistant

Пять самостоятельных Agent Skills для создания, пошагового составления, разбора и диагностики промптов Seedance 2.5. Работают без обязательных зависимостей и не вызывают API генерации.

## Команды

| Команда | Назначение |
|---|---|
| `sd25-prompt-assistant` | Общий ассистент со всеми четырьмя режимами |
| `sd25-prompt` | Быстрый готовый промпт без интервью |
| `sd25-guide` | Пошаговое составление из шести этапов с сохранением ответов |
| `sd25-review` | Разбор и локальное исправление конкретного блока |
| `sd25-faq` | Ответы на вопросы и диагностика без нового полного промпта |

Каждая команда находится в отдельном slash-меню благодаря собственной папке и `SKILL.md`.

## Скачать

- Полный комплект: [sd25-prompt-suite.zip](sd25-prompt-suite.zip)
- Основной ассистент: [sd25-prompt-assistant.skill](sd25-prompt-assistant.skill)
- Быстрый промпт: [sd25-prompt.skill](sd25-prompt.skill)
- Пошаговый мастер: [sd25-guide.skill](sd25-guide.skill)
- Разбор блока: [sd25-review.skill](sd25-review.skill)
- FAQ: [sd25-faq.skill](sd25-faq.skill)

Файл `.skill` представляет собой ZIP-архив с корневой папкой навыка. При ручной установке распакуйте его, сохранив структуру.

## Установка

### Kimi / Kimi Work

Используйте пакет через доступный менеджер Skills вашей сборки. Формат содержит только универсальные `SKILL.md`, `references/` и необязательный Python-скрипт. Обязательных команд и сетевых зависимостей нет.

### Kimi Code

Скопируйте нужные папки в проектный каталог:

```text
.agents/skills/
```

Или в рекомендуемый пользовательский каталог:

```text
~/.config/agents/skills/
```

Вызов:

```text
/skill:sd25-prompt-assistant
/skill:sd25-prompt
/skill:sd25-guide
/skill:sd25-review
/skill:sd25-faq
```

### Claude Code

Скопируйте папки в проектный каталог:

```text
.claude/skills/
```

Или в пользовательский каталог:

```text
~/.claude/skills/
```

Вызов:

```text
/sd25-prompt-assistant
/sd25-prompt
/sd25-guide
/sd25-review
/sd25-faq
```

### Codex

Скопируйте папки в проектный или пользовательский каталог:

```text
.agents/skills/
~/.agents/skills/
```

Вызов через `$` или меню `/skills`:

```text
$sd25-prompt-assistant
$sd25-prompt
$sd25-guide
$sd25-review
$sd25-faq
```

После установки перезапустите клиент или начните новую сессию, чтобы обновить индекс навыков. Автоматическое обнаружение зависит от версии и настроек конкретной среды.

## Примеры запросов

```text
Составь Seedance 2.5 промпт: ночной поезд, один детектив, 15 секунд.

Проведи меня по шагам и задавай вопросы по одному блоку.
Задача: заменить фон в @Video1 на космос.

Объясни блок【Timeline Inheritance】и сократи его без потери смысла.

Почему Seedance путает два лица и два голоса? Разбери мой блок Reference Asset Roles.
```

## Возможности

- Text-to-video и multimodal reference generation.
- Strict first/last frames, multiple keyframes, storyboard и clay/blockout.
- Video editing, audio editing и forward/backward extension.
- Привязка референсов по ролям и сохранение исходной нотации.
- Непрерывные таймкоды, конечные состояния этапов и разделение параметров API.
- Проверка строгих `first_frame`/`last_frame`: используется `the supplied first/last frame`, а не `@ImageN`.
- Диагностика типичных проблем с идентичностью, субтитрами, музыкой, текстом, камерой и ритмом.

## Структура

```text
sd25-prompt-assistant/   # Общий ассистент
sd25-prompt/            # Прямая генерация промптов
sd25-guide/             # Интерактивный мастер
sd25-review/            # Локальный разбор
sd25-faq/               # FAQ и диагностика
*.skill                 # Независимые установочные пакеты
sd25-prompt-suite.zip   # Все пять навыков одним архивом
```

В справочниках указаны источники и приоритет правил: официальная документация BytePlus ModelArk, ByteDance Seed и Dreamina, затем сторонние практические материалы.

## Учебник

[Seedance Prompt School — приватный репозиторий с HTML-курсом](https://github.com/kremdigital/page-sd25-tuts)

В учебнике: 8 уроков на 7 дней, примеры, упражнения, проверки знаний, библиотека промптов, FAQ и установка навыков.
