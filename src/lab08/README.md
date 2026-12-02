# Лабораторная работа 8 — Модель данных без классов: запись `Student` как словарь, валидация и сериализация

## Реализованные модули и функции

### 1. `src/lab08/models.py` — модель записи студента и валидация
Модель студента представлена в виде словаря со строгим набором ключей: `fio` (`str`), `birthdate` (`str` в формате `YYYY-MM-DD`), `group` (`str`), `gpa` (`float` от `0.0` до `5.0`).

* **`validate_student(student: dict) -> None`**
  * **Что делает:** проверяет структуру словаря, наличие всех обязательных ключей, непустоту строковых полей (`fio`, `group`), корректность формата и существование календарной даты рождения (не в будущем), а также принадлежность `gpa` диапазону `[0.0, 5.0]`.
  * **Вход / Выход:** словарь `student`; возвращает `None` при успехе или выбрасывает `ValueError` при нарушении правил.
* **`make_student(fio: str, birthdate: str, group: str, gpa: float) -> dict`**
  * **Что делает:** создаёт новый словарь студента, очищает крайние пробелы у строковых полей, приводит `gpa` к типу `float` и запускает `validate_student`.
  * **Вход / Выход:** значения четырёх полей; возвращает валидный словарь `dict`.
* **`student_age(student: dict, on_date: date | None = None) -> int`**
  * **Что делает:** вычисляет полных лет студента на указанную дату `on_date` (по умолчанию — на текущую дату `date.today()`), учитывая, прошёл ли уже день рождения в текущем году.
  * **Вход / Выход:** словарь `student` и опциональная дата `on_date`; возвращает возраст (`int`).
* **`student_to_dict(student: dict) -> dict`**
  * **Что делает:** валидирует запись и возвращает её нормализованную копию-словарь, готовую для сериализации в JSON (исходный словарь не изменяется).
* **`student_from_dict(raw: dict) -> dict`**
  * **Что делает:** восстанавливает и валидирует запись студента из «сырого» словаря (например, прочитанного из JSON).

### 2. `src/lab08/serialize.py` — сериализация и десериализация JSON
* **`students_to_json(students: list[dict], path: str | Path) -> None`**
  * **Что делает:** проверяет и преобразует список записей студентов через `student_to_dict` и сохраняет его в JSON-файл в кодировке `UTF-8` (`ensure_ascii=False, indent=2`).
* **`students_from_json(path: str | Path) -> list[dict]`**
  * **Что делает:** читает JSON-файл, проверяет, что корневым элементом является список, и восстанавливает каждую запись через `student_from_dict` с полной валидацией. При отсутствии файла выбрасывает `FileNotFoundError`, при ошибке формата или валидации — `ValueError`.

---

## Команды запуска и проверки

Успешная десериализация `students_input.json`, расчёт возраста и сохранение результата в `students_output.json`:
```bash
python -c "from src.lab08.serialize import students_from_json, students_to_json; from src.lab08.models import student_age; sts = students_from_json('data/lab08/students_input.json'); [print(s['fio'], s['group'], 'возраст:', student_age(s), 'GPA:', s['gpa']) for s in sts]; students_to_json(sts, 'data/lab08/students_output.json')"
```

Проверка обработки некорректных данных на `students_bad.json`:
```bash
python -c "from src.lab08.serialize import students_from_json; students_from_json('data/lab08/students_bad.json')"
```

---

## Скриншоты работы

![Успешная загрузка, расчёт возраста и сохранение](../../images/lab08/01_students_ok.png)

![Обработка ошибки валидации на некорректном JSON](../../images/lab08/02_students_bad.png)
