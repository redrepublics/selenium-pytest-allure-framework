# Selenium Pytest Allure Framework

\<p align="center">   \<img src="[https://img.shields.io/badge/Python-3.15-blue?logo=python&logoColor=white](https://img.shields.io/badge/Python-3.15-blue?logo=python\&logoColor=white)" alt="Python">   \<img src="[https://img.shields.io/badge/Selenium-WebDriver-43B02A?logo=selenium&logoColor=white](https://img.shields.io/badge/Selenium-WebDriver-43B02A?logo=selenium\&logoColor=white)" alt="Selenium">   \<img src="[https://img.shields.io/badge/Pytest-Testing-0A9EDC?logo=pytest&logoColor=white](https://img.shields.io/badge/Pytest-Testing-0A9EDC?logo=pytest\&logoColor=white)" alt="Pytest">   \<img src="[https://img.shields.io/badge/Allure-Reporting-FF6A00?logo=allure&logoColor=white](https://img.shields.io/badge/Allure-Reporting-FF6A00?logo=allure\&logoColor=white)" alt="Allure">   \<img src="[https://img.shields.io/badge/BDD-Pytest--BDD-6C3483](https://img.shields.io/badge/BDD-Pytest--BDD-6C3483)" alt="BDD"> \</p>

**Фреймворк автоматизированного UI-тестирования**, разработанный на Python с использованием Selenium WebDriver и Pytest. Проект демонстрирует построение переиспользуемой инфраструктуры автотестирования, работу с BDD, параметризацией, конфигурацией окружений и формированием Allure-отчётов.

## ⚡ Быстрый запуск

### 1. Клонирование репозитория

```bash
git clone https://github.com/redrepublics/selenium-pytest-allure-framework.git
cd selenium-pytest-allure-framework
```

### 2. Создание виртуального окружения

**Windows:**

```bash
python -m venv .venv
.venv\Scripts\activate
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Установка зависимостей

```bash
pip install -r requirements.txt
```

### 4. Запуск автотестов

```bash
# Запуск всех тестов
pytest

# Выбор тестового окружения
pytest --env dev
pytest --env stage
pytest --env prod

# Запуск Smoke-тестов
pytest --env dev -m smoke

# Запуск тестов авторизации
pytest -m authorization

# Запуск BDD-сценария корзины
pytest testpaths/test_cart_bdd.py
```

### 5. Формирование Allure-отчёта

```bash
# Запуск тестов с сохранением результатов
pytest --alluredir=allure-results

