
![Smart Prosthetic Socket Monitoring](assets/banner.png)

<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=Poppins&weight=600&size=22&pause=1000&color=DB7093&center=true&vCenter=true&width=850&lines=Smart+Prosthetic+Socket+Monitoring;Biomedical+Engineering+Project;ROS2+%7C+Python+%7C+Real-Time+Monitoring;Technology+for+Better+Quality+of+Life" alt="Typing Animation">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/ROS2-Lyrical-B76E91?style=for-the-badge">
  <img src="https://img.shields.io/badge/Python-Programming-CA8CA9?style=for-the-badge">
  <img src="https://img.shields.io/badge/Tkinter-GUI-D8A0B8?style=for-the-badge">
  <img src="https://img.shields.io/badge/Platform-Windows-925B76?style=for-the-badge">
</p>

<p align="center">
  <b>Tugas Besar UAS Robotika Medis</b><br>
  Program Studi Teknik Biomedis<br>
  Institut Teknologi Sumatera<br>
</p>

---

<p align="center">
  <a href="#pendahuluan">
    <img src="https://img.shields.io/badge/🌷_ABOUT-EBA9C3?style=for-the-badge">
  </a>
  <a href="#fitur-sistem">
    <img src="https://img.shields.io/badge/🎀_FEATURES-D88DAA?style=for-the-badge">
  </a>
  <a href="#mengunduh-project">
    <img src="https://img.shields.io/badge/💌_DOWNLOAD-C77598?style=for-the-badge">
  </a>
  <a href="#pengujian-sistem">
    <img src="https://img.shields.io/badge/🩷_RESULTS-B76E91?style=for-the-badge">
  </a>
</p>

<p align="center">♡ ────────── ✿ ────────── ♡</p>

<h3 align="center">୨ৎ Project at a Glance ୨ৎ</h3>

<p align="center">
  <img src="https://img.shields.io/badge/ROS2_Nodes-2-DB7093?style=for-the-badge">
  <img src="https://img.shields.io/badge/Virtual_Sensors-4-FF69B4?style=for-the-badge">
  <img src="https://img.shields.io/badge/Alert_Levels-3-EBA9C3?style=for-the-badge">
  <img src="https://img.shields.io/badge/Monitoring-Real_Time-C77598?style=for-the-badge">
</p>

## 🌸 Daftar Isi

