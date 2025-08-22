from PyQt5.QtWidgets import * 
from PyQt5.QtWidgets import QMenu, QApplication, QWidget
from PyQt5.QtGui import *
from PyQt5.QtCore import *


Object_pantai = {"Pantai Manggar" : "Deskripsi : \nPantai Manggar Segar Sari ini merupakan sebuah objek wisata pantai yang paling ramai dipadati oleh para wisatawan setiap harinya, di mana pantai ini telah menyuguhkan keindahan pemandangan laut yang sangat eksotis yang bisa Anda nikmati sepuasnya, tidak hanya itu saja, di Pantai Manggar Segara Sari ini Anda juga bisa menikmati wisata pantainya sambil menikmati segala fasilitas yang di suguhkan di kawasan wisata ini. Pohon-pohon yang ada di sekitar pantai pun turut memberikan kesan teduh dan sejuk. Menariknya fasilitas di pantai ini bisa dibilang lebih komplit dibanding pantai-pantai lain yang ada di Balikpapan. Selain bisa menikmati pemandangan alam yang indah dengan aneka fasilitas yang disediakan, Anda juga bisa berwisata kuliner di pantai tersebut, sebab di kawasan Pantai Manggar Segara Sari ini juga banyak terdapat warung makanan yang menyuguhkan hidangan khas laut yang sangat lezat. Selain itu pengelola pantai juga sudah menyediakan tenda-tenda yang menghadap ke laut yang bisa dimanfaatkan oleh pengunjung.\n\nJam Operasional : 06.00 - 18.00 WITA\n\nHarga Tiket : Rp2.000,00 (anak-anak), Rp3.000,00 (dewasa), Rp2.500,00 (kendaraan roda dua ), dan Rp10.000,00 (kendaraan roda empat).\n\nAlamat : Kelurahan Manggar dan Teritip, Balikpapan, Kalimantan Timur."
                ,"Pantai Lamaru" : "Deskripsi : \nPantai Lamaru merupakan salah satu alternatif wisata di Balikpapan. Menyuguhkan pemandangan indah dari Selat Makassar. Pantai ini menjadi destinasi favorit bagi masyarakat Balikpapan dan sekitarnya yang ingin bersantai di alam bebas. Objek wisata ini sangat terkenal dengan deretan pohon cemara di sepanjang pantai. Wisatawan juga akan dimanjakan dengan berbagai fasilitas yang lebih lengkap dari objek wisata pantai pada umumnya. Pemandangan laut dengan ombak yang tenang dapat dinikmati wisatawan sambil berteduh di bawah pohon cemara. Pemandangannya akan semakin indah menjelang sore hari. Pesona matahari terbenam menjadi daya tarik lain dari objek wisata Pantai Lamaru.\nJam Operasional : 17.00-18.00 WITA \nHarga Tiket : 35.000 \nAlamat : Jl. Mulawarman, Kec. Balikpapan Timur, Kota Balikpapan, Kalimantan Timur."
                ,"Pantai Monpera" : "Deskripsi : \nPantai Monpera di Balikpapan menyajikan pesona pemandangan pantai yang indah dan cerita sejarah perjuangan rakyat. Di pantai ini terdapat tugu peringatan yang biasa disebut Monumen Perjuangan Rakyat (Monpera). Pantai Monpera menawarkan pemandangan berupa hamparan pasir pantai yang berwarna kecoklatan, berpadu dengan indahnya panorama alam sekitar pantai. \nJam Operasional : 24 jam \nHarga Tiket : 3.000 \nAlamat : Jl. Jenderal Sudirman No.1, RT.11, Klandasan Ulu, Kec. Balikpapan Kota, Kota Balikpapan, Kalimantan Timur"  
                }