# Формирование и открытие интерактивного отчёта
allure serve allure-results
```

> Для работы команды `allure serve` необходимо отдельно установить Allure Commandline.

---

## 🛠️ Технологический стек

\<p align="center">
&#x20; \<a href="[https://www.python.org/](https://www.python.org/)">
&#x20;   \<img src="[https://cdn.jsdelivr.net/gh/devicons/devicon/icons/python/python-original.svg](https://cdn.jsdelivr.net/gh/devicons/devicon/icons/python/python-original.svg)" width="65" alt="Python">
&#x20; \</a>
&#x20; \&nbsp;\&nbsp;
&#x20; \<a href="[https://www.selenium.dev/](https://www.selenium.dev/)">
&#x20;   \<img src="[https://cdn.jsdelivr.net/gh/devicons/devicon/icons/selenium/selenium-original.svg](https://cdn.jsdelivr.net/gh/devicons/devicon/icons/selenium/selenium-original.svg)" width="65" alt="Selenium">
&#x20; \</a>
&#x20; \&nbsp;\&nbsp;
&#x20; \<a href="[https://docs.pytest.org/](https://docs.pytest.org/)">
&#x20;   \<img src="[https://cdn.jsdelivr.net/gh/devicons/devicon/icons/pytest/pytest-original.svg](https://cdn.jsdelivr.net/gh/devicons/devicon/icons/pytest/pytest-original.svg)" width="65" alt="Pytest">
&#x20; \</a>
&#x20; \&nbsp;\&nbsp;
&#x20; \<a href="[https://allurereport.org/](https://allurereport.org/)">
&#x20;   \<img src="[https://avatars.githubusercontent.com/u/5879127?s=200&v=4](https://avatars.githubusercontent.com/u/5879127?s=200\&v=4)" width="65" alt="Allure">
&#x20; \</a>
&#x20; \&nbsp;\&nbsp;
&#x20; \<a href="[https://git-scm.com/](https://git-scm.com/)">
&#x20;   \<img src="[https://cdn.jsdelivr.net/gh/devicons/devicon/icons/git/git-original.svg](https://cdn.jsdelivr.net/gh/devicons/devicon/icons/git/git-original.svg)" width="65" alt="Git">
&#x20; \</a>
\</p>

| Технология         | Назначение                                     |
| ------------------ | ---------------------------------------------- |
| Python             | Основной язык программирования                 |
| Selenium WebDriver | Автоматизация действий в браузере              |
| Pytest             | Запуск, организация и управление тестами       |
| Pytest-BDD         | Реализация подхода Behavior-Driven Development |
| Allure             | Формирование наглядных тестовых отчётов        |
| PyYAML             | Чтение и обработка YAML-конфигурации           |
| Git                | Контроль версий                                |

---

## ✨ Возможности фреймворка

- **UI Automation** — автоматизация пользовательских сценариев с помощью Selenium WebDriver.
- **Pytest** — организация тестов, фикстуры, параметризация и маркеры.
- **BDD** — описание пользовательских сценариев на Gherkin с использованием Pytest-BDD.
- **Allure Reporting** — подробные отчёты с шагами выполнения и вложениями.
- **Environment Configuration** — выбор тестового окружения через CLI-параметр `--env`.
- **YAML Configuration** — централизованное хранение URL тестовых окружений.
- **BasePage** — переиспользуемые методы взаимодействия с веб-элементами и явные ожидания.
- **Centralized Test Data** — централизованное хранение тестовых данных в `AuthData`.
- **Reusable Locators** — единое место хранения локаторов веб-элементов.
- **Test Categorization** — разделение тестов с помощью маркеров Smoke, Regression, Authorization и UI.

---

## 🏗️ Структура проекта

```text
selenium-pytest-allure-framework/
│
├── config.yaml
├── conftest.py
├── auth_data.py
├── base_page.py
├── login_page_locators.py
│
├── features/
│   └── cart.feature
│
├── testpaths/
│   ├── test_login.py
│   └── test_cart_bdd.py
│
├── pytest.ini
├── requirements.txt
└── README.md
```

### Назначение основных компонентов

| Компонент                | Описание                                                     |
| ------------------------ | ------------------------------------------------------------ |
| `config.yaml`            | Конфигурация тестовых окружений и базовых URL                |
| `conftest.py`            | Фикстуры Pytest, CLI-параметры и настройки тестового запуска |
| `auth_data.py`           | Тестовые данные и настройки окружения                        |
| `base_page.py`           | Базовые методы Selenium и явные ожидания                     |
| `login_page_locators.py` | Локаторы элементов веб-интерфейса                            |
| `features/`              | Файлы BDD-сценариев в формате Gherkin                        |
| `testpaths/`             | Pytest-тесты и BDD-сценарии                                  |
| `pytest.ini`             | Настройки Pytest, маркеры и конфигурация Allure              |
| `requirements.txt`       | Зависимости проекта                                          |

---

## 🌍 Конфигурация тестовых окружений

В проекте реализован механизм выбора тестового окружения через собственный CLI-параметр `--env`.

Настройки окружений хранятся централизованно в `config.yaml`:

```yaml
environments:
  dev: "https://www.saucedemo.com/"
  stage: "https://www.saucedemo.com/"
  prod: "https://www.saucedemo.com/"
