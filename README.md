# Selenium Pytest Allure Framework

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.15-blue?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Selenium-WebDriver-43B02A?logo=selenium&logoColor=white" alt="Selenium">
  <img src="https://img.shields.io/badge/Pytest-Testing-0A9EDC?logo=pytest&logoColor=white" alt="Pytest">
  <img src="https://img.shields.io/badge/Allure-Reporting-FF6A00?logo=allure&logoColor=white" alt="Allure">
  <img src="https://img.shields.io/badge/BDD-Pytest--BDD-6C3483" alt="BDD">
</p>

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

<p align="center">
  <a href="https://www.python.org/">
    <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/python/python-original.svg" width="65" alt="Python">
  </a>
  &nbsp;&nbsp;
  <a href="https://www.selenium.dev/">
    <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/selenium/selenium-original.svg" width="65" alt="Selenium">
  </a>
  &nbsp;&nbsp;
  <a href="https://docs.pytest.org/">
    <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/pytest/pytest-original.svg" width="65" alt="Pytest">
  </a>
  &nbsp;&nbsp;
  <a href="https://allurereport.org/">
    <img src="https://avatars.githubusercontent.com/u/5879127?s=200&v=4" width="65" alt="Allure">
  </a>
  &nbsp;&nbsp;
  <a href="https://git-scm.com/">
    <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/git/git-original.svg" width="65" alt="Git">
  </a>
</p>

| Технология | Назначение |
|---|---|
| Python | Основной язык программирования |
| Selenium WebDriver | Автоматизация действий в