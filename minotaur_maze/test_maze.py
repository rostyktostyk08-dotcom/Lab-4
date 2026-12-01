import unittest
from maze import (
    rooms,
    transitions,
    describe,
    move,
    visited_labels,
    get_long_rooms,
    get_uppercase_visited,
    get_items_in_room,
    calculate_distance
)


class TestMove(unittest.TestCase):
    """Тесты функции move(room, direction)"""

    def test_move_success(self):
        """Тест успешного перемещения"""
        new_room, success = move("start", "north")
        self.assertTrue(success)
        self.assertEqual(new_room, "corridor1")

    def test_move_fail(self):
        """Тест неудачного перемещения (нет такого направления)"""
        new_room, success = move("start", "south")
        self.assertFalse(success)
        self.assertEqual(new_room, "start")

    def test_move_invalid_room(self):
        """Тест перемещения из несуществующей комнаты"""
        new_room, success = move("invalid_room", "north")
        self.assertFalse(success)

    def test_move_corridor1_east(self):
        """Тест перемещения из corridor1 на восток"""
        new_room, success = move("corridor1", "east")
        self.assertTrue(success)
        self.assertEqual(new_room, "corridor2")

    def test_move_hall_east(self):
        """Тест перемещения из hall на восток (к выходу)"""
        new_room, success = move("hall", "east")
        self.assertTrue(success)
        self.assertEqual(new_room, "exit")


class TestDescribe(unittest.TestCase):
    """Тесты функции describe(room)"""

    def test_describe_start(self):
        """Тест описания стартовой комнаты"""
        desc = describe("start")
        self.assertIn("входа", desc)
        self.assertIn("мхом", desc)

    def test_describe_corridor1(self):
        """Тест описания corridor1"""
        desc = describe("corridor1")
        self.assertIn("коридор", desc)
        self.assertIn("паутина", desc.lower())

    def test_describe_exit(self):
        """Тест описания комнаты exit"""
        desc = describe("exit")
        self.assertIn("выход", desc.lower())  # Приводим к нижнему регистру

    def test_describe_unknown_room(self):
        """Тест описания неизвестной комнаты"""
        desc = describe("unknown_room")
        self.assertEqual(desc, "Неизвестная комната.")

    def test_describe_trap(self):
        """Тест описания комнаты trap"""
        desc = describe("trap")
        self.assertIn("меч", desc)


class TestVisitedLabels(unittest.TestCase):
    """Тесты функции visited_labels(visited)"""

    def test_visited_labels_empty(self):
        """Тест с пустым множеством"""
        labels = visited_labels(set())
        self.assertEqual(labels, [])

    def test_visited_labels_single(self):
        """Тест с одной комнатой"""
        visited = {"start"}
        labels = visited_labels(visited)
        self.assertEqual(len(labels), 1)
        self.assertEqual(labels[0], "1. start")

    def test_visited_labels_multiple(self):
        """Тест с несколькими комнатами"""
        visited = {"start", "corridor1", "hall"}
        labels = visited_labels(visited)
        self.assertEqual(len(labels), 3)
        # Проверяем, что все метки содержат номера
        for label in labels:
            self.assertIn(".", label)

    def test_visited_labels_sorted(self):
        """Тест сортировки меток"""
        visited = {"hall", "start", "corridor1"}
        labels = visited_labels(visited)
        # Проверяем, что метки отсортированы по алфавиту
        room_names = [label.split(". ")[1] for label in labels]
        self.assertEqual(room_names, sorted(room_names))


class TestLongRooms(unittest.TestCase):
    """Тесты функции get_long_rooms(rooms_list)"""

    def test_long_rooms_filter(self):
        """Тест фильтрации комнат с именем > 5 символов"""
        long_rooms = get_long_rooms(rooms)
        for room in long_rooms:
            self.assertGreater(len(room), 5)

    def test_long_rooms_contains_corridor1(self):
        """Тест: corridor1 должна быть в списке (len=9 > 5)"""
        long_rooms = get_long_rooms(rooms)
        self.assertIn("corridor1", long_rooms)

    def test_long_rooms_contains_corridor2(self):
        """Тест: corridor2 должна быть в списке"""
        long_rooms = get_long_rooms(rooms)
        self.assertIn("corridor2", long_rooms)

    def test_long_rooms_not_contains_start(self):
        """Тест: start не должна быть в списке (len=5, не > 5)"""
        long_rooms = get_long_rooms(rooms)
        self.assertNotIn("start", long_rooms)

    def test_long_rooms_not_contains_hall(self):
        """Тест: hall не должна быть в списке (len=4)"""
        long_rooms = get_long_rooms(rooms)
        self.assertNotIn("hall", long_rooms)

    def test_long_rooms_empty_list(self):
        """Тест с пустым списком"""
        long_rooms = get_long_rooms([])
        self.assertEqual(long_rooms, [])


class TestUppercaseVisited(unittest.TestCase):
    """Тесты функции get_uppercase_visited(visited_set)"""

    def test_uppercase_visited(self):
        """Тест преобразования в верхний регистр"""
        visited = {"start", "corridor1"}
        upper = get_uppercase_visited(visited)
        self.assertIn("START", upper)
        self.assertIn("CORRIDOR1", upper)

    def test_uppercase_visited_empty(self):
        """Тест с пустым множеством"""
        upper = get_uppercase_visited(set())
        self.assertEqual(upper, [])

    def test_uppercase_visited_all_caps(self):
        """Тест: все элементы в верхнем регистре"""
        visited = {"hall", "trap"}
        upper = get_uppercase_visited(visited)
        for item in upper:
            self.assertEqual(item, item.upper())


class TestItemsInRoom(unittest.TestCase):
    """Дополнительные тесты для функции get_items_in_room"""

    def test_items_corridor2(self):
        """Тест: в corridor2 лежит нить"""
        item = get_items_in_room("corridor2")
        self.assertEqual(item, "thread")

    def test_items_trap(self):
        """Тест: в trap лежит меч"""
        item = get_items_in_room("trap")
        self.assertEqual(item, "sword")

    def test_items_empty_room(self):
        """Тест: в пустой комнате нет предметов"""
        item = get_items_in_room("start")
        self.assertEqual(item, "")


class TestCalculateDistance(unittest.TestCase):
    """Дополнительные тесты для функции calculate_distance"""

    def test_distance_start_to_corridor1(self):
        """Тест: расстояние от start до corridor1 = 1.0"""
        dist = calculate_distance("start", "corridor1")
        self.assertAlmostEqual(dist, 1.0)

    def test_distance_same_room(self):
        """Тест: расстояние от комнаты до самой себя = 0"""
        dist = calculate_distance("start", "start")
        self.assertAlmostEqual(dist, 0.0)

    def test_distance_invalid_room(self):
        """Тест: расстояние с несуществующей комнатой = 0"""
        dist = calculate_distance("start", "invalid")
        self.assertAlmostEqual(dist, 0.0)


if __name__ == "__main__":
    unittest.main()