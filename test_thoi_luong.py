
from thoi_luong import Playlist, total_seconds, longest_song, format_duration


def make_playlist(songs):
    playlist = Playlist()
    for song in songs:
        playlist.add_last(song)
    return playlist


def test_total_seconds():
    p = make_playlist([
        "ZM001 - 215",
        "ZM002 - 95",
        "ZM003 - 248",
        "ZM004 - 185"
    ])
    assert total_seconds(p) == 743


def test_total_seconds_danh_sach_rong():
    assert total_seconds(Playlist()) == 0


def test_longest_song():
    p = make_playlist([
        "ZM001 - 215",
        "ZM002 - 95",
        "ZM003 - 248",
        "ZM004 - 185"
    ])
    assert longest_song(p) == "ZM003 - 248"


def test_longest_song_bang_nhau():
    p = make_playlist(["ZM001 - 200", "ZM002 - 200"])
    assert longest_song(p) == "ZM001 - 200"


def test_longest_song_danh_sach_rong():
    assert longest_song(Playlist()) is None


def test_format_duration():
    assert format_duration(65) == "1:05"
    assert format_duration(185) == "3:05"
    assert format_duration(60) == "1:00"
    assert format_duration(9) == "0:09"


def test_khong_lam_thay_doi_danh_sach():
    p = make_playlist(["ZM001 - 215", "ZM002 - 95"])
    head = p.head
    total_seconds(p)
    longest_song(p)
    assert p.head is head
    assert p.to_text() == "ZM001 - 215 -> ZM002 - 95 -> None"
