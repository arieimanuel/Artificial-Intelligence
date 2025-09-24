from img2table.document import Image
from img2table.ocr import TesseractOCR

# pilih source image dari demo.png - demo5.png
src = 'demo5.png'
img = Image(src)

t_ocr = TesseractOCR(lang='eng')


# Extract table pada gambar
extracted_tables = img.extract_tables(
    ocr=t_ocr,
    implicit_rows=False,
    implicit_columns=False,
    borderless_tables=False,
    min_confidence=50 # Set confidence level, makin tinggi semakin akurat namun semakin unforgiving dalam menentukan data
)


titles = [] 
data = {} 
row_index = 0 

# Looping seluruh value dalam object data yang telah di ekstrak

for table in extracted_tables:
    for row in table.content.values(): 
        if row_index == 0:

            for cell in row:
                titles.append(cell.value)
        else:

            temp_row = []
            for idx, cell in enumerate(row):

                column_title = titles[idx]
                temp_row.append({column_title: cell.value})

            data[row_index - 1] = temp_row

        row_index += 1

# prototype list barang yang merupakan kebutuhan suatu institusi pendidikan (hasil akhir akan menggunakan database dan model AI)
list_normal = ['Pensil', 'Pulpen', 'Penghapus', 'Motor', 'Mobil', 'Sepeda', 'Tas', 'Buku']

# Logical operation
for x in range(0,row_index-1):
    brg = data[x][1]["Jenis Barang"]
    byk = int(data[x][2]["Banyaknya"])
    if brg not in list_normal:
        print(f"{brg} bukan merupakan kebutuhan sekolah sehingga ANOMALI")
    elif (brg == 'Sepeda' and byk > 30) or (brg == 'Mobil' and byk > 10) or (brg == 'Motor' and byk > 20) or (brg == 'Pulpen' and byk > 100) or (brg == 'Tas' and byk > 30):
        print(f"{brg} dengan jumlah {byk} adalah ANOMALI")
    else:
        print(f"{brg} dengan jumlah {byk} adalah AMAN")
