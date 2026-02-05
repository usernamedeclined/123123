day = input().strip().lower()
if day in ("суббота", "воскресенье"):
    print("Выходной")
else:
    print("Работа")