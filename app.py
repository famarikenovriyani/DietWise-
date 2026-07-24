from flask import Flask, render_template, request
import json

app = Flask(__name__)


# =====================================================
# DATA MENU DIET
# =====================================================

menu_diet = [

    {
        "nama":"Salad Sayur",
        "kalori":220,
        "protein":8,
        "lemak":5,
        "karbo":25,
        "gambar":"images/salad.png"
    },

    {
        "nama":"Ayam Bakar",
        "kalori":330,
        "protein":35,
        "lemak":10,
        "karbo":8,
        "gambar":"images/ayam-bakar.png"
    },

    {
        "nama":"Nasi Merah Ayam",
        "kalori":410,
        "protein":34,
        "lemak":9,
        "karbo":45,
        "gambar":"images/nasi-merah-ayam.png"
    },

    {
        "nama":"Smoothie Buah",
        "kalori":260,
        "protein":9,
        "lemak":4,
        "karbo":42,
        "gambar":"images/smoothie.png"
    },

    {
        "nama":"Oatmeal Buah",
        "kalori":280,
        "protein":10,
        "lemak":5,
        "karbo":50,
        "gambar":"images/oatmeal.png"
    },

    {
        "nama":"Sup Ayam Sehat",
        "kalori":300,
        "protein":25,
        "lemak":8,
        "karbo":18,
        "gambar":"images/sup-ayam.png"
    },

    {
        "nama":"Ikan Bakar",
        "kalori":360,
        "protein":34,
        "lemak":9,
        "karbo":10,
        "gambar":"images/ikan-bakar.png"
    },

    {
        "nama":"Telur Rebus Sayur",
        "kalori":240,
        "protein":18,
        "lemak":7,
        "karbo":15,
        "gambar":"images/telur-rebus.png"
    },

    {
        "nama":"Sandwich Sehat",
        "kalori":310,
        "protein":18,
        "lemak":9,
        "karbo":35,
        "gambar":"images/sandwich.png"
    },

    {
        "nama":"Tumis Sayuran",
        "kalori":230,
        "protein":11,
        "lemak":6,
        "karbo":22,
        "gambar":"images/tumis-sayur.png"
    },

    {
        "nama":"Pepes Ikan",
        "kalori":340,
        "protein":33,
        "lemak":8,
        "karbo":12,
        "gambar":"images/pepes-ikan.png"
    },


    {
        "nama":"Gado-Gado Sehat",
        "kalori":320,
        "protein":16,
        "lemak":11,
        "karbo":30,
        "gambar":"images/gado-gado.png"
    },


    {
        "nama":"Chicken Salad",
        "kalori":290,
        "protein":30,
        "lemak":8,
        "karbo":18,
        "gambar":"images/chicken-salad.png"
    },


    {
        "nama":"Kentang Rebus Ayam",
        "kalori":340,
        "protein":22,
        "lemak":7,
        "karbo":38,
        "gambar":"images/kentang-ayam.png"
    },


    {
        "nama":"Capcay Sayur",
        "kalori":250,
        "protein":12,
        "lemak":6,
        "karbo":24,
        "gambar":"images/capcay.png"
    },


    {
        "nama":"Sate Ayam Tanpa Kulit",
        "kalori":350,
        "protein":36,
        "lemak":10,
        "karbo":8,
        "gambar":"images/sate-ayam.png"
    },


    {
        "nama":"Bubur Oatmeal",
        "kalori":270,
        "protein":9,
        "lemak":5,
        "karbo":45,
        "gambar":"images/bubur-oatmeal.png"
    },


    {
        "nama":"Udang Panggang",
        "kalori":310,
        "protein":33,
        "lemak":7,
        "karbo":10,
        "gambar":"images/udang-panggang.png"
    },


    {
        "nama":"Pasta Gandum",
        "kalori":360,
        "protein":18,
        "lemak":8,
        "karbo":50,
        "gambar":"images/pasta-gandum.png"
    },


    {
        "nama":"Wrap Sayuran",
        "kalori":300,
        "protein":15,
        "lemak":7,
        "karbo":36,
        "gambar":"images/wrap-sayur.png"
    }

]

# =====================================================
# KATEGORI MENU
# =====================================================

kategori_menu = {

    "sarapan": [
        "Oatmeal Buah",
        "Smoothie Buah",
        "Bubur Oatmeal",
        "Sandwich Sehat",
        "Telur Rebus Sayur"
    ],

    "siang": [
        "Ayam Bakar",
        "Nasi Merah Ayam",
        "Pepes Ikan",
        "Ikan Bakar",
        "Kentang Rebus Ayam",
        "Pasta Gandum",
        "Udang Panggang",
        "Sate Ayam Tanpa Kulit"
    ],

    "malam": [
        "Salad Sayur",
        "Chicken Salad",
        "Sup Ayam Sehat",
        "Capcay Sayur",
        "Tumis Sayuran",
        "Wrap Sayuran",
        "Gado-Gado Sehat"
    ]

}


# =====================================================
# HALAMAN
# =====================================================


@app.route("/")
def home():

    return render_template("index.html")



@app.route("/about")
def about():

    return render_template("about.html")



@app.route("/form")
def form():

    return render_template("form.html")


# =====================================================
# REKOMENDASI
# =====================================================


