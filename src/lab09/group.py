import csv
from pathlib import Path
from src.lab08.models import REQUIRED_KEYS, make_student, student_from_dict

HEADER = list(REQUIRED_KEYS)  # ["fio", "birthdate", "group", "gpa"]

#проверка на наличие файла, создание род. папок, нового файла с записью заг-в
def ensure_storage(path: str | Path) -> None:
    file_path = Path(path)
    file_path.parent.mkdir(parents=True, exist_ok=True)
    if not file_path.exists() or file_path.stat().st_size == 0:
        with file_path.open("w", encoding="utf-8", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(HEADER)


def load_students(path: str | Path) -> list[dict]:
    file_path = Path(path)
    if not file_path.exists():
        raise FileNotFoundError(f"Файл хранилища {path} не найден")

#чтение csv построчно как словари, ключи из 1й строки, сверка с эталонами
    with file_path.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames or list(reader.fieldnames) != HEADER:
            raise ValueError(f"Некорректный заголовок CSV. Ожидается: {','.join(HEADER)}")

#проход по строкам данных, проверка кол-ва колонок, DR - подставит ключ или None, кидаем VE
        students: list[dict] = []
        for idx, row in enumerate(reader, start=2):
            if None in row or any(val is None for val in row.values()):
                raise ValueError(f"Нарушена структура столбцов в строке {idx}")
            raw = {
                "fio": row["fio"],
                "birthdate": row["birthdate"],
                "group": row["group"],
                "gpa": float(row["gpa"]),
            }
            students.append(student_from_dict(raw)) #прогон через валидатор

    return students


def save_students(path: str | Path, students: list[dict]) -> None:
    file_path = Path(path)
    file_path.parent.mkdir(parents=True, exist_ok=True)

#проверка всего списка студентов(чт не откр на w и не ст-ть данные), пишем заголовок и строки
    validated = [student_from_dict(st) for st in students]
    with file_path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=HEADER)
        writer.writeheader()
        writer.writerows(validated)

#проверка нов.ст-та, загрузка старых, сохранение
def add_student(path: str | Path, student: dict) -> None:
    ensure_storage(path)
    valid_student = student_from_dict(student)
    students = load_students(path)
    students.append(valid_student)
    save_students(path, students)

#если sort_by - проверка есть ли HEADER, сортируем
def list_students(path: str | Path, sort_by: str | None = None) -> list[dict]:
    ensure_storage(path)
    students = load_students(path)
    if sort_by is not None:
        if sort_by not in HEADER:
            raise ValueError(f"Неизвестное поле сортировки '{sort_by}'. Доступны: {', '.join(HEADER)}")
        students.sort(key=lambda st: st[sort_by], reverse=(sort_by == "gpa")) #только для gpa, чтобы отличники были сверху
    return students


#перевод запроса query  в ниж.рег. без пробелов и филььтр-я списка
def find_students(path: str | Path, query: str) -> list[dict]:
    ensure_storage(path)
    q = query.strip().lower()
    if not q:
        return []
    students = load_students(path)
    return [st for st in students if q in st["fio"].lower()]


#оставляем всех, кроме удал-го ФИО, считаем разницу и если хотя бы 1 удалили, перезаписываем файл
def remove_student(path: str | Path, fio: str) -> int:
    ensure_storage(path)
    target = fio.strip().lower()
    students = load_students(path)
    kept = [st for st in students if st["fio"].strip().lower() != target]
    removed_count = len(students) - len(kept)
    if removed_count > 0:
        save_students(path, kept)
    return removed_count


# **fields собирает перед-ые данные в словарь(упаковывает все переданные именованные аргументы)
def update_student(path: str | Path, fio: str, **fields) -> bool:
    ensure_storage(path)
    if not fields:
        raise ValueError("Не переданы поля для обновления")

    unknown = set(fields.keys()) - set(HEADER) #неизвестные ключи
    if unknown:
        raise ValueError(f"Неизвестные поля: {', '.join(unknown)}")

    target = fio.strip().lower()
    students = load_students(path)
    updated = False

    for i, st in enumerate(students):
        if st["fio"].strip().lower() == target: #1й ст-т с точным ФИО
            merged = {**st, **fields} #распаковываем старый сл-рь и поверх новые поля(перезаписывает старые) (распаковывает 2 словаря в 1 новый, поля из fields перезаписывают старые значения из st)
            students[i] = make_student(
                fio=merged["fio"],
                birthdate=merged["birthdate"],
                group=merged["group"],
                gpa=merged["gpa"],
            )
            updated = True
            break

    if updated:
        save_students(path, students)
    return updated