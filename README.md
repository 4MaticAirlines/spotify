

Репозиторий  для автоматизированного тестирования веб-сервиса Spotify 

Репозиторий: `git@github.com:4MaticAirlines/spotify.git`

## О проекте

- открытие главной страницы;
- проверка базовой навигации и контента;
- работа со страницей авторизации;
- заполнение полей ввода;
- нажатие на кнопки;
- выполнение скриншотов;
- скролл страницы по локатору;
- переход на страницу поиска и проверка элементов интерфейса.

Объект тестирования: `https://open.spotify.com`

## Используемый стек

- Python 3.10+
- pytest
- Selenium WebDriver 4
- Google Chrome
- Page Object Model (POM)

## Структура проекта

```text
spotify/
├── conftest.py
├── pages.py
├── test_spotify_smoke.py
├── pytest.ini
├── requirements.txt
├── README.md
└── screenshots/
```

## Что реализовано

Проект включает 12 smoke-тестов, покрывающих основные процессы веб-сервиса.

### Чек-лист тестов

| ID | Название теста | Что проверяется |
|---|---|---|
| ST-01 | Загрузка главной страницы | Открытие главной страницы Spotify и проверка заголовка |
| ST-02 | Контент главной страницы | Наличие навигации, скролл страницы, создание скриншота |
| ST-03 | Загрузка страницы логина | Наличие полей email и password |
| ST-04 | Заполнение формы логина | Ввод email и пароля в поля формы |
| ST-05 | Невалидная авторизация | Нажатие кнопки входа с некорректными данными |
| ST-06 | Проверка кнопки входа | Наличие и кликабельность кнопки `Log in` |
| ST-07 | Загрузка страницы поиска | Открытие страницы поиска Spotify |
| ST-08 | Ввод поискового запроса | Ввод запроса `The Beatles` в поле поиска |
| ST-09 | Скролл к категориям | Скролл по локатору к карточкам категорий |
| ST-10 | Переход на страницу поиска | Проверка навигации на `/search` |
| ST-11 | Скролл к нижней части страницы | Скролл по локатору к `footer` |
| ST-12 | Проверка основных UI-элементов | Наличие `main`, `nav` и других базовых блоков |

## Соответствие требованиям задания

### Заполнение полей ввода
Выполняется в тестах:
- `ST-04` — ввод email и пароля;
- `ST-05` — ввод невалидных учетных данных;
- `ST-08` — ввод поискового запроса.

### Нажатие на кнопки
Выполняется в тестах:
- `ST-05` — нажатие кнопки входа;
- `ST-06` — проверка доступности кнопки;
- `ST-10` — переход по элементу навигации.

### Скриншоты
- Скриншоты выполняются в каждом тесте.
- Дополнительно реализовано автоматическое сохранение скриншота при падении теста.

### Скролл страницы по локатору
Выполняется в тестах:
- `ST-09` — скролл к карточкам категорий;
- `ST-11` — скролл к `footer`;
- `ST-02` — дополнительный скролл на главной странице.

## Установка и запуск

### 1. Клонировать репозиторий

```bash
git clone git@github.com:4MaticAirlines/spotify.git
cd spotify
```

### 2. Создать виртуальное окружение

```bash
python -m venv venv
source venv/bin/activate
```

Для Windows:

```bash
venv\Scripts\activate
```

### 3. Установить зависимости

```bash
pip install -r requirements.txt
```

### 4. Запустить тесты

```bash
pytest test_spotify_smoke.py -v
```

### 5. Запуск с HTML-отчётом

```bash
pytest test_spotify_smoke.py -v --html=report.html
```

### 6. Запуск в headless-режиме

```bash
pytest test_spotify_smoke.py -v --html=report.html --headless
```

## Особенности реализации

- Использован паттерн **Page Object Model** для разделения логики страниц и тестов.
- Общие действия вынесены в базовый класс `SpotifyBasePage`.
- Реализованы page object-классы для главной страницы, логина и поиска.
- Настроены фикстуры `pytest` для инициализации браузера и автоматических скриншотов.
- Проект подходит для демонстрации лабораторной работы и загрузки в GitHub.

## Пример результата запуска

```text
========================== test session starts ==========================
collected 12 items

test_spotify_smoke.py::TestMainPage::test_open_main_page             PASSED
test_spotify_smoke.py::TestMainPage::test_main_page_has_content      PASSED
test_spotify_smoke.py::TestLoginPage::test_login_page_loads          PASSED
test_spotify_smoke.py::TestLoginPage::test_login_fields_input        PASSED
test_spotify_smoke.py::TestLoginPage::test_login_invalid_credentials PASSED
test_spotify_smoke.py::TestLoginPage::test_login_button_exists       PASSED
test_spotify_smoke.py::TestSearchPage::test_search_page_loads        PASSED
test_spotify_smoke.py::TestSearchPage::test_search_input_field       PASSED
test_spotify_smoke.py::TestSearchPage::test_search_scroll_to_categories PASSED
test_spotify_smoke.py::TestNavigation::test_navigate_to_search       PASSED
test_spotify_smoke.py::TestNavigation::test_scroll_main_page         PASSED
test_spotify_smoke.py::TestNavigation::test_page_responsive_elements PASSED

========================== 12 passed ==========================
```
