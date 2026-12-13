import tkinter as tk
from tkinter import ttk
import json
from pathlib import Path

# File tồn kho dùng chung cho chương trình nhập hàng và bán hàng.
FILE_KHO = Path(__file__).resolve().with_name("du_lieu_kho.json")


def doc_kho():
    if not FILE_KHO.exists():
        return {}
    with open(FILE_KHO, "r", encoding="utf-8") as f:
        return json.load(f)


def ghi_kho(kho):
    with open(FILE_KHO, "w", encoding="utf-8") as f:
        json.dump(kho, f, ensure_ascii=False, indent=4)


def ten_chuan(ten):
    return ten.strip().casefold()




def tao_giao_dien(parent, thang_chung=None, nam_chung=None, on_kho_changed=None):
    root = tk.Frame(parent, bg="white")

    # Lưu dữ liệu các tháng
    du_lieu = {}

    # =========================
    # CHỌN THÁNG VÀ NĂM RIÊNG CHO MÀN HÌNH NÀY
    # Bộ chọn trên thanh đầu main.py dùng riêng cho kỳ tính lãi.
    # Các bộ chọn dưới đây quyết định kỳ ghi nhận/hiển thị nhập hoặc bán.
    # =========================

    if (thang_chung is None) != (nam_chung is None):
        raise ValueError("Phải truyền đồng thời tháng và năm hoặc không truyền cả hai.")

    bo_chon_rieng = thang_chung is None

    if bo_chon_rieng:
        khung_ky = tk.Frame(root, bg="white")
        khung_ky.pack(fill="x", padx=12, pady=(10, 2))

        tk.Label(
            khung_ky, text="THÁNG:", bg="white",
            font=("Segoe UI", 10, "bold")
        ).pack(side="left", padx=(2, 7))
        thang = ttk.Combobox(
            khung_ky, values=list(range(1, 13)),
            state="readonly", width=7
        )
        thang.set(1)
        thang.pack(side="left", padx=(0, 20))

        tk.Label(
            khung_ky, text="NĂM:", bg="white",
            font=("Segoe UI", 10, "bold")
        ).pack(side="left", padx=(0, 7))
        nam = ttk.Combobox(
            khung_ky, values=list(range(2020, 2051)),
            state="readonly", width=8
        )
        nam.set(2026)
        nam.pack(side="left")
    else:
        # Nhánh tương thích khi một chương trình con được gọi độc lập
        # với StringVar tháng/năm do chương trình gọi truyền vào.
        thang = thang_chung
        nam = nam_chung

    # =========================
    # KHUNG NỘI DUNG CỦA MÀN HÌNH
    # =========================

    phai = tk.Frame(root, bg="white")
    phai.pack(fill="both", expand=True, padx=10, pady=(4, 10))

    nhap = tk.Frame(phai, bg="white")
    nhap.pack(fill="x", padx=12, pady=(10, 8))
    for cot in range(6):
        nhap.grid_columnconfigure(cot, weight=1 if cot in (1, 3, 5) else 0)

    # Các ô nhập liệu được sắp xếp trên cùng một hàng.
    tk.Label(nhap, text="Tên hàng:", bg="white").grid(
        row=0, column=0, padx=(2, 5), pady=8, sticky="e"
    )
    entry_ten = tk.Entry(nhap, width=18)
    entry_ten.grid(row=0, column=1, padx=(0, 12), pady=8, sticky="ew")

    tk.Label(nhap, text="Số lượng:", bg="white").grid(
        row=0, column=2, padx=(2, 5), pady=8, sticky="e"
    )
    entry_sl = tk.Entry(nhap, width=10)
    entry_sl.grid(row=0, column=3, padx=(0, 12), pady=8, sticky="ew")

    tk.Label(nhap, text="Giá nhập (nghìn đồng):", bg="white").grid(
        row=0, column=4, padx=(2, 5), pady=8, sticky="e"
    )
    entry_gia = tk.Entry(nhap, width=12)
    entry_gia.grid(row=0, column=5, padx=(0, 3), pady=8, sticky="ew")

    loi_sl = tk.Label(nhap, text="", fg="red", bg="white")
    loi_sl.grid(row=1, column=3, sticky="w", padx=(0, 8))
    loi_gia = tk.Label(nhap, text="", fg="red", bg="white")
    loi_gia.grid(row=1, column=5, sticky="w")

    # =========================
    # BẢNG HÀNG HÓA
    # =========================

    bang = ttk.Treeview(
        phai,
        columns=("stt", "ten", "sl", "gia", "thanh_tien"),
        show="headings"
    )

    bang.heading("stt", text="STT")
    bang.heading("ten", text="Tên hàng")
    bang.heading("sl", text="Số lượng")
    bang.heading("gia", text="Giá nhập (nghìn đồng)")
    bang.heading("thanh_tien", text="Thành tiền (nghìn đồng)")

    bang.column("stt", width=42, anchor="center", stretch=False)
    bang.column("ten", width=145, anchor="w")
    bang.column("sl", width=85, anchor="center")
    bang.column("gia", width=155, anchor="e")
    bang.column("thanh_tien", width=175, anchor="e")

    bang.pack(fill="both", expand=True, pady=10)


    # =========================
    # HIỂN THỊ DỮ LIỆU
    # =========================

    def hien_thi():
        key = str(thang.get()) + "/" + str(nam.get())

        for item in bang.get_children():
            bang.delete(item)

        if key in du_lieu:
            for stt, hang in enumerate(du_lieu[key], start=1):
                bang.insert("", "end", values=(
                    stt,
                    hang[0],
                    hang[1],
                    f"{hang[2]:,.0f}",
                    f"{hang[1] * hang[2]:,.0f}",
                ))


    # =========================
    # LƯU HÀNG
    # =========================

    def luu_hang():
        ten = entry_ten.get().strip()
        sl = entry_sl.get().strip()
        gia = entry_gia.get().strip()

        loi_sl.config(text="")
        loi_gia.config(text="")
        loi_kho.config(text="")

        dung = True

        # Kiểm tra số lượng
        try:
            sl = float(sl)

            if sl <= 0:
                loi_sl.config(text="Số lượng phải lớn hơn 0!")
                dung = False

        except ValueError:
            loi_sl.config(text="Số lượng phải nhập bằng số!")
            dung = False

        # Kiểm tra giá
        try:
            gia = float(gia)

            if gia <= 0:
                loi_gia.config(text="Giá phải lớn hơn 0!")
                dung = False

        except ValueError:
            loi_gia.config(text="Giá phải nhập bằng số!")
            dung = False

        # Kiểm tra tên hàng
        if ten == "":
            return

        if not dung:
            return

        # Cộng số lượng và giá vốn nhập vào kho dùng chung.
        kho = doc_kho()
        ten_khoa = ten_chuan(ten)
        if ten_khoa not in kho:
            kho[ten_khoa] = {
                "ten": ten,
                "so_luong": 0.0,
                "tong_gia_von": 0.0,
                "gia_von_day_du": True,
                "so_luong_da_ban": 0.0,
            }
        else:
            hang_kho = kho[ten_khoa]
            # Dữ liệu tồn kho cũ chỉ có số lượng thì không thể tự suy ra giá vốn.
            if "gia_von_day_du" not in hang_kho:
                hang_kho["gia_von_day_du"] = (
                    "tong_gia_von" in hang_kho
                    or float(hang_kho.get("so_luong", 0)) == 0
                )
                hang_kho.setdefault("tong_gia_von", 0.0)
                hang_kho.setdefault("so_luong_da_ban", 0.0)

        hang_kho = kho[ten_khoa]
        if hang_kho.get("gia_von_day_du", False):
            hang_kho["tong_gia_von"] = float(
                hang_kho.get("tong_gia_von", 0)
            ) + sl * gia
        hang_kho["so_luong"] = float(hang_kho.get("so_luong", 0)) + sl
        ghi_kho(kho)

        # Xác định tháng và năm
        key = str(thang.get()) + "/" + str(nam.get())

        if key not in du_lieu:
            du_lieu[key] = []

        # Kiểm tra hàng trùng tên
        tim_thay = False

        for i in range(len(du_lieu[key])):

            if du_lieu[key][i][0].lower() == ten.lower():

                so_luong_cu = du_lieu[key][i][1]

                dong_cu = du_lieu[key][i]
                tong_tien_cu = (
                    dong_cu[3] if len(dong_cu) > 3
                    else so_luong_cu * dong_cu[2]
                )
                du_lieu[key][i] = (
                    dong_cu[0],
                    so_luong_cu + sl,
                    gia,
                    tong_tien_cu + sl * gia,
                )

                tim_thay = True
                break

        # Nếu chưa có thì thêm hàng mới
        if tim_thay == False:
            du_lieu[key].append((ten, sl, gia, sl * gia))

        hien_thi()

        # Xóa ô nhập
        entry_ten.delete(0, tk.END)
        entry_sl.delete(0, tk.END)
        entry_gia.delete(0, tk.END)

        # Báo cho main.py cập nhật ngay bảng tồn kho.
        if callable(on_kho_changed):
            on_kho_changed()


    # =========================
    # XÓA HÀNG
    # =========================

    def xoa_hang():
        chon = bang.selection()

        if not chon:
            return

        # Lấy vị trí hàng được chọn
        item = chon[0]
        vi_tri = bang.index(item)

        # Xác định tháng và năm
        key = str(thang.get()) + "/" + str(nam.get())

        # Khi xóa phiếu nhập, hoàn tác cả số lượng và giá vốn.
        dong_nhap = du_lieu[key][vi_tri]
        ten, so_luong, gia_nhap = dong_nhap[0], dong_nhap[1], dong_nhap[2]
        tong_gia_von_nhap = (
            dong_nhap[3] if len(dong_nhap) > 3 else so_luong * gia_nhap
        )
        kho = doc_kho()
        ten_khoa = ten_chuan(ten)
        hang_kho = kho.get(ten_khoa)
        ton_kho = float(hang_kho.get("so_luong", 0)) if hang_kho else 0
        if hang_kho is None or ton_kho < so_luong:
            loi_kho.config(text="Không thể xóa: một phần hàng nhập đã được bán hoặc không còn trong kho!")
            return
        if float(hang_kho.get("so_luong_da_ban", 0)) > 0:
            loi_kho.config(text="Không thể xóa phiếu nhập vì mặt hàng đã phát sinh giao dịch bán. Hãy xóa giao dịch bán trước!")
            return

        so_luong_con = ton_kho - so_luong
        if so_luong_con <= 1e-9:
            del kho[ten_khoa]
        else:
            hang_kho["so_luong"] = so_luong_con
            if hang_kho.get("gia_von_day_du", False):
                hang_kho["tong_gia_von"] = max(
                    0.0, float(hang_kho.get("tong_gia_von", 0)) - tong_gia_von_nhap
                )
        ghi_kho(kho)

        # Xóa hàng khỏi dữ liệu
        del du_lieu[key][vi_tri]

        # Cập nhật bảng nhập hàng và bảng tồn kho ở main.py.
        hien_thi()
        if callable(on_kho_changed):
            on_kho_changed()


    # =========================
    # CÁC NÚT CHỨC NĂNG
    # =========================

    tk.Button(
        nhap,
        text="LƯU",
        width=14,
        command=luu_hang,
        bg="#1677D2",
        fg="white",
        activebackground="#0B63B6",
        activeforeground="white",
        relief="flat",
        cursor="hand2",
        font=("Segoe UI", 10, "bold"),
        pady=6,
    ).grid(row=2, column=1, columnspan=2, pady=(8, 10), padx=8)

    tk.Button(
        nhap,
        text="XÓA",
        width=14,
        command=xoa_hang,
        bg="#E83D4F",
        fg="white",
        activebackground="#C92D3E",
        activeforeground="white",
        relief="flat",
        cursor="hand2",
        font=("Segoe UI", 10, "bold"),
        pady=6,
    ).grid(row=2, column=3, columnspan=2, pady=(8, 10), padx=8)

    loi_kho = tk.Label(nhap, text="", fg="red", bg="white")
    loi_kho.grid(row=3, column=1, columnspan=5, sticky="w", padx=5)


    # =========================
    # CHỌN THÁNG VÀ NĂM
    # =========================

    if bo_chon_rieng:
        thang.bind(
            "<<ComboboxSelected>>",
            lambda event: hien_thi()
        )
        nam.bind(
            "<<ComboboxSelected>>",
            lambda event: hien_thi()
        )
    else:
        thang.trace_add("write", lambda *_: hien_thi())
        nam.trace_add("write", lambda *_: hien_thi())


    # =========================
    # CHẠY CHƯƠNG TRÌNH
    # =========================

    hien_thi()
    return root


if __name__ == "__main__":
    cua_so = tk.Tk()
    cua_so.title("Quản lý nhập hàng")
    cua_so.geometry("850x500")
    giao_dien = tao_giao_dien(cua_so)
    giao_dien.pack(fill="both", expand=True)
    cua_so.mainloop()
