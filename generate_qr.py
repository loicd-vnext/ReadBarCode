import qrcode
import os
import barcode
from barcode.writer import ImageWriter


def create_qr(link, file_name="sample_qr.png"):
    """
    Tạo mã QR từ đường link và lưu thành file ảnh PNG.
    """
    print(f"Đang khởi tạo mã QR cho: {link}...")

    # Cấu hình mã QR cao cấp
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,  # Mức độ sửa lỗi cao nhất
        box_size=15,  # Kích thước mỗi ô vuông
        border=4,    # Độ dày lề
    )

    qr.add_data(link)
    qr.make(fit=True)

    # Tạo ảnh với màu sắc tương phản cao (đen trên trắng để Scandit dễ quét nhất)
    img = qr.make_image(fill_color="black", back_color="white")

    # Lưu file
    img.save(file_name)

    full_path = os.path.abspath(file_name)
    print("="*50)
    print(f"THÀNH CÔNG!")
    print(f"Mã QR đã được lưu tại: {full_path}")
    print("="*50)


def create_barcode(data, file_name="sample_barcode"):
    """
    Tạo mã vạch Code 39 (thưa hơn Code 128) giúp dễ quét.
    Dữ liệu nên là chữ IN HOA để đạt hiệu quả tốt nhất với Code 39.
    """
    print(f"Đang khởi tạo mã vạch Code 39 cho: {data}...")

    # Sử dụng chuẩn Code 39
    CODE39 = barcode.get_barcode_class('code39')

    # Cấu hình writer để vạch thưa và dễ nhìn hơn
    writer_options = {
        'module_width': 0.4,   # Độ rộng vạch (tăng nếu muốn thưa hơn nữa)
        'module_height': 15.0,  # Chiều cao mã vạch
        'font_size': 8,
        'text_distance': 4.0,
        'extend_allowed': True  # Hỗ trợ ký tự mở rộng cho link
    }

    # Lưu file dưới dạng Code 39 (thư viện sẽ tự nhận diện chữ thường nếu extend_allowed=True)
    code39 = CODE39(data, writer=ImageWriter(), add_checksum=False)
    filename = code39.save(file_name, options=writer_options)

    full_path = os.path.abspath(filename)
    print("="*50)
    print(f"THÀNH CÔNG!")
    print(f"Mã vạch Code 39 đã được lưu tại: {full_path}")
    print("="*50)


inputdata = "asdasd2221"
create_qr(inputdata)
create_barcode(inputdata)
