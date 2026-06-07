# pyrefly: ignore [missing-import]
from flask import Flask, render_template

app = Flask(__name__)

# ============================================================
# DATA MENU RESTORAN (Statis, tanpa database)
# ============================================================

RESTAURANT_INFO = {
    "name": "Rumah Makan Zulkifli",
    "tagline": "Cita Rasa Autentik Nusantara",
    "description": "Menyajikan hidangan khas Indonesia dengan bumbu rempah pilihan dan resep turun-temurun. Setiap sajian kami dibuat dengan cinta dan bahan-bahan segar berkualitas.",
    "year_founded": 2018,
    "phone": "+62 852-5206-4122",
    "email": "rumahmakanzulkifli@gmail.com",
    "address": "Padoang Doangan, Pangkajene, Sulawesi Selatan",
    "wa_number": "6285252064122",
    "hours": {
        "weekday": "10:00-22:00",
        "weekend": "09:00-23:00"
    },
    "social": {
        "instagram": "@rumahmakanzulkifli",
        "facebook": "Rumah Makan Zulkifli",
        "tiktok": "@rumahmakanzulkifli"
    }
}

MENU_CATEGORIES = [
    {"id": "semua", "label": "Semua Menu", "icon": "\U0001f37d\ufe0f"},
    {"id": "ayam", "label": "Ayam", "icon": "\U0001f357"},
    {"id": "nasi", "label": "Nasi", "icon": "\U0001f35a"},
    {"id": "spesial", "label": "Spesial", "icon": "\u2b50"},
    {"id": "minuman", "label": "Minuman", "icon": "\U0001f964"},
]

MENU_ITEMS = [
    {
        "id": 1,
        "name": "Ayam Geprek",
        "description": "Ayam goreng tepung renyah yang digeprek dengan sambal bawang pedas. Tersedia level pedas 1-5 sesuai selera Anda.",
        "price": 18000,
        "category": "ayam",
        "spicy_level": 3,
        "is_popular": True,
        "is_new": False,
        "image": "ayam-geprek.webp"
    },
    {
        "id": 2,
        "name": "Ayam Lalapan",
        "description": "Ayam goreng kremes disajikan dengan lalapan segar: timun, kemangi, kol, tomat, dan sambal terasi nikmat.",
        "price": 20000,
        "category": "ayam",
        "spicy_level": 2,
        "is_popular": True,
        "is_new": False,
        "image": "ayam-lalapan.webp"
    },
    {
        "id": 3,
        "name": "Ayam Penyet",
        "description": "Ayam goreng yang dipenyet dengan sambal ulek pedas mantap, disajikan dengan nasi hangat dan lalapan.",
        "price": 19000,
        "category": "ayam",
        "spicy_level": 3,
        "is_popular": False,
        "is_new": False,
        "image": "ayam-penyet.webp"
    },
    {
        "id": 4,
        "name": "Ayam Bakar Madu",
        "description": "Ayam kampung bakar dengan olesan madu spesial dan bumbu rempah khas, dimasak dengan arang pilihan.",
        "price": 25000,
        "category": "ayam",
        "spicy_level": 1,
        "is_popular": True,
        "is_new": False,
        "image": "ayam-bakar-madu.webp"
    },
    {
        "id": 5,
        "name": "Nasi Goreng Spesial",
        "description": "Nasi goreng dengan bumbu rahasia chef, telur mata sapi, ayam suwir, kerupuk udang, dan acar segar.",
        "price": 22000,
        "category": "nasi",
        "spicy_level": 2,
        "is_popular": True,
        "is_new": False,
        "image": "nasi-goreng.webp"
    },

    {
        "id": 6,
        "name": "Es Teh Manis",
        "description": "Teh manis segar dengan es batu, diseduh dari daun teh pilihan untuk menemani hidangan Anda.",
        "price": 5000,
        "category": "minuman",
        "spicy_level": 0,
        "is_popular": False,
        "is_new": False,
        "image": "es-teh.webp"
    },
]

TESTIMONIALS = [
    {
        "name": "Rina Sari",
        "text": "Ayam gepreknya juara banget! Sambalnya nampol tapi tetap enak. Pasti balik lagi!",
        "rating": 5,
        "avatar_initial": "RS"
    },
    {
        "name": "Budi Santoso",
        "text": "Rendang sapi paling enak yang pernah saya coba di Jakarta. Bumbunya meresap sempurna. Top!",
        "rating": 5,
        "avatar_initial": "BS"
    },
    {
        "name": "Dewi Lestari",
        "text": "Tempatnya cozy, makanannya lezat, dan harganya ramah di kantong. Nasi goreng spesialnya wajib dicoba!",
        "rating": 5,
        "avatar_initial": "DL"
    },
    {
        "name": "Ahmad Fauzi",
        "text": "Sop iga sapinya luar biasa gurih dan dagingnya empuk banget. Porsinya juga nggak pelit. Recommended!",
        "rating": 4,
        "avatar_initial": "AF"
    },
]

STATS = [
    {"value": 8, "suffix": "+", "label": "Tahun Melayani"},
    {"value": 50, "suffix": "+", "label": "Menu Pilihan"},
    {"value": 10000, "suffix": "+", "label": "Pelanggan Puas"},
    {"value": 4.8, "suffix": "/5", "label": "Rating Google"},
]


# ============================================================
# ROUTES
# ============================================================

@app.route("/")
def index():
    """Halaman utama landing page."""
    popular_items = [item for item in MENU_ITEMS if item["is_popular"]]
    return render_template(
        "index.html",
        restaurant=RESTAURANT_INFO,
        categories=MENU_CATEGORIES,
        menu_items=MENU_ITEMS,
        popular_items=popular_items,
        testimonials=TESTIMONIALS,
        stats=STATS,
    )


if __name__ == "__main__":
    app.run(debug=True, port=5000)