```

Выбор окружения осуществляется непосредственно при запуске тестов:

```bash
pytest --env dev
pytest --env stage
pytest --env prod
```

Выбранное окружение загружается в `AuthData`, благодаря чему тесты могут обращаться к соответствующему `base_url` без дублирования URL в коде.

---

## 🧪 Организация и запуск тестов

Для удобного управления тестовым набором используются маркеры Pytest.

Пример разметки теста:

```python
@pytest.mark.smoke
@pytest.mark.authorization
def test_successful_login(driver):
    ...
```

Запуск тестов по категориям:

```bash
# Smoke-тесты
pytest -m smoke

# Регрессионные тесты
pytest -m regression

# Тесты авторизации
pytest -m authorization

# Smoke или Regression
pytest -m "smoke or regression"

# Авторизация и негативные сценарии
pytest -m "authorization and negative"
```

### Параметризованное тестирование

Для проверки различных сценариев авторизации используется `pytest.mark.parametrize`.

Покрываемые сценарии:

- Успешная авторизация с валидными учётными данными.
- Авторизация с некорректным логином.
- Авторизация с некорректным паролем.
- Попытка входа заблокированным пользователем.

Параметризация позволяет сократить дублирование кода и расширять набор проверок без создания отдельных тестовых функций для каждого набора данных.

---

## 🥒 BDD — Behavior-Driven Development

Для реализации подхода BDD используется библиотека **Pytest-BDD**.

Пользовательские сценарии описываются на языке Gherkin в отдельных `.feature`-файлах.

Пример `features/cart.feature`:

```gherkin
# language: ru

Функциональность: Корзина покупок

  @smoke
  Сценарий: Добавление товара в корзину
    Допустим пользователь авторизован
    Когда пользователь добавляет Sauce Labs Backpack в корзину
    И пользователь открывает корзину покупок
    Тогда Sauce Labs Backpack отображается в корзине
```

BDD-сценарии связываются с Python-реализацией шагов и выполняются через Pytest.

Такой подход позволяет отделить описание пользовательского поведения от технической реализации автоматизированных проверок.

---

## 📊 Allure Reporting

Для визуализации результатов автоматизированного тестирования используется Allure Report.

В тестах применяются аннотации для структурирования отчётов:

```python
@allure.epic("SauceDemo")
@allure.feature("Shopping Cart")
@allure.story("Add product to cart")
@allure.title("Verify adding product to shopping cart")
@allure.severity(allure.severity_level.CRITICAL)
```

Для детализации выполнения используются шаги:

```python
with allure.step("Open SauceDemo website"):
    ...
```

Запуск тестов и формирование отчёта:

```bash
pytest --alluredir=allure-results
allure serve allure-results
```

Allure позволяет анализировать результаты выполнения тестов, просматривать шаги, ошибки и прикреплённые материалы.

---

## 🌐 Тестируемое приложение

В качестве объекта автоматизации используется [SauceDemo](https://www.saucedemo.com/) — демонстрационное веб-приложение для практики UI-тестирования.

Основные направления проверок:

- Авторизация пользователей.
- Валидация данных для входа.
- Выбор товаров.
- Добавление товаров в корзину.
- Проверка содержимого корзины.

---

## 🎯 Цели проекта

Проект создан для демонстрации практических навыков в области QA Automation и разработки поддерживаемого фреймворка автоматизированного тестирования.

Основные задачи:

- Разработка инфраструктуры UI-автотестирования на Python.
- Применение принципов организации тестового кода с Pytest.
- Автоматизация пользовательских сценариев с Selenium WebDriver.
- Внедрение BDD-подхода и Gherkin.
- Интеграция Allure для формирования тестовых отчётов.
- Реализация переключения между тестовыми окружениями.
- Повышение переиспользуемости и читаемости тестового кода.

---

## 🚧 Статус проекта

**В разработке (In Progress)**

Фреймворк постепенно расширяется: добавляются новые пользовательские сценарии, инструменты автоматизации и возможности тестовой инфраструктуры.

---

\<p align="center">
&#x20; \<b>Разработано с использованием Python, Selenium, Pytest и Allure\</b>
\</p>
