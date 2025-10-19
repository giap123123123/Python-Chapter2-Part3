import zipfile


def compress_file(filename, zipname):
    with zipfile.ZipFile(zipname, 'w') as zipf:
        zipf.write(filename)
    print(f"Đã nén file {filename} thành {zipname}")


def decompress_file(zipname, extract_folder):
    with zipfile.ZipFile(zipname, 'r') as zipf:
        zipf.extractall(extract_folder)
    print(f"Đã giải nén file {zipname} vào thư mục {extract_folder}")

compress_file('example.txt', 'example.zip')
decompress_file('example.zip', './extracted')