Object_pusat_belanja = {"Plaza Balikpapan" : "Deskripsi : \nPlaza Balikpapan adalah mall perbelanjaan pertama di Balikpapan, Kalimantan Timur yang didirikan pada tahun 1992.\nJam Operasional : 10.00-22.00 WITA \nHarga Tiket : 3000/jam \nAlamat : Jl. Jenderal Sudirman No.1, Klandasan Ilir, Balikpapan Kota, Kota Balikpapan, Kalimantan Timur 76114."
                        ,"Balikpapan Ocean Square" : "Deskripsi : \nBalikpapan ocean square menjadi salah satu mall unik dengan pemandangan laut terbaik, Anda dapat menghabiskan waktu berjam-jam hanya dengan melihat lautan .\nJam Operasional : 10.00-22.00 WITA \nHarga Tiket : 3000/jam \nAlamat : Jl. Jenderal Sudirman, Pasar Baru, Kec. Balikpapan Kota, Kota Balikpapan, Kalimantan Timur."
                        ,"Living Plaza" : "Deskripsi : \nLiving Plaza adalah sebuah tempat pusat perbelanjaan yang tersebar di beberapa kota di Indonesia dan hadir di Balikpapan.\nJam Operasional : 10.00-22.00 WITA \nHarga Tiket : 3000/jam \nAlamat : Jl. MT Haryono, Gn. Bahagia, Kecamatan Balikpapan Selatan, Kota Balikpapan, Kalimantan Timur 76114."
                        ,"E-Walk" : "Deskripsi : \nE-Walk Balikpapan Superblok adalah salah satu mall terbesar di Balikpapan, bangunan yang mencolok dan menarik perhatian. Bangunan satu ini dijuluki sebagai pusat perbelanjaan terkenal yang sayang untuk dilewatkan. Ada 4 lantai yang berisikan ratusan tenant branded. Selama berada disana, Anda bisa berburu berbagai keperluan yang dibutuhkan seperti Matahari Department Store, Starbucks Coffee, BreadTalk dan lainnya.\nJam Operasional : 10.00-22.00 WITA \nHarga Tiket : - \nAlamat : Jl. Gunung Bahagia, Kec. Balikpapan Selatan, Kota Balikpapan."
                        }       
Object_hotel = {"Hotel Platinum" : "Deskripsi : \nPlatinum Balikpapan Hotel & Convention Hall berada di Kota Balikpapan. E Walk dan Plaza Balikpapan patut Anda kunjungi jika berbelanja ada dalam agenda Anda, atau singgahlah di Taman Bekapai serta Pantai Monpera untuk menikmati keindahan alam kawasan ini.\nJam Operasional :  WITA \nHarga Tiket : - \nAlamat : Jl. Soekarno Hatta No.28, Balikpapan, East Kalimantan, 76125."
                ,"Hotel Four Points" : "Deskripsi : \nFour Points by Sheraton Balikpapan menawarkan akomodasi dengan restoran, parkir pribadi gratis, sepeda gratis, dan kolam renang luar ruangan di Balikpapan, 7,9 km dari Stadion Batakan.\nJam Operasional :  WITA \nHarga Tiket : - \nAlamat : Jl. Pelita Raya No.19, Sepinggan, Kecamatan Balikpapan Selatan, Kota Balikpapan, Kalimantan Timur 76115."
                ,"Hotel Blue Sky" : "Deskripsi : \nBlue Sky Hotel Balikpapan terletak di sisi barat Balikpapan, sepuluh menit berkendara dari pusat kota dan tiga puluh menit berkendara dari Bandara Internasional Sepinggan, yang menjadikannya lokasi yang sempurna untuk perjalanan bisnis atau liburan Anda ke Balikpapan.\nJam Operasional :  WITA \nHarga Tiket : - \nAlamat : Jl. Letjen Suprapto No.1, Marga Sari, Kec. Balikpapan Barat, Kota Balikpapan, Kalimantan Timur 76123."
                ,"Hotel Grand Senyiur" : "Deskripsi : \nGrand Senyiur Hotel Balikpapan menawarkan akomodasi bintang 5, hanya 5 menit berkendara dari Pantai Kemala Balikpapan. Hotel ini juga menawarkan kolam renang outdoor, perawatan relaksasi di spa dan pusat kebugaran. WiFi gratis tersedia di seluruh area hotel.\nJam Operasional :  WITA \nHarga Tiket : - \nAlamat : Jl. ARS Moh. No.7, Klandasan Ulu, Kec. Balikpapan Kota, Kota Balikpapan, Kalimantan Timur 76114."
                ,"Hotel Astara" : "Deskripsi : \nHotel astara  dikelilingi oleh fasilitas rekreasi yang Anda perlukan di jantung kota Balikpapan  AQUAboom Waterpark, Pentacity Shoping Mall, E-Walk Shopping Mall dan banyak lagi. Astara Hotel Balikpapan memiliki kamar yang terjangkau, pilihan restoran, ruang pertemuan canggih, dan grand ballroom yang mewah. Apakah Anda mencari pemandangan matahari terbenam yang menakjubkan atau pemandangan kota, hari kolam renang yang santai atau kegiatan paket aksi.\nJam Operasional :  WITA \nHarga Tiket : - \nAlamat : Pentacity Shopping Mall, Jl. Jenderal Sudirman No.47, Superblock, Kecamatan Balikpapan Selatan, Kota Balikpapan, Kalimantan Timur 76114." 
                }

