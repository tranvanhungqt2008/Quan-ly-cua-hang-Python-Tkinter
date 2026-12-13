import tkinter as tk
from tkinter import ttk
import importlib.util
from pathlib import Path

# Thư mục chứa main.py và hai file chức năng.
THU_MUC = Path(__file__).resolve().parent

MAU = {
    "nen": "#EEF4FB",
    "trang": "#FFFFFF",
    "xanh_dam": "#0B3F78",
    "xanh": "#1677D2",
    "xanh_nhat": "#D9ECFF",
    "xanh_la": "#DDF5E6",
    "chu": "#172B4D",
    "vien": "#B8C9DC",
}


def nap_file(ten_module, ten_file):
    """Nạp một file Python nằm cùng thư mục với main.py."""
    duong_dan = THU_MUC / ten_file
    if not duong_dan.is_file():
        raise FileNotFoundError(
            f"Không tìm thấy {ten_file}. Hãy để đủ 3 file trong cùng một thư mục."
        )

    spec = importlib.util.spec_from_file_location(ten_module, duong_dan)
    if spec is None or spec.loader is None:
        raise ImportError(f"Không thể nạp file: {duong_dan}")

    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


# main.py tự nạp hai chương trình con; người dùng chỉ cần mở main.py.
nhap_hang = nap_file("quan_ly_nhap_hang", "quản lý nhập hàng.py")
ban_hang = nap_file("quan_ly_ban_hang", "quản lý bán hàng.py")

cua_so = tk.Tk()
cua_so.title("Quản lý cửa hàng")
cua_so.geometry("1250x700")
cua_so.minsize(1100, 600)
cua_so.configure(bg=MAU["nen"])

# -------------------------
# ĐỊNH DẠNG BẢNG
# -------------------------
style = ttk.Style(cua_so)
try:
    style.theme_use("clam")
except tk.TclError:
    pass

style.configure(
    "Treeview",
    background=MAU["trang"],
    fieldbackground=MAU["trang"],
    foreground=MAU["chu"],
    rowheight=27,
    font=("Segoe UI", 10),
)
style.configure(
    "Treeview.Heading",
    background="#E4EFFB",
    foreground=MAU["chu"],
    font=("Segoe UI", 10, "bold"),
    padding=6,
)
style.map("Treeview", background=[("selected", "#C7E2FF")])
style.configure("TCombobox", padding=4, font=("Segoe UI", 10))

# -------------------------
# BỐ CỤC CHÍNH
# Hàng trên: tiêu đề + tháng/năm/lãi tháng.
# Hàng dưới: điều hướng + chức năng + tồn kho.
# -------------------------
cua_so.grid_columnconfigure(0, minsize=170)
cua_so.grid_columnconfigure(1, weight=1, minsize=590)
cua_so.grid_columnconfigure(2, minsize=310)
cua_so.grid_rowconfigure(0, minsize=78)
cua_so.grid_rowconfigure(1, weight=1)

# -------------------------
# TIÊU ĐỀ GÓC TRÊN BÊN TRÁI
# -------------------------
tieu_de_trai = tk.Frame(
    cua_so,
    bg=MAU["xanh_dam"],
    highlightbackground=MAU["vien"],
    highlightthickness=1,
)
tieu_de_trai.grid(row=0, column=0, sticky="nsew", padx=(8, 4), pady=(8, 4))

tk.Label(
    tieu_de_trai,
    text="TỔNG QUAN\nKINH DOANH",
    bg=MAU["xanh_dam"],
    fg="white",
    font=("Segoe UI", 14, "bold"),
    justify="center",
).pack(expand=True, fill="both", padx=5, pady=5)

# -------------------------
# THANH THÁNG / NĂM / LÃI THÁNG
# -------------------------
thanh_tren = tk.Frame(
    cua_so,
    bg=MAU["trang"],
    highlightbackground=MAU["xanh"],
    highlightthickness=1,
    padx=14,
    pady=8,
)
thanh_tren.grid(row=0, column=1, columnspan=2, sticky="nsew", padx=(4, 8), pady=(8, 4))
thanh_tren.grid_columnconfigure(7, weight=1)

