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
