import argparse
from src.lab08.models import make_student
from src.lab09.group import (
    add_student,
    find_students,
    list_students,
    remove_student,
    update_student,
)

#консольный интерфейс


#форм-ая табл, текст по левому кр в колонке 25 символов, gpa с 2 зн. после ,
def print_table(students: list[dict]) -> None:
    if not students:
        print("Список студентов пуст.")
        return

    print(f"{'ФИО':<25} | {'Дата рожд.':<12} | {'Группа':<12} | {'GPA':<5}")
    print("-" * 62)
    for st in students:
        print(f"{st['fio']:<25} | {st['birthdate']:<12} | {st['group']:<12} | {st['gpa']:<5.2f}")



def main() -> None:
    parser = argparse.ArgumentParser(description="CLI для управления базой студентов (CSV)")
    parser.add_argument( #общий флаг на пути к БД(до подкоманды), добавление --path к корневому аргументу
        "--path",
        default="data/lab09/students.csv",
        help="Путь к CSV-файлу базы (по умолчанию data/lab09/students.csv)",
    )
    subparsers = parser.add_subparsers(dest="cmd", required=True, help="Доступные команды") #обязат. подкоманды

    # list
    p_list = subparsers.add_parser("list", help="Показать список всех студентов")
    p_list.add_argument("--sort-by", choices=["fio", "birthdate", "group", "gpa"], help="Поле для сортировки")

    # add
    p_add = subparsers.add_parser("add", help="Добавить нового студента")
    p_add.add_argument("--fio", required=True, help="ФИО студента")
    p_add.add_argument("--birthdate", required=True, help="Дата рождения (YYYY-MM-DD)")
    p_add.add_argument("--group", required=True, help="Учебная группа")
    p_add.add_argument("--gpa", type=float, required=True, help="Средний балл (0.0 - 5.0)")

    # find
    p_find = subparsers.add_parser("find", help="Найти студентов по подстроке в ФИО")
    p_find.add_argument("--query", required=True, help="Подстрока для поиска")

    # update
    p_upd = subparsers.add_parser("update", help="Обновить данные студента по точному ФИО")
    p_upd.add_argument("--fio", required=True, help="Текущее ФИО студента")
    p_upd.add_argument("--new-fio", help="Новое ФИО")
    p_upd.add_argument("--birthdate", help="Новая дата рождения (YYYY-MM-DD)")
    p_upd.add_argument("--group", help="Новая группа")
    p_upd.add_argument("--gpa", type=float, help="Новый GPA")

    # remove
    p_rem = subparsers.add_parser("remove", help="Удалить студента по точному ФИО")
    p_rem.add_argument("--fio", required=True, help="ФИО студента для удаления")

    args = parser.parse_args()

    try: #ошибки вал-ции и отсут. ф. - красиво завершает CLI без красного Traceback
        if args.cmd == "list":
            print_table(list_students(args.path, sort_by=args.sort_by))

        elif args.cmd == "add":
            st = make_student(args.fio, args.birthdate, args.group, args.gpa)
            add_student(args.path, st)
            print(f"Студент '{st['fio']}' успешно добавлен.")

        elif args.cmd == "find":
            print_table(find_students(args.path, args.query))

        elif args.cmd == "update": #словарь только из реально переданных флагов
            fields = {}
            if args.new_fio is not None:
                fields["fio"] = args.new_fio
            if args.birthdate is not None:
                fields["birthdate"] = args.birthdate
            if args.group is not None:
                fields["group"] = args.group
            if args.gpa is not None:
                fields["gpa"] = args.gpa

            if not fields:
                parser.error("Укажите хотя бы одно поле для обновления (--new-fio, --birthdate, --group, --gpa)")

            if update_student(args.path, args.fio, **fields):
                print(f"Данные студента '{args.fio}' обновлены.")
            else:
                print(f"Студент '{args.fio}' не найден.")

        elif args.cmd == "remove":
            deleted = remove_student(args.path, args.fio)
            print(f"Удалено записей: {deleted}")

    except (ValueError, FileNotFoundError) as err:
        parser.error(str(err))


if __name__ == "__main__":
    main()