thang_chung = tk.StringVar(value="12")
nam_chung = tk.StringVar(value="2026")

tk.Label(
    thanh_tren, text="THÁNG:", bg=MAU["trang"], fg=MAU["chu"],
    font=("Segoe UI", 10, "bold")
).grid(row=0, column=0, padx=(4, 7), pady=5)

chon_thang = ttk.Combobox(
    thanh_tren,
    textvariable=thang_chung,
    values=list(range(1, 13)),
    state="readonly",
    width=6,
)
chon_thang.grid(row=0, column=1, padx=(0, 16), pady=5)


tk.Label(
    thanh_tren, text="NĂM:", bg=MAU["trang"], fg=MAU["chu"],
    font=("Segoe UI", 10, "bold")
).grid(row=0, column=2, padx=(0, 7), pady=5)

chon_nam = ttk.Combobox(
    thanh_tren,
    textvariable=nam_chung,
    values=list(range(2020, 2051)),
    state="readonly",
    width=8,
)
chon_nam.grid(row=0, column=3, padx=(0, 17), pady=5)

tk.Frame(thanh_tren, bg=MAU["vien"], width=2, height=34).grid(
    row=0, column=4, sticky="ns", padx=8
)

tk.Label(
    thanh_tren,
    text="Lãi tháng:",
    bg=MAU["trang"],
    fg=MAU["chu"],
    font=("Segoe UI", 11, "bold"),
).grid(row=0, column=5, padx=(14, 8), pady=5)

# Hiển thị lãi gộp theo tháng; các giá trị tiền được tính theo nghìn đồng.
nhan_lai = tk.Label(
    thanh_tren,
    text="0 nghìn đồng",
    bg=MAU["xanh_la"],
    fg="#14532D",
    font=("Segoe UI", 14, "bold"),
    padx=23,
    pady=5,
)
nhan_lai.grid(row=0, column=6, padx=(0, 5), pady=2)

# -------------------------
# THANH ĐIỀU HƯỚNG BÊN TRÁI
# -------------------------
thanh_trai = tk.Frame(cua_so, bg=MAU["xanh_dam"], padx=10, pady=20)
thanh_trai.grid(row=1, column=0, sticky="nsew", padx=(8, 4), pady=(4, 8))
thanh_trai.grid_columnconfigure(0, weight=1)

# -------------------------
# KHU VỰC CHỨC NĂNG Ở GIỮA
# -------------------------
khung_noi_dung = tk.Frame(
    cua_so,
    bg=MAU["trang"],
    highlightbackground=MAU["xanh"],
    highlightthickness=1,
)
khung_noi_dung.grid(row=1, column=1, sticky="nsew", padx=4, pady=(4, 8))

nhan_tieu_de_man_hinh = tk.Label(
    khung_noi_dung,
    text="QUẢN LÝ NHẬP HÀNG",
    bg=MAU["xanh_nhat"],
    fg=MAU["xanh_dam"],
    font=("Segoe UI", 14, "bold"),
    anchor="w",
    padx=16,
    pady=10,
)
nhan_tieu_de_man_hinh.pack(fill="x", padx=7, pady=(7, 3))

khung_chuc_nang = tk.Frame(khung_noi_dung, bg=MAU["trang"])
khung_chuc_nang.pack(fill="both", expand=True)

# Hai màn hình chức năng sẽ được khởi tạo sau khi có hàm cập nhật tồn kho.
# Mỗi màn hình vẫn có bộ chọn tháng/năm riêng; thanh trên cùng dùng cho kỳ báo cáo.