Object_wisata = {"Lamin Etam" : "Deskripsi : \nLamin Etam adalah salah satu tempat rekreasi keluarga yang berlokasi di KM 28, Kabupaten Kutai Kartanegara. Wahana yang terdapat di sana cukup beragam, mulai dari flying fox sampai permainan air.\nJam Operasional : 08.00-17.00 WITA \nHarga Tiket : 20.000-25.000 \nAlamat : Jl. Soekarno Hatta, Ambarawang Darat Kecamatan Balikpapan Utara Kabupaten Kutai Kartanegara."
                ,"Bukit Bangkirai" : "Deskripsi : \nBukit Bangkirai termasuk salah satu wisata alam yang terdapat di Kalimantan lebih tepatnya berada di Kabupaten Samboja. Bukit Bangkirai ini merupakan wisata hujan-hujan tropis yang masih alami. Kawasan ini luasnya sekitar 4 hektar yang banyak memiliki jenis kebun anggrek salah satunya anggrek hitam yang menjadi maskot Kalimantan Timur.\nJam Operasional : 09.00-16.00 WITA \nHarga Tiket : - \nAlamat : Jl. Soekarno Hatta KM 38, Kecamatan Samboja."
                ,"Sungai Wain" : "Deskripsi : \nSungai Wain merupakan salah satu objek wisata yang berada di Balikpapan yang menyuguhkan pemandangan alam yang indah dan flora-fauna yang beragam serta menarik. Para pengunjung bisa menikmati aliran sungai wain yang panjangnya mencapai 18.300 meter. Air di sungai wain sangat jernih sehingga menimbulkan kesan yang sejuk. Di kanan dan kiri juga terdapat deretan pepohonan bakau yang membuat kawasan ini asri dan menenangkan.\nJam Operasional : 07.00-18.00 WITA \nHarga Tiket : - \nAlamat : Jl. Soekarno-Hatta Kec. Balikpapan Utara."
                ,"Bukit Batu Dinding" : "Deskripsi : \nBukit Dinding merupakan batuan karst sepanjang 150 meter dengan tinggi 125 meter. Bukit Batu Dinding menawarkan pemandangan hutan yang asri dan sejuk, juga pengalaman menegangkan diatas bukit yang dikelilingi oleh hutan. Pengunjung biasanya datang untuk menikmati pesona matahari terbit dan terbenam. Akses jalan menuju Bukit"
                ,"Lapangan Merdeka" : "Deskripsi : \nLapangan merdeka merupakan tempat berkumpul favorit di Balikpapan, hampir mirip dengan taman kota bandung. Disini dilengkapi dengan jogging track jalan raya beraspal membuat lapangan merdeka menjadi tempat tujuan berolahraga untuk jogging, dan ini adalah olahraga ringan yang paling banyak di lakukan di lapangan merdeka. \nJam Operasional : 24 jam \nHarga Tiket : - \nAlamat : Jl. Jenderal Sudirman, Prapatan, Balikpapan Kota, Kota Balikpapan, Kalimantan Timur "  
                ,"Kebun Raya Balikpapan" : "Deskripsi : \nKebun Raya Balikpapan merupakan salah satu objek wisata di kota Balikpapan. Pemerintah Kota Balikpapan bekerjasama dengan Pusat Konservasi Tumbuhan Kebun Raya Bogor dan Balai Besar Penelitian Dipterocarpaceae Dephut untuk kegiatan pembangunan Kebun Raya Balikpapan. \nJam Operasional : 08.00-14.00 WITA \nHarga Tiket : - \nAlamat : Jl. Soekarno Hatta Km. 15, Karang Joang, Kec. Balikpapan Utara, Kota Balikpapan, Kalimantan Timur 76127."
                }           
    
