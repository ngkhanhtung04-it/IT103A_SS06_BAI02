"""Bài C4 - kiểm cấu trúc.  Chạy:  python kiem_tra.py   (kiểm starter/index.html và starter/css/style.css)
Kiểm thư mục khác:  python kiem_tra.py duong/dan/index.html
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cong_cu"))
try:
    from kiem_css import BaiKiemCss, DanhSachPhong
except ImportError:
    sys.exit("Không thấy cong_cu/kiem_css.py và cong_cu/kiem_html.py. Giữ nguyên thư mục cong_cu nằm cạnh thư mục bài tập.")

k = BaiKiemCss(__file__, "C4")
k.bo_khung(tieu_de="Tiệm hoa Mười Giờ")
k.dong_the()
k.long_nhau()
k.khong_dung_s05()
k.nhom("Nhúng Google Fonts")
k.google_fonts({"Nunito": [400, 700], "Playfair Display": [700]},
               "Thẻ link trong head nhúng đúng Nunito 400, 700 và Playfair Display 700, có hai dòng kết nối trước", preconnect=True)
k.thu_tu_link("https://fonts.googleapis.com/css2", "css/style.css", "Dòng nhúng phông đứng trước dòng nối css/style.css")
k.co_tep_css()
k.lien_ket_css()
k.khong_css_trong_trang()
k.nhom("Tệp css/style.css")
k.kiem_tep_css()
k.phong_dung_ma_nhung()
k.phong_co_du_phong()
k.quy_tac("body", {"font-family": DanhSachPhong("Nunito", "sans-serif")},
          "Thân trang: 'Nunito', dự phòng Arial, họ chung sans-serif")
k.quy_tac_nhom(["h1", "h2"], {"font-family": DanhSachPhong("Playfair Display", "serif")},
               "Tiêu đề h1, h2: 'Playfair Display', dự phòng Georgia, họ chung serif")
k.ket_luan()
