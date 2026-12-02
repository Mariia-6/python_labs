import re
from datetime import date, datetime

DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
REQUIRED_KEYS = ("fio", "birthdate", "group", "gpa")


def _parse_birthdate(birthdate: str) -> date:
    if not isinstance(birthdate, str) or not DATE_RE.fullmatch(birthdate):
        raise ValueError(f"Некорректный формат даты '{birthdate}'. Ожидается YYYY-MM-DD")
    try:
        return datetime.strptime(birthdate, "%Y-%m-%d").date()
    except ValueError as e:
        raise ValueError(f"Несуществующая календарная дата '{birthdate}'") from e


def validate_student(student: dict) -> None:
    if not isinstance(student, dict):
        raise ValueError("Запись студента должна быть словарём")

    missing = [key for key in REQUIRED_KEYS if key not in student]
    if missing:
        raise ValueError(f"Отсутствуют обязательные поля: {', '.join(missing)}")

    fio = student["fio"]
    if not isinstance(fio, str) or not fio.strip():
        raise ValueError("Поле 'fio' должно быть непустой строкой")

    bdate = _parse_birthdate(student["birthdate"])
    if bdate > date.today():
        raise ValueError("Дата рождения не может быть в будущем")

    group = student["group"]
    if not isinstance(group, str) or not group.strip():
        raise ValueError("Поле 'group' должно быть непустой строкой")

    gpa = student["gpa"]
    if isinstance(gpa, bool) or not isinstance(gpa, (int, float)):
        raise ValueError("Поле 'gpa' должно быть числом (int или float)")
    if not (0.0 <= float(gpa) <= 5.0):
        raise ValueError(f"Значение 'gpa' ({gpa}) должно быть в диапазоне от 0.0 до 5.0")


def make_student(fio: str, birthdate: str, group: str, gpa: float) -> dict:
    student = {
        "fio": fio.strip() if isinstance(fio, str) else fio,
        "birthdate": birthdate.strip() if isinstance(birthdate, str) else birthdate,
        "group": group.strip() if isinstance(group, str) else group,
        "gpa": float(gpa) if isinstance(gpa, (int, float)) and not isinstance(gpa, bool) else gpa,
    }
    validate_student(student)
    return student


def student_age(student: dict, on_date: date | None = None) -> int:
    validate_student(student)
    bdate = _parse_birthdate(student["birthdate"])
    today = on_date if on_date is not None else date.today()

    age = today.year - bdate.year
    if (today.month, today.day) < (bdate.month, bdate.day):
        age -= 1
    return age


def student_to_dict(student: dict) -> dict:
    validate_student(student)
    return {
        "fio": student["fio"].strip(),
        "birthdate": student["birthdate"].strip(),
        "group": student["group"].strip(),
        "gpa": float(student["gpa"]),
    }


def student_from_dict(raw: dict) -> dict:
    if not isinstance(raw, dict):
        raise ValueError("Ожидается словарь с данными студента")
    missing = [key for key in REQUIRED_KEYS if key not in raw]
    if missing:
        raise ValueError(f"В словаре отсутствуют поля: {', '.join(missing)}")

    return make_student(
        fio=raw["fio"],
        birthdate=raw["birthdate"],
        group=raw["group"],
        gpa=raw["gpa"],
    )
