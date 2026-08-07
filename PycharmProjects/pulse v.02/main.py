notes = [{"text": "Идея для проекта", "tags": ["work", "idea"], "created": "2026-01-15"}]
while True:
    print("1 - Добавить заметку")
    print("2 — Просмотреть все заметки")
    print("3 — Поиск по слову")
    print("4 — Фильтр по тегу")
    print("5 — Удалить заметку по номеру")
    print("6 — Статистика")
    print("7 — Выход")
    cmd = input("Выберите команду: ").strip()
    if cmd == "1":
        text = input("Напишите текст заметки: ").strip()
        tag = input("Напишите тег: ").strip()
        notes.append({"text": text, "tag": tag})
        print("Заметка добавлена")
    elif cmd == "2":
        print(f"\n--- Заметки ({len(notes)})---")
        for i, n in enumerate(notes, start=1):
            print(f"{i}. {n['text']} {n['tags']}")
    elif cmd == "3":
        keyword = input("Введите ключевое слово: ").strip().lower()
        res = [note for note in notes if keyword in note["text"]]
        if res:
            print(f"Найдено: {len(res)}")
            for i, note in enumerate(res, start=1):
                print(f"{i}. {note['text']} {note['tags']}")
        else:
            print("Такой заметки нет")
    elif cmd == "4":
        keyword = input("Введите тег: ").strip().lower()
        filtered = [note for note in notes if keyword in note["tags"]]
        if filtered:
            for note in filtered:
                print(f"{note['text']} {note['tags']}")
        else:
            print("Заметки с таким тегом нет")
    elif cmd == "5":
        number = int(input("Выберите заметку: "))
        if 0 <= number <= len(notes):
            del notes[number - 1]
            print("Заметка успешно удалена")
        else:
            print("Такой заметки нет")
    elif cmd == "6":
        total = len(notes)
        unique_tags = {tag for note in notes for tag in note["tags"]}
        print(f"Всего: {total}")
        print(f"Уникальных заметок: {len(unique_tags)}")
        n = {}
        for note in notes:
            for tag in note["tags"]:
                n[tag] = n.get(tag, 0) + 1
        n = sorted(n.items(), key=lambda x: x[1], reverse=True)
        print("Топ три частых тега: ")
        for i in n[:3]:
            print(i[0])
    elif cmd == "7":
        print("До свидания!")
        break
    else:
        print("Такой команды нет")