# -------------------------
# KHU VỰC TỒN KHO BÊN PHẢI
# -------------------------
khung_kho = tk.Frame(
    cua_so,
    bg=MAU["trang"],
    highlightbackground=MAU["xanh"],
    highlightthickness=1,
    padx=8,
    pady=9,
)
khung_kho.grid(row=1, column=2, sticky="nsew", padx=(4, 8), pady=(4, 8))
khung_kho.grid_rowconfigure(1, weight=1)
khung_kho.grid_columnconfigure(0, weight=1)


tk.Label(
    khung_kho,
    text="TỒN KHO",
    bg=MAU["xanh_la"],
    fg="#14532D",
    font=("Segoe UI", 14, "bold"),
    pady=10,
).grid(row=0, column=0, columnspan=2, sticky="ew", pady=(0, 8))

bang_kho = ttk.Treeview(
    khung_kho,
    columns=("stt", "ten", "so_luong"),
    show="headings",
)
bang_kho.heading("stt", text="STT")
bang_kho.heading("ten", text="Tên hàng")
bang_kho.heading("so_luong", text="Số lượng tồn")
# Tổng độ rộng cột được tính để vừa khung bên phải, kể cả thanh cuộn.
bang_kho.column("stt", width=40, minwidth=40, anchor="center", stretch=False)
bang_kho.column("ten", width=100, minwidth=95, anchor="w", stretch=True)
bang_kho.column("so_luong", width=115, minwidth=110, anchor="center", stretch=False)
bang_kho.grid(row=1, column=0, sticky="nsew")

thanh_cuon = ttk.Scrollbar(khung_kho, orient="vertical", command=bang_kho.yview)
thanh_cuon.grid(row=1, column=1, sticky="ns")
bang_kho.configure(yscrollcommand=thanh_cuon.set)

chan_kho = tk.Frame(khung_kho, bg=MAU["xanh_la"])
chan_kho.grid(row=2, column=0, columnspan=2, sticky="ew", pady=(8, 0))
chan_kho.grid_columnconfigure(0, weight=1)
chan_kho.grid_columnconfigure(1, weight=1)
tk.Label(
    chan_kho, text="Tổng", bg=MAU["xanh_la"], fg="#14532D",
    font=("Segoe UI", 10, "bold"), pady=8
).grid(row=0, column=0, sticky="ew")
nhan_tong = tk.Label(
    chan_kho, text="0", bg=MAU["xanh_la"], fg="#14532D",
    font=("Segoe UI", 10, "bold"), pady=8
)
nhan_tong.grid(row=0, column=1, sticky="ew")


def cap_nhat_lai_thang():
    """Hiển thị lãi gộp của tháng/năm đang chọn trên thanh đầu."""
    try:
        bao_cao = ban_hang.doc_lai_thang()
        key = f"{thang_chung.get()}/{nam_chung.get()}"
        muc = bao_cao.get(key, {})
        lai = float(muc.get("lai", 0.0))
        so_giao_dich_thieu_von = int(muc.get("thieu_gia_von", 0))
        if so_giao_dich_thieu_von > 0:
            nhan_lai.config(
                text="Thiếu giá vốn",
                fg="#9A3412",
                bg="#FEF3C7",
                font=("Segoe UI", 11, "bold"),
                padx=14,
            )
        else:
            nhan_lai.config(
                text=f"{lai:,.0f} nghìn đồng",
                fg="#14532D",
                bg=MAU["xanh_la"],
                font=("Segoe UI", 14, "bold"),
                padx=23,
            )
    except (OSError, ValueError, TypeError, AttributeError):
        nhan_lai.config(text="Chưa có dữ liệu")


