Jawaban Latihan 1
Nilai HP milik hero1 yang awalnya 100 akan berubah menjadi 500, sehingga saat print(hero1.hp) dijalankan, angka yang ditampilkan adalah 500.

Jawaban Latihan 2
Karena method tersebut perlu mengakses atribut dan method milik lawan, seperti lawan.nama dan lawan.diserang(). Jika yang diterima hanya string, program tidak akan bisa mengurangi HP lawan atau memanggil method diserang, sehingga proses pertarungan tidak dapt berjalan dengan benar.

Jawaban Latihan 3
2. Error ini terjadi karena saat super().__init__() dihapus, constructor milik class Hero tidak dijalankan. Akibatnya atribut na,e, hp, dan attack_power tidak pernah dibuat pada objek Mage, meskipun nilai tersebut dikirim saat pembuatan objek.
3. BErperan untuk menghubungkan class anak dengan class induk agar stribut dan inisialisasi milik class induk tetap dimiliki oleh class anak.

Jawaban Latihan 4
1. Nilai HP tetap muncul dan tidak terjadi error. Hal ini terjadi karena Python menggunakan mekanisme name mangling, dimana atribut hp diubah menjadi __Hero__hp. Meskipun masih bisa diakses, cara ini tidak dianjurkan karena melanggar prinsip enkapsulasi dan dapat merusak integritas data.
2. Setelah logika validasi dihapus dari method set_hp, nilai HP HP Hero dapat menjadi negatif ketika dilakukan hero1.set_hp(-100). Hal ini menyebebkan data HP menjadi tidak valid. Method setter sangat penting karena berfungsi untuk melakukan validasi dan menjaga integritas data agar tetap sesuai dengan aturan permainan, sehingga mencegah terjadinya bug atau perilaku tidak wajar dalam game.

Jawaban Latihan 5
1. Error yang muncul adalah TypeError: cant instantiate avstract class Hero with abstract method serang. Error ini berarti class Hero belum mengimplementasikan method abstrak serang() yang diwajibkan oleh GameUnit. Abstract class bertindak sebagai kontrak yang harus dipenuhi oleh class trunannya. Jika method yang dijanjikan tidak dibuat, maka object dari class tersebut tidak dapat dibuat, sehingga menjaga konsistensi dan desain program.
2. Kesalahan pada kode terjadi karena class Monster didefinisikan di dalam class Hero dan method serang pada Hero tidak didefinisikan dengan benar. Setelah struktur class diperbaiki dan semua method abstrak dari GameUnit diimplementasikan, program dapat dijalankan tanpa error. Abstract class memastikan setiap unit game memiliki perilaku yang konsisten.

Jawaban Latihan 6
1. Polimorfisme memudahkan proprammer untuk menambahkan karakter baru tanpa harus mengubah kode yang sudah ada. Dengan konsep ini, sistem menjadi lebih fleksibel, mudah dikembangkan, dan mengurangi risiko bug saat update game di masa depan.
2. Dengan polimorfisme, kita dapat menambahkan class baru seperti Healer tanpa mengubah struktur program utama. Cukuo memastikan method yang digunakan memiliki nama yang sama.
