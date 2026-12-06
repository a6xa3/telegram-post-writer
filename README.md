# Telegram Post Writer

Два взаимосвязанных агентских навыка для редакции русскоязычного Telegram-канала:

1. **[telegram-writer](skills/telegram-writer/SKILL.md)** превращает тему, заметки, интервью или документальное досье в живую, удерживающую внимание Telegram-статью, лонгрид или точный пост.
2. **[humanizer](skills/humanizer/SKILL.md)** проводит хирургическую анти-ИИ-редактуру русского текста: зачищает *AI-slop*, раздувание значимости и канцелярит, ломает статистическую гладкость LLM (*perplexity* и *burstiness*) и возвращает живой голос, не высушивая статью до сухого конспекта.

| Навык | За что отвечает | Основные справочники |
|---|---|---|
| [telegram-writer](skills/telegram-writer/SKILL.md) | Архитектура удержания, драматургия, сцены, мобильная ритмика Telegram (1500–4000 знаков), а также короткие посты и `Bot API`. | [Пять приёмов удержания](skills/telegram-writer/references/retention-5-core.md) · [Литературный и речевой арсенал](skills/telegram-writer/references/literary-and-nlp-arsenal.md) · [Форматы и разметка Telegram](skills/telegram-writer/references/telegram-format.md) |
| [humanizer](skills/humanizer/SKILL.md) | Двухпроходная анти-ИИ-редактура, контроль ритма, грамматики и фактов (плюс опциональный режим озвучки). Работает отдельно и как финальный шаг `telegram-writer`. | [Карта ИИ-маркеров и стилометрия](skills/humanizer/references/ai-patterns-ru.md) · [Русская грамматика и пунктуация](skills/humanizer/references/russian-grammar.md) · [Эфирная читка (опция)](skills/humanizer/references/ai-patterns-ru.md#efir) |

---

## Установка (в 1–2 команды для каждого агента)

Репозиторий упакован одновременно как набор навыков и как плагин с манифестами для **Codex**, **Claude Code**, **Antigravity** и универсального CLI **`npx skills`**.

### 1. Универсально для всех агентов (`npx skills`)
Подходит для Codex, Claude Code, Cursor, Windsurf, Antigravity и других агентов, поддерживающих стандарт `SKILL.md`:

```bash
# Установить оба навыка (telegram-writer и humanizer) глобально
npx skills add a6xa3/telegram-post-writer -g

# Или только для конкретного агента:
npx skills add a6xa3/telegram-post-writer -g --agent codex
npx skills add a6xa3/telegram-post-writer -g --agent claude-code
npx skills add a6xa3/telegram-post-writer -g --agent cursor

# Посмотреть доступные навыки в репозитории без установки:
npx skills add a6xa3/telegram-post-writer --list
```

### 2. OpenAI Codex CLI
В репозитории настроены [`.agents/plugins/marketplace.json`](.agents/plugins/marketplace.json) и [`.codex-plugin/plugin.json`](.codex-plugin/plugin.json):

```bash
codex plugin marketplace add a6xa3/telegram-post-writer --ref main
codex plugin add telegram-post-writer@telegram-post-writer
```

- Внутри интерактивной сессии Codex плагин также доступен через команду `/plugins`.
- Для обновления позже: `codex plugin marketplace upgrade`.

### 3. Claude Code
В репозитории настроены [`.claude-plugin/marketplace.json`](.claude-plugin/marketplace.json) и [`.claude-plugin/plugin.json`](.claude-plugin/plugin.json):

```bash
claude plugin marketplace add a6xa3/telegram-post-writer
claude plugin install telegram-post-writer@telegram-post-writer
```

- Эквивалент прямо внутри сессии Claude Code:
  1. `/plugin marketplace add a6xa3/telegram-post-writer`
  2. `/plugin install telegram-post-writer@telegram-post-writer`

### 4. Google Antigravity
В корне репозитория расположен манифест [`plugin.json`](plugin.json):

```bash
agy plugin install https://github.com/a6xa3/telegram-post-writer.git
```

Если команда `agy` не установлена в `PATH`, склонируйте репозиторий в каталог пользовательских плагинов `~/.gemini/config/plugins/telegram-post-writer`.

### 5. Ручная установка или работа из локального клона
- **Из клона (удобно для доработки):** откройте клон репозитория (`C:\dev\telegram-write-skill`) как активный **Workspace** и указывайте путь к `skills/telegram-writer/SKILL.md` или `skills/humanizer/SKILL.md`.
- **Копированием папок:** скопируйте **обе папки** из `skills/` (`telegram-writer/` и `humanizer/`) **рядом** в `.agents/skills/` (в проекте) или `~/.agents/skills/` (глобально), чтобы сохранилась относительная ссылка `../humanizer/SKILL.md`.

---

## Три режима `telegram-writer`

Чтобы навык не превращал авторскую публицистику в сухое объявление (и наоборот, не добавлял лишний саспенс в срочное сообщение), в начале работы выбирается режим:

| Режим | Когда включается | Что происходит с текстом |
|---|---|---|
| **Режим A** *(по умолчанию)* | Авторская статья, лонгрид, аналитический разбор, эссе, сторителлинг (1500–4000 знаков). | Полный арсенал драматургии: полифония двух сильных правд, остранение, вложенные открытые петли, авторская оптика, яркие аналогии, асимметричный ритм и финал без нравоучений. |
| **Режим B** | Документальный репортаж, разбор аварии, кейс по строгим источникам. | Сценичность и петли удержания сохраняются, но действует строгий документальный стандарт: ноль выдуманных мыслей, жестов или запахов; дословная сверка цитат; контроль каждого «мы/нам/наш» и явные лакуны. |
| **Режим C** | Короткое сервисное объявление, подпись к фото/видео, серия постов или `Bot API` (`HTML`, `MarkdownV2`, `entities`). | Без искусственной задержки: суть и действие читателя выносятся в первую строку. Строго проверяются лимиты символов, экранирование и смещения UTF-16 по [справочнику форматов Telegram](skills/telegram-writer/references/telegram-format.md). |

---

## Готовые промпты для запуска

Скопируйте нужный шаблон и подставьте свой материал.

### 1. Авторская статья или аналитический разбор (Режим A)
> Используй навык `telegram-writer` (`skills/telegram-writer/SKILL.md`, Режим A). Напиши Telegram-статью на 2200–3000 знаков для читателей канала о работе и продуктах. Столкни две сильные, честные позиции без плоского морализаторства, открой петлю в первом абзаце, используй остранение и прогони итог через `humanizer`. Верни только готовый чистый текст для ручной вставки.
>
> Тема и тезисы: [вставьте материал]

### 2. Документальный кейс или репортаж по досье (Режим B)
> Используй навык `telegram-writer` (`skills/telegram-writer/SKILL.md`, Режим B). Напиши документальный сторителлинг для Telegram на 1800–2800 знаков строго по приложенному досье. Используй вход *in medias res*, цену ошибки и говорящие детали из источников, но не додумывай мысли и жесты, которых нет в заметках. Сохрани дословные цитаты, избегай редакционных «мы/нам» и проведи текст через `humanizer`. Верни только готовый текст.
>
> Досье: [вставьте факты, даты, цифры и цитаты]

### 3. Короткий пост, подпись или Bot API (Режим C)
> Используй навык `telegram-writer` (`skills/telegram-writer/SKILL.md`, Режим C) и [справочник форматов](skills/telegram-writer/references/telegram-format.md). Подготовь подпись к фото для `Bot API` в режиме `HTML` строго до 180 видимых знаков. Выдели жирным (`<b>...</b>`) только время работы, сохрани буквальное название в кавычках и проверь экранирование `&`, `<`, `>`. Верни только готовую строку.
>
> Исходные данные: [вставьте детали]

### 4. Автономная анти-ИИ-редактура готового черновика (`humanizer`)
> Используй навык `humanizer` (`skills/humanizer/SKILL.md`). Вычитай мой русский черновик статьи: убери *puffery*, шаблонные метафоры, отрицательные параллелизмы, триады и канцелярит; сломай ровный ритм абзацев и предложений (*burstiness*). Не высушивай статью до сухого конспекта — сохрани сцены, аргументы, цифры и цитаты дословно. По умолчанию верни только готовый текст.
>
> Черновик: [вставьте текст]

### 5. Текст для чтения вслух, подкаста или эфира (`humanizer`, опция `#efir`)
> Используй навык `humanizer` (`skills/humanizer/SKILL.md`) с включённым разделом для эфирной читки ([памятка `#efir`](skills/humanizer/references/ai-patterns-ru.md#efir)). Вычитай текст для закадрового чтения: распиши сложные числительные и время словами в правильном падеже, проверь управление и отметь в отдельном комментарии места со спорными ударениями.

---

## Как устроен рабочий процесс и единая шкала 0–12

`telegram-writer` ведёт текст через пять последовательных шагов, на каждом из которых есть проверяемый критерий завершения:

```text
1. Брифинг, выбор режима (A/B/C) и опоры
   → 2. Архитектура удержания (вход, открытые петли, поворот)
      → 3. Черновик сценами, полифонией и фактурой
         → 4. Мобильная ритмика и вёрстка под Telegram
            → 5. Проход humanizer и контрольная сверка фактов и формата
```

- **Единая шкала качества (0–12, где 12 — эталон):** и самопроверка внутри `humanizer`, и внешний разбор критиков работают в одном направлении по шести или четырём осям (цель для готового текста — **11–12/12**).
- **Пост можно целиком скопировать в Telegram.** По умолчанию в ответе только текст публикации для вставки одним действием. Структурные элементы (цитаты `> `, врезки, код `` `...` `` / ```` ```...``` ````, заголовок `**...**`, спойлеры `||...||`) обрамляются **всегда** нативной разметкой Telegram; режим «без разметки» включается по прямому запросу. Агент проверяет факты по источникам, а ссылки, сноски и смайлики добавляет только по прямой просьбе — строго в поддерживаемом формате по [матрице вариаций](skills/telegram-writer/references/telegram-format.md#variations). Редакторский аудит можно запросить отдельно.

---

## Как усиливать навыки книгами из `user-books/`

Полная карта источников ведётся в [READING_LIST.md](READING_LIST.md). В репозиторий уже скачаны материалы в открытом доступе (`open-research/` и `public-domain/`), а для защищённых авторским правом книг из топ-10 подготовлена папка `user-books/` (исключена из git; в репозитории хранится только [user-books/.gitkeep](user-books/.gitkeep)).

1. Положите личные копии книг из чеклиста в [READING_LIST.md](READING_LIST.md) в каталог `user-books/` (агенту удобнее читать `.txt`, `.md`, `.epub` или `.fb2`, чем тяжёлые PDF-сканы) и отметьте их в списке `[x]`.
2. **Не загружайте целые книги в `SKILL.md`** — это раздувает контекст и ухудшает качество генерации. Используйте книги на этапе **дистилляции**, вынося конкретные приёмы и пары «Мёртво → Живо» в справочники `skills/*/references/`.

**Промпт для дистилляции новой книги в справочник:**
> Прочитай файл `user-books/<имя-файла>` и сверься с [READING_LIST.md](READING_LIST.md). Извлеки оттуда только конкретные операционные приёмы, синтаксические формулы и живые примеры «Мёртво → Живо» (без пересказа воды и оглавления) и встрой их в целевой справочник (`skills/telegram-writer/references/literary-and-nlp-arsenal.md`, `retention-5-core.md` или `skills/humanizer/references/ai-patterns-ru.md`). После правок отметь книгу в `READING_LIST.md` и проверь, что все автотесты проходят.

---

## Структура репозитория

```text
.
├── README.md                              # Руководство по установке, режимам и тестированию
├── READING_LIST.md                        # Библиотека источников и чеклист топ-10 книг
├── plugin.json                            # Манифест плагина для Google Antigravity
├── .codex-plugin/
│   └── plugin.json                        # Манифест плагина для OpenAI Codex
├── .agents/
│   └── plugins/
│       └── marketplace.json               # Каталог маркетплейса для OpenAI Codex
├── .claude-plugin/
│   ├── plugin.json                        # Манифест плагина для Claude Code
│   └── marketplace.json                   # Каталог маркетплейса для Claude Code
├── skills/
│   ├── telegram-writer/
│   │   ├── SKILL.md                       # Основной рабочий процесс (Режимы A, B, C)
│   │   └── references/
│   │       ├── retention-5-core.md        # 5 приёмов удержания + сборка лонгрида
│   │       ├── literary-and-nlp-arsenal.md# Драматургия, New Journalism, копирайтинг, НЛП
│   │       └── telegram-format.md         # Лимиты, HTML, MarkdownV2, UTF-16 entities, серии
│   └── humanizer/
│       ├── SKILL.md                       # Двухпроходный анти-ИИ-редактор и шкала 0–12
│       └── references/
│           ├── ai-patterns-ru.md          # Карта ИИ-маркеров, стилометрия, лексика, #efir
│           └── russian-grammar.md         # Орфография, пунктуация (ПАС), управление, числительные
├── open-research/                         # Wikipedia: Signs of AI writing, Binoculars, DetectGPT
├── public-domain/                         # Шкловский, Аристотель, Уильям Странк
├── user-books/                            # Личные копии книг (исключены из git)
├── review/
│   ├── articles-showcase.md               # Витрина длинных статей и анти-ИИ-редактуры (L1–L3)
│   └── shortlist.md                       # Авторская вычитка коротких постов (A–H)
└── tests/
    ├── article_cases.json                 # Брифы длинных статей (L1–L3)
    ├── article_run.json                   # Эталонный прогон длинных статей
    ├── test_articles.py                   # Автопроверки длины, AI-slop, burstiness, грамматики и фактов
    ├── test_manifests.py                  # Автопроверки манифестов плагина и маркетплейсов
    ├── cases.json                         # Форматные брифы (A–H)
    ├── round-1.json .. round-3.json       # Исторические прогоны форматной регрессии
    ├── test_posts.py                      # Автопроверки форматов HTML/MarkdownV2 и фактуры B
    └── critics.md                         # Протокол и оценки независимых критиков
```

---

## Витрина, критики и запуск автотестов

- **Длинные статьи и анти-ИИ-тесты (`L1`–`L4`):** [Витрина готовых статей](review/articles-showcase.md) · [Брифы](tests/article_cases.json) · [Эталонный прогон](tests/article_run.json) · [Автопроверки статей](tests/test_articles.py) · [Оценки критиков](tests/critics.md)
- **Форматная регрессия (`A`–`H`):** [Короткие посты на вычитку](review/shortlist.md) · [Брифы](tests/cases.json) · [Первый прогон](tests/round-1.json) · [Второй прогон](tests/round-2.json) · [Третий прогон](tests/round-3.json) · [Автопроверки постов](tests/test_posts.py)

Все автотесты запускаются из корня репозитория на Python 3 без установки сторонних пакетов:

```sh
python -m unittest discover -s tests -v
python tests/test_articles.py path/to/your_article_run.json
python tests/test_posts.py tests/round-1.json
```

1. **`python -m unittest discover -s tests -v`** — запускает все 21 проверку: 11 форматных и фактологических тестов из [test_posts.py](tests/test_posts.py) (`round-3.json`), 7 тестов длинных статей и форматных контрактов (`L1`–`L4`, включая нативную разметку Telegram) из [test_articles.py](tests/test_articles.py) и 3 теста манифестов из [test_manifests.py](tests/test_manifests.py).
2. **`python tests/test_articles.py <путь-к-json>`** — проверяет ваш собственный прогон кейсов `L1`–`L3`.
3. **`python tests/test_posts.py tests/round-1.json`** — воспроизводит известную фактологическую ошибку первого прогона в кейсе `B`.
