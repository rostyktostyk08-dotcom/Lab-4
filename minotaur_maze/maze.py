import random
import math


# СПИСОК КОМНАТ (list)
rooms = [
    "start",
    "corridor1",
    "corridor2",
    "trap",
    "hall",
    "exit"
]

# СЛОВАРЬ ПЕРЕХОДОВ (dict): комната -> {направление: новая_комната}
transitions = {
    "start": {
        "north": "corridor1"
    },
    "corridor1": {
        "south": "start",
        "east": "corridor2"
    },
    "corridor2": {
        "west": "corridor1",
        "north": "trap",
        "south": "hall"
    },
    "trap": {
        "south": "corridor2"
    },
    "hall": {
        "west": "corridor2",
        "east": "exit"
    },
    "exit": {
        "west": "hall"
    }
}

# СЛОВАРЬ ОПИСАНИЙ КОМНАТ (dict)
descriptions = {
    "start": "Вы находитесь у входа в лабиринт. Стены покрыты мхом.",
    "corridor1": "Длинный коридор. Паутина свисает с потолка.",
    "corridor2": "Перекрёсток.",
    "trap": "Опасное место! На полу блестит меч.",
    "hall": "Огромный зал с колоннами. Впереди виднеется выход.",
    "exit": "Выход из лабиринта. Дневной свет слепит глаза."
}

# СЛОВАРЬ ПРЕДМЕТОВ В КОМНАТАХ (dict)
items_in_rooms = {
    "corridor2": "thread",
    "trap": "sword"
}

# КООРДИНАТЫ КОМНАТ ДЛЯ РАСЧЁТА РАССТОЯНИЯ (dict)
coordinates = {
    "start": (0, 0),
    "corridor1": (0, 1),
    "corridor2": (1, 1),
    "trap": (1, 2),
    "hall": (1, 0),
    "exit": (2, 0)
}

# СЛУЧАЙНЫЕ СОБЫТИЯ (list)
random_events = [
    "Вы слышите шорох за стеной... Кто-то наблюдает за вами.",
    "Небольшой обвал! Путь позади вас частично завален камнями.",
    "На стене найдена древняя подсказка: 'Минотавр боится света'.",
    "Вы чувствуете холодное дыхание из темноты.",
    "Где-то вдалеке раздаётся тяжёлый шаг.",
    "Вы находите старый факел, но он уже не горит."
]


def show_help():
    """Показать список доступных команд"""
    print("\n" + "=" * 50)
    print("ДОСТУПНЫЕ КОМАНДЫ:")
    print("  help                  - показать этот список")
    print("  look                  - осмотреть комнату")
    print("  go <направление>      - двигаться (north/south/east/west)")
    print("  take <предмет>        - взять предмет")
    print("  use <предмет>         - использовать предмет")
    print("  stats                 - показать статистику")
    print("  visited               - показать посещённые комнаты")
    print("  exit                  - выйти из игры")
    print("=" * 50)


def describe(room):
    return descriptions.get(room, "Неизвестная комната.")


def move(room, direction):
    if room in transitions and direction in transitions[room]:
        new_room = transitions[room][direction]
        return new_room, True
    return room, False


def get_items_in_room(room):
    return items_in_rooms.get(room, "")


def calculate_distance(room1, room2):
    if room1 in coordinates and room2 in coordinates:
        x1, y1 = coordinates[room1]
        x2, y2 = coordinates[room2]
        return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
    return 0.0


def visited_labels(visited):
    labels = []
    for i, room in enumerate(sorted(visited), start=1):
        labels.append(f"{i}. {room}")
    return labels


def get_long_rooms(rooms_list):
    return [r for r in rooms_list if len(r) > 5]


def get_uppercase_visited(visited_set):
    return [r.upper() for r in visited_set]


def random_noise():
    if random.random() < 0.2:
        return random.choice(random_events)
    return ""