def cap_nhat_ton_kho():
    """Làm mới bảng tồn kho theo file JSON dùng chung."""
    try:
        du_lieu_kho = nhap_hang.doc_kho()
    except (OSError, ValueError, TypeError):
        du_lieu_kho = {}

    for dong in bang_kho.get_children():
        bang_kho.delete(dong)

    tong_so_luong = 0.0
    stt = 0
    for ma_hang, thong_tin in sorted(
        du_lieu_kho.items(),
        key=lambda muc: str(muc[1].get("ten", muc[0])).casefold(),
    ):
        ten = thong_tin.get("ten", ma_hang)
        so_luong = thong_tin.get("so_luong", 0)
        if so_luong > 0:
            stt += 1
            tong_so_luong += so_luong
            if abs(so_luong - round(so_luong)) < 1e-9:
                so_luong_hien_thi = str(int(round(so_luong)))
            else:
                so_luong_hien_thi = f"{so_luong:.2f}"
            bang_kho.insert(
                "", "end", values=(stt, ten, so_luong_hien_thi)
            )

    if abs(tong_so_luong - round(tong_so_luong)) < 1e-9:
        tong_hien_thi = str(int(round(tong_so_luong)))
    else:
        tong_hien_thi = f"{tong_so_luong:.2f}"
    nhan_tong.config(text=tong_hien_thi)


# Gắn callback cho hai chương trình con: nhập/bán/xóa xong là làm mới tồn kho ngay.
khung_nhap = nhap_hang.tao_giao_dien(
    khung_chuc_nang, on_kho_changed=cap_nhat_ton_kho
)
khung_ban = ban_hang.tao_giao_dien(
    khung_chuc_nang,
    on_kho_changed=cap_nhat_ton_kho,
    on_lai_changed=cap_nhat_lai_thang,
)


def cap_nhat_nut_dieu_huong(muc):
    """Đổi màu nút đang được chọn."""
    if muc == "nhap":
        nut_nhap.config(bg="#D9ECFF", fg=MAU["xanh_dam"])
        nut_ban.config(bg="#174F87", fg="white")
    else:
        nut_ban.config(bg="#D9ECFF", fg=MAU["xanh_dam"])
        nut_nhap.config(bg="#174F87", fg="white")


def hien_thi_nhap_hang():
    khung_ban.pack_forget()
    nhan_tieu_de_man_hinh.config(text="QUẢN LÝ NHẬP HÀNG")
    khung_nhap.pack(fill="both", expand=True)
    cap_nhat_nut_dieu_huong("nhap")


def hien_thi_ban_hang():
    khung_nhap.pack_forget()
    nhan_tieu_de_man_hinh.config(text="QUẢN LÝ BÁN HÀNG")
    khung_ban.pack(fill="both", expand=True)
    cap_nhat_nut_dieu_huong("ban")


cau_hinh_nut = {
    "font": ("Segoe UI", 11, "bold"),
    "relief": "flat",
    "bd": 0,
    "cursor": "hand2",
    "pady": 11,
    "anchor": "center",
}

nut_nhap = tk.Button(
    thanh_trai,
    text="▣  Nhập hàng",
    command=hien_thi_nhap_hang,
    bg="#D9ECFF",
    fg=MAU["xanh_dam"],
    activebackground="#D9ECFF",
    **cau_hinh_nut,
)
nut_nhap.grid(row=0, column=0, sticky="ew", pady=(24, 8))

nut_ban = tk.Button(
    thanh_trai,
    text="🛒  Bán hàng",
    command=hien_thi_ban_hang,
    bg="#174F87",
    fg="white",
    activebackground="#D9ECFF",
    **cau_hinh_nut,
)
nut_ban.grid(row=1, column=0, sticky="ew", pady=8)

# Bộ chọn trên cùng chỉ lọc kỳ báo cáo lãi, độc lập với bộ chọn của hai màn hình con.
chon_thang.bind("<<ComboboxSelected>>", lambda event: cap_nhat_lai_thang())
chon_nam.bind("<<ComboboxSelected>>", lambda event: cap_nhat_lai_thang())

# Mở mặc định màn hình nhập hàng. Người dùng chỉ cần chạy file main.py.
hien_thi_nhap_hang()
cap_nhat_ton_kho()
cap_nhat_lai_thang()
cua_so.mainloop()
