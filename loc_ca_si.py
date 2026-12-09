"""Bỏ mọi bài của một ca sĩ khỏi danh sách phát: danh sách liên kết đơn, mỗi node giữ chuỗi "MÃ_BÀI - TÊN_BÀI - CA_SĨ"."""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class ArtistPlaylist:
    def __init__(self):
        self.head = None    # bài đầu danh sách phát
        self.tail = None    # bài cuối danh sách phát
        self.size = 0       # số bài

    # ---------- Phương thức phụ ----------

    def _normalize_artist(self, artist):
        """Bỏ khoảng trắng hai đầu, viết hoa chữ cái đầu mỗi từ: "  hoàng lan " -> "Hoàng Lan"."""
        return artist.strip().title()

    def _artist_of(self, song_text):
        """Lấy tên ca sĩ từ chuỗi "MÃ - TÊN - CA_SĨ": phần đứng sau dấu " - " cuối cùng.
        Tách từ bên phải một lần để tên bài có chứa " - " cũng không làm sai."""
        return song_text.rsplit(" - ", 1)[1]

    # ---------- Bốn chức năng ----------

    def add_song(self, code, title, artist):
        """Thêm một bài vào cuối danh sách phát. Trả về thông báo (xem đề, mục 2.1)."""
        # Chuẩn hóa: mã viết hoa, tên bài bỏ khoảng trắng thừa, ca sĩ viết hoa chữ cái đầu mỗi từ.
        clean_code = code.strip().upper()
        clean_title = title.strip()
        clean_artist = self._normalize_artist(artist)
        song_text = clean_code + " - " + clean_title + " - " + clean_artist

        new_node = Node(song_text)

        if self.tail is None:
            # Danh sách đang rỗng: node mới vừa là đầu vừa là cuối.
            self.head = new_node
            self.tail = new_node
        else:
            # Có tail nên nối thẳng vào sau tail, không cần duyệt cả danh sách: O(1).
            self.tail.next = new_node   # nối node cuối cũ tới node mới
            self.tail = new_node        # rồi mới dời tail sang node mới

        self.size += 1
        return "Đã thêm: " + song_text

    def count_by_artist(self, artist):
        """Trả về số bài của ca sĩ artist trong danh sách phát (xem đề, mục 2.2)."""
        target_artist = self._normalize_artist(artist)

        count = 0
        current = self.head
        while current is not None:
            if self._artist_of(current.value) == target_artist:
                count += 1
            current = current.next
        return count

    def remove_by_artist(self, artist):
        """Bỏ mọi bài của ca sĩ artist. Trả về thông báo (xem đề, mục 2.3)."""
        target_artist = self._normalize_artist(artist)
        removed_count = 0

        # Bước 1: gỡ các bài ở ĐẦU danh sách. Đầu danh sách không có node đứng trước nên phải xử lý riêng:
        # dời head sang node kế tiếp. Dùng while (không phải if) vì có thể nhiều bài liền nhau ở đầu.
        while self.head is not None and self._artist_of(self.head.value) == target_artist:
            self.head = self.head.next
            removed_count += 1
            self.size -= 1

        # Bước 2: nếu gỡ hết thì danh sách rỗng, tail cũng phải về None.
        if self.head is None:
            self.tail = None
        else:
            # Bước 3: duyệt phần còn lại, giữ HAI con trỏ:
            #   previous: node cuối cùng đã chắc chắn được GIỮ LẠI (head hiện tại chắc chắn được giữ)
            #   current : node đang xét, luôn đứng ngay sau previous
            previous = self.head
            current = self.head.next

            while current is not None:
                if self._artist_of(current.value) == target_artist:
                    # Gỡ current: nối previous qua mặt nó tới node sau.
                    previous.next = current.next
                    removed_count += 1
                    self.size -= 1
                    # KHÔNG dời previous (previous vẫn là node được giữ cuối cùng).
                    # current lấy lại node đứng ngay sau previous, để bài liền sau bài vừa gỡ cũng được kiểm tra.
                    current = previous.next
                else:
                    # Giữ current: previous và current cùng tiến một bước.
                    previous = current
                    current = current.next

            # Bước 4: khi duyệt xong, previous là node được giữ cuối cùng, nên đó là tail mới.
            # (previous.next đã là None do các lần nối ở trên, hoặc vốn đã là None.)
            self.tail = previous

        if removed_count == 0:
            return "Không có bài nào của " + target_artist + "."
        return "Đã bỏ " + str(removed_count) + " bài của " + target_artist + "."

    def to_lines(self):
        """Trả về list các dòng hiển thị danh sách phát (xem đề, mục 2.4)."""
        if self.head is None:
            return ["Danh sách phát đang trống."]

        lines = []
        number = 1
        current = self.head
        while current is not None:
            lines.append(str(number) + ". " + current.value)
            number += 1
            current = current.next
        return lines


if __name__ == "__main__":
    playlist = ArtistPlaylist()
    print(playlist.add_song("ZM001", "Bình minh trên phố", "Hoàng Lan"))
    print(playlist.add_song("  zm002 ", " Mưa đêm ", "  hoàng lan "))
    print(playlist.add_song("ZM003", "Đường về nhà", "Minh Khôi"))
    print(playlist.add_song("ZM004", "Phố cũ", "Hoàng Lan"))
    print(playlist.add_song("ZM005", "Gió qua thềm", "Thu An"))
    print(playlist.add_song("ZM006", "Ngày nắng", "Thu An"))
    print("Số bài của Hoàng Lan:", playlist.count_by_artist(" HOÀNG LAN "))
    print(playlist.remove_by_artist("hoàng lan"))
    for line in playlist.to_lines():
        print(line)
    print(playlist.remove_by_artist("Hoàng Lan"))
    print(playlist.remove_by_artist("Thu An"))
    print("Số bài:", playlist.size, "| bài cuối:", playlist.tail.value)
    print(playlist.add_song("ZM007", "Đêm thành phố", "Minh Khôi"))
    print(playlist.remove_by_artist("minh khôi"))
    for line in playlist.to_lines():
        print(line)