# Set aplikasi  
def windows():
    app = QApplication([])  # launch app
    window = QMainWindow()  # launch sesbagai tampilan windows
    window.setGeometry(120, 100, 1100, 600)  # setel ukuran
    # 120 is left(x), 100 is top(y), 1100 is right(width), 600 is bottom(height)
    window.setMaximumWidth(window.width())  # Maximum tinggi
    window.setMaximumHeight(window.height())  # Maximum Lebar
    window.setStyleSheet("background-color: #83C7D6;")  # set color
    window.setWindowIcon(QIcon("./Gambar/logo_tour_city.png"))
    # UI Tampilan From Login
    window.setWindowTitle("Tour City")  # setel title

    Logo = QLabel(window)
    Logo.setPixmap(QPixmap("./Gambar/logo tourcity.png"))
    Logo.resize(400, 225)
    Logo.move(850, -60)

    mapsimage = QLabel(window)
    mapsimage.setPixmap(QPixmap ("./Gambar/background_maps.png"))
    mapsimage.resize(1110, 620)
    mapsimage.move(0, 115)

    Deskripsi = QPlainTextEdit(window)
    Deskripsi.setGeometry(20, 100, 490, 350)
    Deskripsi.setFixedWidth(490)
    Deskripsi.setStyleSheet(
                                "background-color: rgb(252,249,249,100%);"
                                "font-size: 12px;"
                                "font-weight: bold;"
                                "color:000000;"
                                )
    Deskripsi.setLayoutDirection(Qt.RightToLeft)
    scroll = QScrollArea(Deskripsi)
    scroll.setGeometry(0, 0, 490, 350)
    widget = QWidget(Deskripsi)
    box = QVBoxLayout(widget)
 
    object = QPlainTextEdit(window)
    object.setFixedHeight(330)
    object.setFixedWidth(470)
    object.setStyleSheet("background-color: rgb(252,249,249,100%);")
    object.setLayoutDirection(Qt.RightToLeft)
    object.setReadOnly(True)
    
    box.addWidget(object)
    widget.setLayout(box)

    scroll.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
    scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
    scroll.setWidgetResizable(False)
    scroll.setWidget(widget)
    def click(Object,foto):
        object.setPlainText(Object)
        Foto.setPixmap(QPixmap(foto))

    
    Label_foto = QPlainTextEdit(window)
    Label_foto.setGeometry(680, 100, 400, 350)
    Label_foto.setReadOnly(True)
    Label_foto.setStyleSheet("background-color: rgb(252,249,249,0%);")

    Foto = QLabel(window)
    Foto.resize(380,330)
    Foto.move(690, 110)
    
        
    # Pantai as bt_pantai
    # button 1
    bt_pantai = QAction(QIcon("./Gambar/Circle.png"), "Pantai Manggar", window)
    bt_pantai.triggered.connect(lambda : click((Object_pantai.get("Pantai Manggar")),("./Gambar/Manggar.jpg")))
    # button 2
    bt_pantai2 = QAction(QIcon("./Gambar/Circle.png"), "Pantai lamaru", window)
    bt_pantai2.triggered.connect(lambda : click((Object_pantai.get("Pantai Lamaru")),("./Gambar/Lamaru.jpg")))
    # button 3
    bt_pantai3 = QAction(QIcon("./Gambar/Circle.png"), "Pantai Monpera", window)
    bt_pantai3.triggered.connect(lambda : click((Object_pantai.get("Pantai Monpera")),("./Gambar/Monpera.jpg")))


    # Pusat Belanja as bt_pusatbelanja
    # button 1
    bt_pusatbelanja = QAction(QIcon("./Gambar/Circle.png"), "Plaza Balikpapan", window)
    bt_pusatbelanja.triggered.connect(lambda : click((Object_pusat_belanja.get("Plaza Balikpapan")),("./Gambar/Plaza.jpg")))
    
    # button 2
    bt_pusatbelanja2 = QAction(QIcon("./Gambar/Circle.png"), "Balikpapan Ocean Square", window)
    bt_pusatbelanja2.triggered.connect(lambda : click((Object_pusat_belanja.get("Balikpapan Ocean Square")),("./Gambar/Ocean Square.jpg")))
    # button 3
    bt_pusatbelanja3 = QAction(QIcon("./Gambar/Circle.png"), "Living Plaza", window)
    bt_pusatbelanja3.triggered.connect(lambda : click((Object_pusat_belanja.get("Living Plaza")),("./Gambar/Living Plaza.jpg")))
    # button 4
    bt_pusatbelanja4 = QAction(QIcon("./Gambar/Circle.png"), "E-Walk", window)
    bt_pusatbelanja4.triggered.connect(lambda : click((Object_pusat_belanja.get("E-Walk")),("./Gambar/E-Walk.jpg")))

    # Hotel as bt_hotel
    # button 1
    bt_hotel = QAction(QIcon("./Gambar/Circle.png"), "Hotel Platinum", window)
    bt_hotel.triggered.connect(lambda : click((Object_hotel.get("Hotel Platinum")),("./Gambar/Platinum.jpg")))
    # button 2
    bt_hotel2 = QAction(QIcon("./Gambar/Circle.png"), "Hotel Four Points", window)
    bt_hotel2.triggered.connect(lambda : click((Object_hotel.get("Hotel Four Points")),("./Gambar/Four Point.jpg")))
    # button 3
    bt_hotel3 = QAction(QIcon("./Gambar/Circle.png"), "Hotel Blue Sky", window)
    bt_hotel3.triggered.connect(lambda : click((Object_hotel.get("Hotel Blue Sky")),("./Gambar/Blue Sky.jpg")))
    # button 4
    bt_hotel4 = QAction(QIcon("./Gambar/Circle.png"), "Hotel Grand Senyiur", window)
    bt_hotel4.triggered.connect(lambda : click((Object_hotel.get("Hotel Grand Senyiur")),("./Gambar/Grand Senyiur.jpg")))
    # button 5
    bt_hotel5 = QAction(QIcon("./Gambar/Circle.png"), "Hotel Astara", window)
    bt_hotel5.triggered.connect(lambda : click((Object_hotel.get("Hotel Astara")),("./Gambar/Astara.jpg")))

    # wisata alam as bt_wisata
    # button 1
    bt_wisata = QAction(QIcon("./Gambar/Circle.png"), "Lamin Etam", window)
    bt_wisata.triggered.connect(lambda : click((Object_wisata.get("Lamin Etam")),("./Gambar/Lamin Etam.jpg")))
    # button 2
    bt_wisata2 = QAction(QIcon("./Gambar/Circle.png"), "Bukit Bangkirai", window)
    bt_wisata2.triggered.connect(lambda : click((Object_wisata.get("Bukit Bangkirai")),("./Gambar/Bukit Bangkirai.jpg")))
    # button 3
    bt_wisata3 = QAction(QIcon("./Gambar/Circle.png"), "Sungai Wain", window)
    bt_wisata3.triggered.connect(lambda : click((Object_wisata.get("Sungai Wain")),("./Gambar/Sungai Wain.png")))
    # button 4)
    bt_wisata4 = QAction(QIcon("./Gambar/Circle.png"), "Bukit Batu Dinding", window)
    bt_wisata4.triggered.connect(lambda : click((Object_wisata.get("Bukit Batu Dinding")),("./Gambar/Bukit Batu Dinding.jpg")))
    # button 5
    bt_wisata5 = QAction(QIcon("./Gambar/Circle.png"), "Lapangan Merdeka", window)
    bt_wisata5.triggered.connect(lambda : click((Object_wisata.get("Lapangan Merdeka")),("./Gambar/Lapmer.jpg")))
    # button 6
    bt_wisata6 = QAction(QIcon("./Gambar/Circle.png"), "Kebun Raya Balikpapan", window)
    bt_wisata6.triggered.connect(lambda : click((Object_wisata.get("Kebun Raya Balikpapan")),("./Gambar/KRB.jpg")))
    # turunan dari menu sebelum ke submenu
    menu = window.menuBar()
    menu.setStyleSheet(
                        "background-color: rgb(216,216,216,100%);"
                        "font-size: 19px;"
                        "font-weight: bold;"
                        "color:000000;"
                        )

    menu.setFixedWidth(107)

    file_menu = menu.addMenu("\t\t\tWisata\t\t\t")

    file_submenu = file_menu.addMenu("Pantai")
    file_submenu.addAction(bt_pantai)
    file_submenu.addAction(bt_pantai2)
    file_submenu.addAction(bt_pantai3)

    file_submenu = file_menu.addMenu("Pusat Belanja")
    file_submenu.addAction(bt_pusatbelanja)
    file_submenu.addAction(bt_pusatbelanja2)
    file_submenu.addAction(bt_pusatbelanja3)
    file_submenu.addAction(bt_pusatbelanja4)

    file_submenu = file_menu.addMenu("Hotel")
    file_submenu.addAction(bt_hotel)
    file_submenu.addAction(bt_hotel2)
    file_submenu.addAction(bt_hotel3)
    file_submenu.addAction(bt_hotel4)
    file_submenu.addAction(bt_hotel5)
    
    file_submenu = file_menu.addMenu("Wisata")
    file_submenu.addAction(bt_wisata)
    file_submenu.addAction(bt_wisata2)
    file_submenu.addAction(bt_wisata3)
    file_submenu.addAction(bt_wisata4)
    file_submenu.addAction(bt_wisata5)
    file_submenu.addAction(bt_wisata6)
    
    window.show()
    app.exec_()

if __name__ == '__main__':
    windows()