@app.route("/rekomendasi", methods=["POST"])
def rekomendasi():


    nama = request.form["nama"]

    usia = int(request.form["usia"])

    berat = float(request.form["berat"])

    tinggi = float(request.form["tinggi"])

    jenis_kelamin = request.form["jenis_kelamin"]

    aktivitas = float(request.form["aktivitas"])

    # =================================================
    # HITUNG BMI
    # =================================================

    tinggi_meter = tinggi / 100

    bmi = berat / (tinggi_meter ** 2)


    if bmi < 18.5:

        kategori = "Berat Badan Kurang"

    elif bmi < 25:

        kategori = "Normal"

    elif bmi < 30:

        kategori = "Kelebihan Berat Badan"

    else:

        kategori = "Obesitas"




    # =================================================
    # HITUNG KALORI (BMR)
    # =================================================

    if jenis_kelamin == "Laki-laki":


        bmr = (
            88.362
            +
            (13.397 * berat)
            +
            (4.799 * tinggi)
            -
            (5.677 * usia)
        )


    else:


        bmr = (
            447.593
            +
            (9.247 * berat)
            +
            (3.098 * tinggi)
            -
            (4.330 * usia)
        )



    kebutuhan_kalori = bmr * aktivitas

# target satu kali makan
    target_kalori = kebutuhan_kalori / 3


    # =================================================
# PILIH MENU BERDASARKAN BMI
# =================================================

    if bmi < 18.5:

    # Kurus
     menu_terpilih = [
        menu for menu in menu_diet
        if menu["kalori"] >= 300
    ]

    elif bmi < 25:

    # Normal
     menu_terpilih = [
        menu for menu in menu_diet
        if 250 <= menu["kalori"] <= 350
    ]

    else:

    # Gemuk / Obesitas
     menu_terpilih = [
        menu for menu in menu_diet
        if menu["kalori"] <= 300
    ]


    # =================================================
    # WEIGHTED PRODUCT
    # =================================================

    bobot = {
        "kalori": 0.45,
        "protein": 0.30,
        "lemak": 0.15,
        "karbo": 0.10
    }

    target_kalori = kebutuhan_kalori / 3

    nilai_s = []

    for menu in menu_terpilih:

       # ==========================
        # SKOR KALORI
        # ==========================
        selisih = abs(menu["kalori"] - target_kalori)
        skor_kalori = 1 / (selisih + 1)

        # ==========================
        # SKOR PROTEIN
        # ==========================
        skor_protein = menu["protein"] / 36

        # ==========================
        # SKOR LEMAK
        # ==========================
        skor_lemak = 1 / (menu["lemak"] + 1)

        # ==========================
        # SKOR KARBO
        # ==========================
        skor_karbo = menu["karbo"] / 50

        # ==========================
        # WEIGHTED PRODUCT
        # ==========================
        S = (
            (skor_kalori ** 0.45) *
            (skor_protein ** 0.30) *
            (skor_lemak ** 0.15) *
            (skor_karbo ** 0.10)
        )

        nilai_s.append({
            "nama": menu["nama"],
            "gambar": menu["gambar"],
            "kalori": menu["kalori"],
            "protein": menu["protein"],
            "lemak": menu["lemak"],
            "karbo": menu["karbo"],
            "S": S
        })


    # =================================================
    # NORMALISASI NILAI V
    # =================================================


    total_s = sum(

        item["S"]

        for item in nilai_s

    )



    hasil_wp = []



    for item in nilai_s:



        nilai_v = item["S"] / total_s


        hasil_wp.append({


            "nama":item["nama"],

            "gambar":item["gambar"],

            "kalori":item["kalori"],

            "protein":item["protein"],

            "lemak":item["lemak"],

            "karbo":item["karbo"],

            "nilai":round(nilai_v,6)


        })



    hasil_wp.sort(

        key=lambda x:x["nilai"],

        reverse=True
    )

    # =====================================================
    # PILIH MENU TERBAIK PAGI SIANG MALAM
    # =====================================================

    def cari_menu_terbaik():

     if hasil_wp:

        return hasil_wp[0]

     else:

        return None


    sarapan = hasil_wp[0]

    siang = hasil_wp[1]

    malam = hasil_wp[2]



    # =================================================
    # DATA GRAFIK
    # =================================================


    grafik = {


        "nama":[

            item["nama"]

            for item in hasil_wp[:5]

        ],


        "nilai":[

            item["nilai"]

            for item in hasil_wp[:5]

        ]

    }

# =====================================================
# TIPS DIET BERDASARKAN BMI
# =====================================================

    if kategori == "Berat Badan Kurang":

     tips = """
     Perbanyak konsumsi makanan tinggi protein, karbohidrat kompleks,
     serta makan secara teratur 3 kali sehari dan 2 kali camilan sehat.
     """

    elif kategori == "Normal":

     tips = """
     Pertahankan pola makan seimbang, cukupi kebutuhan cairan,
     dan lakukan aktivitas fisik minimal 30 menit setiap hari.
     """

    elif kategori == "Kelebihan Berat Badan":

     tips = """
     Kurangi makanan tinggi gula dan lemak jenuh.
     Pilih makanan tinggi serat serta rutin berolahraga.
     """

    else:

     tips = """
     Batasi konsumsi makanan cepat saji, minuman manis,
     dan lakukan konsultasi dengan tenaga kesehatan
     apabila diperlukan.
     """


    # =================================================
    # KIRIM DATA KE HTML
    # =================================================


    return render_template(

    "rekomendasi.html",

    nama=nama,

    bmi=round(bmi,2),

    kategori=kategori,

    kalori=round(target_kalori),

    rekomendasi=hasil_wp,

    sarapan=sarapan,

    siang=siang,

    malam=malam,

    tips=tips,

    grafik=json.dumps(grafik)

)





# =====================================================
# RUN APP
# =====================================================


if __name__ == "__main__":

    app.run(debug=True)

