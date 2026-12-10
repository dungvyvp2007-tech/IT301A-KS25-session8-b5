PHAN TICH VA THIET KE: TIKI ORDER NOTICES CLI

1. INPUT / OUTPUT

Lop NoticeFeed (danh sach lien ket don, luu head va size; khong dung list Python de luu):
- add_first(text):
  + Dau vao: text (str)
  + Truong hop hop le: them node moi chua text vao ngay truoc head, cap nhat head va tang size len 1 trong O(1), khong duyet danh sach.
  + Bay 1: node moi tro thanh vi tri thu 1 (head).
- latest(k):
  + Dau vao: k (int)
  + Truong hop hop le: duyet tu head theo next toi da min(k, size) buoc, tra ve list[str] theo thu tu tu moi nhat den cu hon.
  + Bay 2: neu size == 0 tra ve []; neu k > size tra ve toan bo size thong bao hien co.
- get_at(i):
  + Dau vao: i (int)
  + Truong hop hop le: duyet i - 1 buoc tu head theo next, tra ve value cua node thu i (thu tu 1 la head, thu size la cuoi).
  + Bay 1 & Bay 4: neu i < 1 hoac i > size hoac danh sach rong, tra ve None.

Cac chuc nang CLI (main.py):
- Chuc nang 1 (Xem k thong bao moi nhat):
  + Hop le: nhap k nguyen duong, in toi da k thong bao danh so 1..m (m = min(k, size)).
  + Bay 2 & Bay 4: k > size in tat ca; bang rong in "Chua co thong bao nao."; k khong phai so nguyen duong in thong bao loi va quay lai menu.
- Chuc nang 2 (Them thong bao):
  + Hop le: noi dung sau strip() co do dai 1..60 ky tu -> them vao dau, in "Da them. Co <size> thong bao.".
  + Bay 4: noi dung rong hoac > 60 ky tu -> khong them, in thong bao loi va quay lai menu.
- Chuc nang 3 (Xem thong bao thu i):
  + Hop le: nhap i trong khoang 1..size -> in noi dung thong bao thu i.
  + Bay 1 & Bay 4: i ngoai 1..size hoac khong phai so nguyen duong -> in thong bao loi kem size hien tai va quay lai menu.
- Chuc nang 4 (Do so sanh voi list):
  + Chon 1: them n phan tu vao dau (n = 10000, 20000, 40000), in bang n | list (ms) | danh sach lien ket (ms).
  + Chon 2: doc 200 vi tri rai deu (n = 2000, 4000, 8000), dung du lieu truoc khi bam gio (Bay 3), in bang n | list (ms) | danh sach lien ket (ms).
  + Bay 4: chon sai menu phu -> in loi va quay lai menu chinh.
- Chuc nang 5 (Thoat):
  + In loi chao va dung vong lap sach se.
- Nhap sai menu chinh:
  + In thong bao lua chon khong hop le va in lai menu chinh.

Luong xu ly chinh (ma gia):
KHOI TAO feed <- make_feed()
LAP VO HAN:
    IN menu chinh (1..5)
    NHAP chon <- input("Chon chuc nang (1-5): ").strip()
    NEU chon == "1":
        NHAP raw_k
        k <- parse_count(raw_k)
        NEU k is None: IN loi so nguyen duong
        NGUOC LAI: IN feed.latest(k) danh so tu 1 (hoac thong bao rong)
    NGUOC LAI NEU chon == "2":
        NHAP content.strip()
        NEU do dai < 1 HOAC do dai > 60: IN loi do dai 1..60
        NGUOC LAI: feed.add_first(content); IN "Da them. Co " + feed.size + " thong bao."
    NGUOC LAI NEU chon == "3":
        NHAP raw_i
        idx <- parse_count(raw_i)
        NEU idx is None HOAC idx > feed.size: IN loi khoang 1..feed.size
        NGUOC LAI: IN feed.get_at(idx)
    NGUOC LAI NEU chon == "4":
        IN menu phu (1..2); NHAP sub
        NEU sub == "1": do them n = 10000, 20000, 40000 vao dau cho list va linked list; IN bang
        NGUOC LAI NEU sub == "2": voi n = 2000, 4000, 8000, dung du lieu ngoai do gio, do doc 200 vi tri rai deu; IN bang
        NGUOC LAI: IN loi lua chon khong hop le
    NGUOC LAI NEU chon == "5":
        IN tam biet; THOAT
    NGUOC LAI:
        IN loi lua chon khong hop le


2. BIG-O THOI GIAN

- Them n phan tu vao dau:
  + list Python: O(n^2) tong (moi lan insert(0, ...) phai doi toan bo phan tu hien co sang phai -> O(n) moi lan).
  + Danh sach lien ket don: O(n) tong (moi lan add_first chi gan con tro head va tang size -> O(1) moi lan, khong can duyet).
- Doc vi tri thu i (dem tu 1):
  + list Python: O(1) moi lan truy cap (truy cap chi so truc tiep lst[i - 1], khong can di qua cac phan tu trung gian).
  + Danh sach lien ket don: O(i) moi lan (O(n) truong hop xau nhat khi i gan size, do phai di qua i - 1 node tu head theo next).


3. BANG SO DO CHUC NANG 4 VA KHI N GAP DOI

Phep do 1 - Them vao dau (n = 10000, 20000, 40000):
- list (ms): tang khoang ~4 lan moi lan n gap doi (khop O(n^2), vi n tang 2 lan thi n^2 tang 4 lan; tham khao de: 15.21 -> 77.09 -> 287.33 ms).
- danh sach lien ket (ms): tang khoang ~2 lan moi lan n gap doi (khop O(n) tuyen tinh; tham khao de: 2.58 -> 6.02 -> 10.40 ms).

Phep do 2 - Doc 200 vi tri rai deu (n = 2000, 4000, 8000):
- list (ms): gan nhu khong tang (xap xi ~1x, rat nho ~0.00-0.02 ms, khop O(1) moi phep doc).
- danh sach lien ket (ms): tang khoang ~2 lan moi lan n gap doi (khop O(n) vi do dai danh sach tang gap doi lam so node phai di qua trung binh tang gap doi; tham khao de: 3.60 -> 7.67 -> 14.88 ms).

(Luu y: so lieu thuc te khi chay tren may se bien dong nhe theo CPU, tai he thong va phien ban Python, nhung ty le tang khi n gap doi van tuan theo quy luat Big-O tren.)


4. KET LUAN CHO TIKI

- Man hinh nhan / cap nhat thong bao moi nhat va xem k thong bao dau: nen dung danh sach lien ket don (hoac cau truc chen dau O(1)) vi them lien tuc o dau khong bi tro cham khi so luong thong bao len den hang chuc nghin.
- Man hinh xem ngau nhien hoac nhay den vi tri i sau trong lich su dai: danh sach lien ket don cham hon do phai duyet tung node (O(i)), nen voi nhu cau truy cap vi tri/trang nhanh tren du lieu lon, he thong can ket hop phan trang/gioi han so luong tai hoac dung cau truc ho tro truy cap chi so/mang theo trang.