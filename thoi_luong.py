
"""Thống kê thời lượng danh sách phát. Mỗi node giữ chuỗi "MÃ_BÀI - SỐ_GIÂY"."""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class Playlist:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def add_first(self, value):
        node = Node(value, self.head)
        self.head = node
        if self.tail is None:
            self.tail = node
        self.size += 1

    def add_last(self, value):
        node = Node(value)
        if self.head is None:
            self.head = node
            self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self.size += 1

    def find(self, value):
        position = 0
        current = self.head
        while current is not None:
            if current.value == value:
                return position
            current = current.next
            position += 1
        return None

    def to_text(self):
        parts = []
        current = self.head
        while current is not None:
            parts.append(current.value)
            current = current.next
        return " -> ".join(parts + ["None"])


def total_seconds(playlist):
    total = 0
    current = playlist.head

    while current is not None:
        total += int(current.value.split(" - ")[1])
        current = current.next

    return total


def longest_song(playlist):
    if playlist.head is None:
        return None

    best = playlist.head
    current = playlist.head.next

    while current is not None:
        if int(current.value.split(" - ")[1]) > int(best.value.split(" - ")[1]):
            best = current
        current = current.next

    return best.value


def format_duration(seconds):
    minutes = seconds // 60
    rest = seconds % 60
    return str(minutes) + ":" + str(rest).zfill(2)


if __name__ == "__main__":
    playlist = Playlist()
    for song in ["ZM001 - 215", "ZM002 - 95", "ZM003 - 248", "ZM004 - 185"]:
        playlist.add_last(song)
    print("Tổng thời lượng:", format_duration(total_seconds(playlist)))
    print("Bài dài nhất:", longest_song(playlist))
    print("Thời lượng bài ZM004:", format_duration(185))

    empty = Playlist()
    print("Tổng thời lượng danh sách mới:", format_duration(total_seconds(empty)))
    print("Bài dài nhất của danh sách mới:", longest_song(empty))
