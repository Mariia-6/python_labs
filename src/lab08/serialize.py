import json
from pathlib import Path
from src.lab08.models import student_from_dict, student_to_dict


def students_to_json(students: list[dict], path: str | Path) -> None:
    if not isinstance(students, list):
        raise ValueError("Ожидается список студентов (list)")

    serialized = [student_to_dict(st) for st in students]
    dst = Path(path)
    dst.parent.mkdir(parents=True, exist_ok=True)

    with dst.open("w", encoding="utf-8") as f:
        json.dump(serialized, f, ensure_ascii=False, indent=2)


def students_from_json(path: str | Path) -> list[dict]:
    src = Path(path)
    if not src.exists():
        raise FileNotFoundError(f"Файл {path} не найден")

    try:
        with src.open("r", encoding="utf-8") as f:
            data = json.load(f)
    except json.JSONDecodeError as e:
        raise ValueError(f"Некорректный JSON в файле {path}") from e

    if not isinstance(data, list):
        raise ValueError("Корневым элементом JSON должен быть список объектов")

    return [student_from_dict(item) for item in data]