- [Profil Anggota Kelompok](#profil-anggota-kelompok)
- [Pendahuluan](#pendahuluan)
- [Tujuan Proyek](#tujuan-proyek)
- [Fitur Sistem](#fitur-sistem)
- [Diagram Blok Sistem](#diagram-blok-sistem)
- [Perangkat yang Digunakan](#perangkat-yang-digunakan)
- [Instalasi ROS2](#instalasi-ros2)
- [Mengunduh Project](#mengunduh-project)
- [Pembuatan Workspace dan Package](#pembuatan-workspace-dan-package)
- [Pembuatan Node](#pembuatan-node)
- [Build Package](#build-package)
- [Menjalankan Sistem](#menjalankan-sistem)
- [Pengujian Sistem](#pengujian-sistem)
- [RQT Graph](#rqt-graph)
- [Struktur Folder](#struktur-folder)
- [Troubleshooting](#troubleshooting)
- [Timeline Proyek](#timeline-proyek)
- [Kesimpulan](#kesimpulan)

---

## Profil Anggota Kelompok

| Nama | NIM |
|---|---|
| Annisa Ghani Kamila | 123430097 |
| Syakila Nursyifa | 123430090 |
| Rosa Verettina Pasaribu | Isi NIM |

**Program Studi:** Teknik Biomedis  
**Institusi:** Institut Teknologi Sumatera  
**Mata Kuliah:** Robotika Medis  

---

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=rect&color=0:FCE7F3,50:DB7093,100:FCE7F3&height=5" width="100%">
</p>

<p align="center">୨୧ ────────── 🌷 ────────── ୨୧</p>

## Pendahuluan

Prostesis kaki membantu individu yang mengalami amputasi dalam menunjang mobilitas dan aktivitas sehari-hari. Salah satu komponen penting pada prostesis kaki adalah soket, yang berfungsi sebagai penghubung antara sisa anggota tubuh dan struktur prostesis.

Interaksi antara sisa anggota tubuh dan soket dapat menghasilkan distribusi tekanan yang berbeda pada setiap titik kontak. Konsentrasi beban yang berlebihan pada bagian tertentu dapat berkaitan dengan ketidaknyamanan pengguna.

Smart Prosthetic Socket Monitoring dikembangkan sebagai simulasi sistem pemantauan distribusi beban pada empat titik soket prostesis menggunakan Robot Operating System 2 (ROS2).

Sistem menggunakan keyboard sebagai perangkat input untuk menghasilkan data sensor virtual. Data tersebut dikirim melalui komunikasi publisher dan subscriber, kemudian ditampilkan melalui antarmuka grafis dengan indikator warna dan peringatan otomatis.

Proyek ini berfokus pada implementasi komunikasi ROS2 dan simulasi pemantauan beban, tanpa menggunakan sensor fisik maupun pengujian terhadap pasien.

---

## Tujuan Proyek

1. Mengimplementasikan sistem komunikasi publisher dan subscriber berbasis ROS2.
2. Membuat simulasi pembacaan empat sensor virtual pada soket prostesis.
3. Menampilkan distribusi beban melalui antarmuka grafis secara real-time.
4. Mengidentifikasi titik sensor dengan nilai beban tertinggi.
5. Mengembangkan sistem peringatan otomatis berdasarkan aturan yang telah ditentukan.

---

## Fitur Sistem

- Pemantauan empat titik sensor virtual.
- Pengaturan nilai sensor melalui keyboard.
- Pengiriman data secara berkala setiap 0,2 detik.
- Visualisasi soket prostesis.
- Identifikasi nilai beban tertinggi.
- Peringatan visual otomatis.
- Deteksi kehilangan koneksi publisher.
- Reset nilai sensor.

### Indikator Status

| Warna | Nilai relatif | Status |
|---|---:|---|
| 🟢 Hijau | 0–40 | Normal |
| 🟡 Kuning | >40–60 | Perhatian |
| 🔴 Merah | >60–100 | Peringatan |
| ⚪ Abu-abu | Tidak ada data | Menunggu data atau koneksi terputus |

> **Catatan:** Nilai 0–100 dan batas status merupakan parameter simulasi, bukan hasil pengukuran tekanan dalam satuan klinis.

---

## Diagram Blok Sistem

![Diagram Blok Sistem](assets/diagram_blok.png)

Sistem terdiri atas tiga bagian utama, yaitu input, pemrosesan dan komunikasi ROS2, serta output.

| Komponen | Fungsi |
|---|---|
| Keyboard | Mengatur nilai sensor virtual |
| Pressure Publisher | Membaca input dan mengirimkan data |
| `/socket_pressure` | Topic komunikasi ROS2 |
| Pressure Subscriber | Menerima dan mengolah data |
| GUI Tkinter | Menampilkan hasil monitoring dan peringatan |

---

## Perangkat yang Digunakan

### Hardware

- Laptop atau komputer
- Keyboard
- Layar monitor

Tidak diperlukan sensor fisik, Arduino, maupun ESP32 karena proyek dikembangkan dalam bentuk simulasi.

### Software

| Software | Fungsi |
|---|---|
| Windows 11 | Sistem operasi |
| ROS2 Lyrical | Sistem komunikasi antar-node |
| Pixi | Pengelolaan environment dan dependensi |
| Python | Bahasa pemrograman |
| Tkinter | Pembuatan antarmuka grafis |
| Colcon | Build package ROS2 |
| RQT Graph | Visualisasi hubungan node dan topic |
| GitHub | Penyimpanan source code dan dokumentasi |

---

## Instalasi ROS2

### 1. Persiapan instalasi

Instalasi menggunakan ROS2 Lyrical versi Windows binary dan Pixi.

Referensi instalasi:

- [Dokumentasi ROS2](https://docs.ros.org/)
- [ROS2 Releases](https://github.com/ros2/ros2/releases)
- [Instalasi Pixi](https://pixi.sh/latest/)

### 2. Instalasi awal

1. Instal Pixi sesuai panduan resminya.
2. Unduh binary ROS2 Lyrical untuk Windows.
3. Ekstrak berkas instalasi ke direktori `C:\dev\lyrical`.
4. Buka Command Prompt.
5. Instal dependensi Pixi.

```cmd
cd /d C:\dev\lyrical
pixi install
```

Apabila paket binary menyertakan skrip persiapan instalasi, jalankan sesuai panduan distribusi yang digunakan.

```cmd
pixi run python preinstall_setup_windows.py
```

### 3. Aktivasi environment ROS2

```cmd
cd /d C:\dev\lyrical
pixi shell
call C:\dev\lyrical\local_setup.bat
```

### 4. Pemeriksaan instalasi

```cmd
ros2 pkg list
colcon --help
python -m tkinter
```

Proyek menggunakan package Python sehingga tidak memerlukan instalasi compiler Visual Studio tambahan pada environment pengujian yang digunakan.

---

## Mengunduh Project

Pastikan ROS2 Lyrical, Pixi, Python, dan Tkinter telah tersedia sebelum menjalankan project.

Source code dapat diperoleh melalui dua cara berikut.

### Opsi 1 — Download ZIP

1. Buka halaman utama repository.
2. Klik tombol hijau **Code**.
3. Pilih **Download ZIP**.
4. Ekstrak file ZIP yang telah diunduh.
5. Salin folder `src` ke dalam workspace `C:\dev\prosthetic_ws`.

### Opsi 2 — Git Clone

Jika Git telah terinstal, repository dapat diunduh melalui Command Prompt.

```cmd
cd /d C:\dev
git clone https://github.com/annisaghani-cheezz/Smart-Prosthetic-Socket-Monitoring.git prosthetic_ws
```

Gunakan perintah clone tersebut apabila folder `prosthetic_ws` belum ada atau masih kosong.

### Melanjutkan Penggunaan

Setelah source code tersedia, aktifkan environment ROS2, kemudian lanjutkan ke bagian [Build Package](#build-package).

Pengguna yang telah mengunduh source code tidak perlu membuat ulang package maupun menulis ulang node publisher dan subscriber.

---

## Pembuatan Workspace dan Package

Buat workspace baru melalui Command Prompt setelah ROS2 diaktifkan.

```cmd
mkdir C:\dev\prosthetic_ws\src
cd /d C:\dev\prosthetic_ws\src
```

Buat package ROS2 berbasis Python.

```cmd
ros2 pkg create smart_prosthetic_socket --build-type ament_python --dependencies rclpy std_msgs --license Apache-2.0
```

Periksa struktur package.

```cmd
tree /F
```

---

## Pembuatan Node

Sistem menggunakan dua node utama yang berkomunikasi melalui satu topic ROS2.

### 1. Pressure Publisher

Node publisher berfungsi membaca input keyboard, mengatur empat nilai sensor virtual, dan mengirimkan data melalui topic `/socket_pressure`.

**Nama node:** `/pressure_publisher`

**Source code:** [pressure_publisher.py](src/smart_prosthetic_socket/smart_prosthetic_socket/pressure_publisher.py)

### 2. Pressure Subscriber

Node subscriber menerima data dari publisher, menentukan status setiap sensor, mengidentifikasi nilai tertinggi, dan memperbarui visualisasi Tkinter.

**Nama node:** `/pressure_subscriber`

**Source code:** [pressure_subscriber.py](src/smart_prosthetic_socket/smart_prosthetic_socket/pressure_subscriber.py)

### 3. Topic ROS2

| Parameter | Keterangan |
|---|---|
| Nama topic | `/socket_pressure` |
| Tipe data | `std_msgs/msg/Float32MultiArray` |
| Jumlah nilai | 4 |
| Interval pengiriman | 0,2 detik |

### 4. Konfigurasi setup.py

Tambahkan konfigurasi berikut pada bagian `entry_points` agar kedua node dapat dijalankan melalui ROS2.

```python
entry_points={
    'console_scripts': [
        'pressure_publisher = smart_prosthetic_socket.pressure_publisher:main',
        'pressure_subscriber = smart_prosthetic_socket.pressure_subscriber:main',
    ],
},
```

---

## Build Package

Kembali ke direktori workspace.

```cmd
cd /d C:\dev\prosthetic_ws
```

Lakukan build package.

```cmd
colcon build --packages-select smart_prosthetic_socket
```

<h3>Hasil Build Package</h3>

<p align="center">
  <img src="documentation/build_success.png" width="850">
</p>

<p align="center">
  <i>Hasil build package smart_prosthetic_socket menggunakan Colcon.</i>
</p>

<p>Proses build berhasil diselesaikan dalam waktu 21,2 detik dengan ringkasan <code>1 package finished</code>. Hasil ini menunjukkan bahwa package berhasil dibangun dan dapat dilanjutkan ke tahap pengujian.</p>

Aktifkan hasil build.

```cmd
call install\local_setup.bat
```

Periksa executable yang tersedia.

```cmd
ros2 pkg executables smart_prosthetic_socket
```

Hasil build yang diperoleh selama pengujian:

```text
Summary: 1 package finished [21.2s]
```

---

## Menjalankan Sistem

Sistem dijalankan menggunakan tiga tab Command Prompt.

### CMD 1 — Publisher

```cmd
cd /d C:\dev\lyrical
pixi shell
call C:\dev\lyrical\local_setup.bat
cd /d C:\dev\prosthetic_ws
call install\local_setup.bat
ros2 run smart_prosthetic_socket pressure_publisher
```


<h3>Tampilan Node Publisher</h3>

<p align="center">
  <img src="documentation/publisher.png" width="850">
</p>

<p align="center">
  <i>Antarmuka terminal untuk mengendalikan simulasi empat sensor beban.</i>
</p>

<p>Node publisher memungkinkan pengguna memilih sensor depan, belakang, kiri, dan kanan serta mengubah nilai beban menggunakan keyboard. Data simulasi kemudian dikirim melalui topic <code>/socket_pressure</code> menuju node subscriber.</p>

### CMD 2 — Subscriber

```cmd
cd /d C:\dev\lyrical
pixi shell
call C:\dev\lyrical\local_setup.bat
cd /d C:\dev\prosthetic_ws
call install\local_setup.bat
ros2 run smart_prosthetic_socket pressure_subscriber
```

### CMD 3 — Monitoring ROS2

```cmd
cd /d C:\dev\lyrical
pixi shell
call C:\dev\lyrical\local_setup.bat
cd /d C:\dev\prosthetic_ws
call install\local_setup.bat
```

Periksa node dan topic.

```cmd
ros2 node list
ros2 topic list
ros2 topic info /socket_pressure
```

<h3>Hasil Pemeriksaan Topic</h3>

<p align="center">
  <img src="documentation/topic_info.png" width="650">
</p>

<p align="center">
  <i>Hasil pemeriksaan koneksi publisher dan subscriber.</i>
</p>

<ul>
  <li><b>Topic:</b> /socket_pressure</li>
  <li><b>Message type:</b> std_msgs/msg/Float32MultiArray</li>
  <li><b>Publisher count:</b> 1</li>
  <li><b>Subscription count:</b> 1</li>
</ul>

<p>Hasil pengujian awal menunjukkan bahwa terdapat satu node pengirim dan satu node penerima yang terhubung melalui topic yang sama.</p>

Periksa isi data.

```cmd
ros2 topic echo /socket_pressure
```

<h3>Hasil Pengiriman Data Sensor</h3>

<p align="center">
  <img src="documentation/topic_echo.png" width="650">
</p>

<p align="center">
  <i>Data simulasi empat sensor yang dikirim melalui topic /socket_pressure.</i>
</p>

<table>
  <tr>
    <th>Sensor Depan</th>
    <th>Sensor Belakang</th>
    <th>Sensor Kiri</th>
    <th>Sensor Kanan</th>
  </tr>
  <tr>
    <td align="center">25.0</td>
    <td align="center">30.0</td>
    <td align="center">28.0</td>
    <td align="center">32.0</td>
  </tr>
</table>

<p>Hasil pengujian menunjukkan bahwa data dari keempat sensor simulasi berhasil dipublikasikan melalui topic ROS2 dalam bentuk array bertipe Float32MultiArray.</p>

Tekan Ctrl+C pada CMD 3 untuk menghentikan echo, kemudian jalankan RQT Graph.

```cmd
ros2 run rqt_graph rqt_graph
```

---

## Pengujian Sistem

### Kontrol Keyboard

| Tombol | Fungsi |
|---|---|
| 1 | Memilih sensor depan |
| 2 | Memilih sensor belakang |
| 3 | Memilih sensor kiri |
| 4 | Memilih sensor kanan |
| W | Menambah nilai sensor sebesar 5 |
| S | Mengurangi nilai sensor sebesar 5 |
| R | Reset nilai sensor |
| Q | Menghentikan publisher |

### Hasil Pengujian

| Kondisi | Pengujian | Hasil |
|---|---|---|
| Normal | Sensor kanan bernilai 32 | Indikator hijau |
| Perhatian | Sensor kanan dinaikkan menjadi 47 | Indikator kuning |
| Peringatan | Sensor kanan dinaikkan menjadi 82 | Indikator merah |
| Reset | Menekan tombol R | Nilai sensor kembali ke kondisi awal |


<h3>Visualisasi Hasil Pengujian</h3>

<table>
  <tr>
    <th>🟢 Kondisi Normal</th>
    <th>🟠 Kondisi Perhatian</th>
    <th>🔴 Kondisi Peringatan</th>
  </tr>
  <tr>
    <td><img src="documentation/status_normal.png" width="260"></td>
    <td><img src="documentation/status_perhatian.png" width="260"></td>
    <td><img src="documentation/status_peringatan.png" width="260"></td>
  </tr>
  <tr>
    <td align="center">32/100</td>
    <td align="center">47/100</td>
    <td align="center">82/100</td>
  </tr>
  <tr>
    <td align="center">Status normal</td>
    <td align="center">Beban meningkat</td>
    <td align="center">Beban tinggi</td>
  </tr>
</table>

<h3>Pengujian Fitur Reset</h3>

<p align="center">
  <img src="documentation/status_reset.png" width="450">
</p>

<p>Pengujian fitur reset dilakukan dengan menekan tombol R. Nilai sensor kanan kembali dari 82 menjadi 32, sesuai dengan nilai awal simulasi.</p>

<blockquote>
  Seluruh nilai beban menggunakan skala relatif simulasi 0–100, bukan satuan tekanan klinis.
</blockquote>

---

## RQT Graph

RQT Graph digunakan untuk memvisualisasikan hubungan komunikasi antara node publisher, topic, dan node subscriber.

```text
/pressure_publisher
         |
         v
/socket_pressure
         |
         v
/pressure_subscriber
```

Hasil pengujian menunjukkan bahwa kedua node berhasil berkomunikasi melalui topic `/socket_pressure`.

 <p align="center">   <img src="documentation/rqt_graph.png" alt="RQT Graph Smart Prosthetic Socket Monitoring" width="850"> </p>  <p align="center">   <i>Hasil visualisasi komunikasi antar-node melalui RQT Graph.</i> </p>

---

## Struktur Folder

```text
prosthetic_ws/
├── build/
├── install/
├── log/
└── src/
    └── smart_prosthetic_socket/
        ├── resource/
        ├── smart_prosthetic_socket/
        │   ├── __init__.py
        │   ├── pressure_publisher.py
        │   └── pressure_subscriber.py
        ├── test/
        ├── package.xml
        ├── setup.py
        ├── setup.cfg
        └── LICENSE
```

Folder `build`, `install`, dan `log` dihasilkan setelah proses build sehingga tidak perlu diunggah ke repository.

<h3>Dokumentasi Struktur Package ROS2</h3>

<p align="center">
  <img src="documentation/tree_folder.png" width="750">
</p>

<p align="center">
  <i>Struktur direktori dan file package smart_prosthetic_socket berdasarkan hasil perintah tree /F.</i>
</p>

---

## Troubleshooting

| Kendala | Penyebab | Solusi |
|---|---|---|
| `The system cannot find the path specified` | Lokasi folder ROS2 yang digunakan tidak sesuai | Menggunakan direktori instalasi yang benar, yaitu `C:\dev\lyrical` |
| Warning RTI Connext DDS | Middleware RTI Connext tidak tersedia | Melanjutkan pengujian menggunakan middleware ROS2 yang tersedia dan berfungsi |
| `install\local_setup.bat` tidak ditemukan | CMD baru belum berada pada workspace dan environment belum diaktifkan | Mengaktifkan Pixi dan ROS2, kemudian masuk ke `C:\dev\prosthetic_ws` |
| `rqt_graph is not recognized` | Perintah langsung tidak ditemukan pada PATH Windows | Menjalankan `ros2 run rqt_graph rqt_graph` |


<h3>Dokumentasi Kendala Pengembangan</h3>

<table>
  <tr>
    <th>Kesalahan Lokasi Direktori</th>
    <th>Perintah RQT Graph Tidak Dikenali</th>
  </tr>
  <tr>
    <td><img src="documentation/error_path.webp" width="400"></td>
    <td><img src="documentation/error_rqt.webp" width="400"></td>
  </tr>
  <tr>
    <td>Direktori yang dituju tidak ditemukan oleh sistem.</td>
    <td>Perintah rqt_graph tidak dikenali secara langsung pada terminal Windows.</td>
  </tr>
  <tr>
    <td><b>Solusi:</b> Menggunakan lokasi direktori instalasi dan workspace yang sesuai.</td>
    <td><b>Solusi:</b> Menjalankan perintah <code>ros2 run rqt_graph rqt_graph</code>.</td>
  </tr>
</table>

<p>Kendala instalasi, aktivasi environment, dan penggunaan RQT Graph berhasil ditangani sehingga sistem dapat dijalankan.</p>

<p><b>Catatan pengujian ulang:</b> Pemeriksaan topic melalui terminal sempat menghasilkan pesan Unknown topic meskipun publisher dan aplikasi monitoring masih berkomunikasi. Fungsi utama sistem kembali diverifikasi melalui pengujian reset, tetapi penyebab kendala deteksi topic pada terminal belum dipastikan.</p>
---

## Timeline Proyek

| Tanggal | Kegiatan |
|---|---|
| 27 Desember 2026 | Penentuan konsep dan rancangan sistem |
| 27 Desember 2026 | Pembuatan workspace dan package ROS2 |
| 27 Desember 2026 | Pembuatan publisher, subscriber, dan GUI |
| 27 Desember 2026 | Build, pengujian sistem, dan RQT Graph |
| 28 Desember 2026 | Pembuatan repository dan dokumentasi GitHub |
| 28–31 Desember 2026 | Finalisasi dokumentasi dan persiapan pengumpulan |

---

## Kesimpulan

Smart Prosthetic Socket Monitoring berhasil dikembangkan sebagai simulasi pemantauan distribusi beban pada soket prostesis berbasis ROS2. Sistem menggunakan dua node utama dengan komunikasi melalui topic `/socket_pressure`.

Publisher berhasil mengirimkan data sensor virtual, sedangkan subscriber berhasil menerima dan mengolah data serta menampilkan visualisasi dan peringatan secara real-time.

Pengujian menunjukkan bahwa perubahan nilai sensor dapat direspons melalui perubahan indikator warna. Keberhasilan komunikasi antar-node juga ditunjukkan melalui RQT Graph.

Sistem masih terbatas pada simulasi dan belum menggunakan sensor fisik maupun validasi klinis. Pengembangan selanjutnya dapat dilakukan dengan mengintegrasikan sensor gaya, mikrokontroler, dan sistem pengukuran tekanan yang terkalibrasi.

---

<p align="center">
  <b>Smart Prosthetic Socket Monitoring</b><br>
  Teknik Biomedis — Institut Teknologi Sumatera<br>
  Robotika Medis
</p>

---

<div align="center">

  <img src="https://readme-typing-svg.demolab.com?font=Poppins&weight=700&size=30&duration=3000&pause=1500&color=DB7093&center=true&vCenter=true&width=650&height=65&lines=%E2%99%A1+Thank+You+for+Visiting%21+%E2%99%A1" alt="Thank You for Visiting!">

  <p>
    🌷 Exploring Medical Robotics through Simulation 🌷
  </p>

  <p>
    <b>Smart Prosthetic Socket Monitoring</b>
  </p>

  <p>
    Teknik Biomedis | Institut Teknologi Sumatera
  </p>

  <img src="https://img.shields.io/badge/MADE_WITH_%E2%99%A1_LOVE-DB7093?style=for-the-badge">
  <img src="https://img.shields.io/badge/PROJECT_%C2%B7_MEDICAL_ROBOTICS-F4A7BB?style=for-the-badge">

  <p>♡ ────────── ୨ৎ ────────── ♡</p>

  <img src="https://capsule-render.vercel.app/api?type=wave&color=0:FFB6D9,50:FF85B3,100:DB7093&height=160&section=footer" width="100%">

</div>
