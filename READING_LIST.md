# Библиотека источников для навыков `telegram-writer` и `humanizer`

> **Важное архитектурное правило для агента:** Не загружай полные тексты книг напрямую в `SKILL.md`. Используй книги из этой папки только на этапе **дистилляции** — чтобы извлечь конкретные синтаксические формулы, схемы удержания, чеклисты и пары примеров «Мертво → Живо» в компактные справочники внутри `skills/*/references/`.

---

## 1. Уже скачано в проект (Open Access / Public Domain)

### `open-research/` — Детекция ИИ и эмпирические маркеры LLM
* [wikipedia-signs-of-ai-writing.md](open-research/wikipedia-signs-of-ai-writing.md) — актуальный полевой справочник **Wikipedia: Signs of AI writing** (лицензия CC BY-SA 4.0). Эмпирический каталог речевых, структурных и синтаксических привычек LLM, собранный редакторами WikiProject AI Cleanup. База для `humanizer`.
* [binoculars-llm-detection-2401.12070.pdf](open-research/binoculars-llm-detection-2401.12070.pdf) — *Spotting LLMs With Binoculars* (Hans et al., 2024). Объясняет, как zero-shot детекторы ловят ИИ через контраст *perplexity* и *cross-perplexity*.
* [detectgpt-2301.11305.pdf](open-research/detectgpt-2301.11305.pdf) — *DetectGPT* (Mitchell et al., Stanford). Показывает, почему сгенерированный ИИ текст лежит в точках локального максимума вероятности модели и как человеческая лексическая асимметрия ломает эту кривизну.

### `public-domain/` — Фундамент драматургии, стиля и остранения
* [shklovsky-iskusstvo-kak-priem-1917.txt](public-domain/shklovsky-iskusstvo-kak-priem-1917.txt) — **Виктор Шкловский, «Искусство как прием» (1917)**. Первоисточник метода *остранения*: как выводить читателя из автоматизма восприятия и возвращать ощутимость вещи.
* [strunk-elements-of-style.txt](public-domain/strunk-elements-of-style.txt) — **William Strunk Jr., «The Elements of Style» (1918)**. Классический кодекс плотного синтаксиса: активный залог, отказ от рыхлых уточнений, энергия в конце фразы.
* [aristotle-poetics.epub](public-domain/aristotle-poetics.epub) · [aristotle-poetics.txt](public-domain/aristotle-poetics.txt) — **Аристотель, «Поэтика»**. Первоисточник механики перипетии, узнавания (*anagnorisis*), катарсиса и единства драматического действия.

---

## 2. Топ-10 рекомендуемых книг (положи свои копии в `user-books/`)

Эти книги защищены авторским правом и не скачиваются автоматически (папка `user-books/` исключена из git). Отмечай добавленные в `user-books/` книги в чеклисте ниже — при дистилляции агент перенесёт их приёмы в целевые справочники `skills/*/references/`.

- [ ] **1. Нора Галь — «Слово живое и мертвое»**
  * *Куда дистиллировать:* [skills/humanizer/references/ai-patterns-ru.md](skills/humanizer/references/ai-patterns-ru.md)
  * *Что брать:* замена отглагольных существительных глаголами действия, избавление от цепочек родительных падежей, борьба со страдательным залогом и переводческим «деревянным» калькированием.
- [ ] **2. Михаил Бахтин — «Проблемы поэтики Достоевского»**
  * *Куда дистиллировать:* [skills/telegram-writer/references/literary-and-nlp-arsenal.md](skills/telegram-writer/references/literary-and-nlp-arsenal.md)
  * *Что брать:* инженерия полифонии (столкновение равновеликих правд без морализаторства), «слово с оглядкой», внутренний микро-диалог и сцена на пороге кризиса.
- [ ] **3. Лидия Чуковская — «В лаборатории редактора»** *(дополнение/альтернатива: Корней Чуковский — «Живой как жизнь»)*
  * *Куда дистиллировать:* [skills/humanizer/references/ai-patterns-ru.md](skills/humanizer/references/ai-patterns-ru.md)
  * *Что брать:* редакторская хирургия интонации, диагностика канцелярита и речевой фальши в публицистике и прозе.
- [ ] **4. Рой Питер Кларк — «50 приемов письма» (*Writing Tools*)**
  * *Куда дистиллировать:* [skills/telegram-writer/references/literary-and-nlp-arsenal.md](skills/telegram-writer/references/literary-and-nlp-arsenal.md)
  * *Что брать:* ударная концовка предложения, «лестница абстракций» (чередование крупного плана детали и масштаба идеи), репортажная деталь («имя собаки»), управление темпом.
- [ ] **5. Гэри Провост — «100 способов улучшить письмо» (*100 Ways to Improve Your Writing*)**
  * *Куда дистиллировать:* [skills/humanizer/references/ai-patterns-ru.md](skills/humanizer/references/ai-patterns-ru.md)
  * *Что брать:* музыкальная каденция текста и резкое чередование коротких, средних и длинных предложений для повышения *burstiness*.
- [ ] **6. Том Вулф — «Новая журналистика» (*The New Journalism*, вводное эссе-манифест)**
  * *Куда дистиллировать:* [skills/telegram-writer/references/literary-and-nlp-arsenal.md](skills/telegram-writer/references/literary-and-nlp-arsenal.md)
  * *Что брать:* построение сцена за сценой, живые реплики вместо косвенной речи, смена точки зрения и говорящие статусные детали.
- [ ] **7. Уильям Зинссер — «Как писать хорошо» (*On Writing Well*)**
  * *Куда дистиллировать:* [skills/telegram-writer/references/literary-and-nlp-arsenal.md](skills/telegram-writer/references/literary-and-nlp-arsenal.md)
  * *Что брать:* архитектура нон-фикшн статьи (лид, связки между абзацами, финальный резонанс) и право автора на живое человеческое «я».
- [ ] **8. Роберт Макки — «История на миллион долларов» (*Story*)**
  * *Куда дистиллировать:* [skills/telegram-writer/references/retention-5-core.md](skills/telegram-writer/references/retention-5-core.md) и [literary-and-nlp-arsenal.md](skills/telegram-writer/references/literary-and-nlp-arsenal.md)
  * *Что брать:* *The Gap* (разрыв между ожиданием и реальностью как двигатель вовлечения), прогрессия усложнений и ценностные качели в пределах одной статьи.
- [ ] **9. Джозеф Шугерман — «Искусство создания рекламных посланий» (*The Adweek Copywriting Handbook*)**
  * *Куда дистиллировать:* [skills/telegram-writer/references/retention-5-core.md](skills/telegram-writer/references/retention-5-core.md)
  * *Что брать:* эффект *Slippery Slope* («скользкой горки»), «семена любопытства» (*Seeds of Curiosity*) на стыках абзацев, эмоциональное вовлечение до рационального объяснения.
- [ ] **10. Ричард Бэндлер, Джон Гриндер — «Структура магии» (Т. 1) и «Паттерны гипнотических техник Милтона Эриксона»**
  * *Куда дистиллировать:* [skills/telegram-writer/references/literary-and-nlp-arsenal.md](skills/telegram-writer/references/literary-and-nlp-arsenal.md)
  * *Что брать:* строгие лингвистические модели — *Мета-модель* (для хирургической конкретики и фактуры) и *Милтон-модель* (пресуппозиции, связки причинно-следствия, сенсорные предикаты).

**Предпочтительные форматы для `user-books/`:** `.txt`, `.md`, `.epub`, `.fb2` (агент читает их точнее и быстрее, чем тяжёлые PDF-сканы).
