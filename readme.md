# Практическая работа №2 (Вариант №29)

Инструмент визуализации графа зависимостей для менеджера пакетов.

## Описание

### Этап 1
* Реализована загрузка конфига из json файла с обработкой ошибок

![test result](docs/test1.png)

### Этап 2
* Реализована основная логика получения данных о зависимостях Java (Maven) пакета

![test result](docs/test2.png)

### Этап 3
* Реализована загрузка графа зависимостей (с учетом транзитивности)
* Реализована фильтрация зависимостей по подстроке
* Режим тестирования: вместо URL реального репозитория, можно указать директорию

![test result](docs/test3.png)

### Этап 4
* Вывод на экран порядка загрузки зависимостей для заданного пакета

![test result](docs/test4.png)

### Этап 5
* Формирование текстового представление графа зависимостей на языке диаграмм PlantUML

![PlantUML micrometer](docs/micrometer.svg)

![PlantUML spring](docs/spring.svg)

![PlantUML commons](docs/commons.svg)

## Сборка проекта
1. Установите Python версии 3.12
2. Перейдите в папку проекта
3. Установите зависимости
    ```
    python -m venv .venv
    .venv\Scripts\activate
    pip install -r requirements.txt
    ```
4. Сборка: `build.bat`
5. Готово: `dist\packgraph.exe`


## Тесты

```
test\test1.bat
test\test2.bat
test\test3.bat
test\test4.bat
test\test5.bat
```