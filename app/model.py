import threading
from pathlib import Path
from typing import Any, Dict, List, Optional
import numpy as np
import pandas as pd


# ==========================================
# 1. LOAD DATASET & PERSISTENCE
# ==========================================

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "destinations_clean.csv"

_data_lock = threading.Lock()
df_destinations = pd.read_csv(DATA_PATH)

CATEGORY_COLUMNS = [
    "culinary",
    "culture",
    "nature",
    "shopping",
    "adventure",
    "history",
    "family"
]

CITY_DESCRIPTIONS = {
    "Jakarta": (
        "Jakarta merupakan kota metropolitan dinamis yang memadukan wisata sejarah dan budaya di Monas, kemegahan "
        "Masjid Istiqlal, Masjid Agung Sunda Kelapa, dan Masjid Ramlie Musofa, cagar budaya Betawi Setu Babakan, Kota Tua, "
        "kuliner malam Jalan Sabang, kelezatan Restoran Natrabu Minang & Garuda Padang, Hutan Kota GBK Senayan, danau asri Taman Ayodya, Tebet Eco Park, hingga TMII."
    ),
    "Bandung": (
        "Bandung menyuguhkan pesona kemegahan arsitektur terapung Masjid Raya Al Jabbar, pertunjukan budaya Saung Angklung "
        "Udjo, Museum Geologi, kelezatan Restoran Sunda Raja Rasa Pasteur, keindahan anggrek Orchid Forest Cikole, Kawah Putih "
        "Ciwidey, Floating Market, kuliner malam Lengkong Kecil, rindangnya Taman Balai Kota, serta Alun-Alun & Masjid Raya Bandung."
    ),
    "Yogyakarta": (
        "Yogyakarta adalah pusat kebudayaan dan sejarah Jawa yang memikat lewat kemegahan Keraton Ngayogyakarta "
        "Hadiningrat, sajian bangsawan Restoran Bale Raos Keraton, Masjid Gedhe Kauman, Taman Sari, sentra dakwah Masjid "
        "Jogokariyan, wahana Sindu Kusuma Edupark (SKE), keaslian gudeg Wijilan, edukasi sains Taman Pintar, hingga Malioboro."
    ),
    "Surabaya": (
        "Surabaya menawarkan wisata sejarah kepahlawanan melalui Tugu Pahlawan dan Monumen Kapal Selam, keanggunan "
        "Masjid Nasional Al-Akbar, Masjid Cheng Hoo, wisata religi Sunan Ampel, satwa legendaris Kebun Binatang Surabaya, "
        "sejarah perbankan Museum De Javasche Bank, ekowisata bakau Gunung Anyar, keasrian Taman Flora Bratang, perahu Kalimas, hingga Surabaya North Quay."
    ),
    "Medan": (
        "Medan adalah kota multikultural yang kaya akan peninggalan bersejarah seperti Istana Maimun, Masjid Raya "
        "Al-Mashun, kelezatan rendang legendaris Restoran Garuda Gajah Mada, Masjid Al-Osmani, kuliner malam Pagaruyung, "
        "Museum Perkebunan, Museum Negeri Sumut, Danau Siombak, Avros Park, Taman Beringin, hingga sentra Pos Bloc."
    ),
    "Singapore": (
        "Singapore memukau sebagai destinasi kelas dunia dengan keajaiban futuristik Gardens by the Bay dan Jewel Changi, "
        "cagar budaya Masjid Sultan Kampong Gelam, kuliner legendaris Singapore Zam Zam Restaurant (sejak 1908), sentra Melayu "
        "Geylang Serai Market, panorama Mount Faber Peak, pesona alam Pulau Ubin, Bird Paradise Mandai, hingga Night Safari."
    ),
    "Kuala Lumpur": (
        "Kuala Lumpur menggabungkan kemegahan pencakar langit Menara KL dan KLCC Park dengan keindahan arsitektur islami "
        "Masjid Negara, Masjid Wilayah Persekutuan, dan Masjid Jamek, sajian Melayu otentik Restoran Rebung Chef Ismail, kuliner "
        "Kampung Baru, kanopi Taman Eko Rimba KL, kubah biru Planetarium Negara, Pusat Sains Negara, hingga seni Central Market."
    ),
    "Penang": (
        "Penang adalah pulau warisan dunia UNESCO yang terkenal dengan seni mural George Town, panorama Penang Hill, "
        "kemegahan Masjid Terapung Tanjung Bungah, nasi kandar tertua Restoran Hameediyah 1907, taman pesisir Gurney Bay, "
        "konservasi penyu Pantai Kerachut, taman sejarah Sia Boey Prangin, jajanan halal Padang Brown, hingga Padang Kota Lama."
    ),
    "Bangkok": (
        "Bangkok menghadirkan perpaduan spektakuler antara The Grand Palace, dek kaca megah King Power Mahanakhon SkyWalk, "
        "kelezatan briyani Restoran Yusup Pochana, edukasi antariksa Bangkok Planetarium, kuliner Charoen Krung Soi 36 Haroon, "
        "Sanam Luang Royal Plaza, Museum Siam, danau Benjakitti Forest Park, pasar terapung Khlong Lat Mayom, hingga Safari World."
    ),
    "Manila": (
        "Manila menyajikan napak tilas sejarah di Fort Santiago & Rizal Shrine, kawasan Intramuros, kemegahan Golden Mosque "
        "di Quiapo, ruang publik Bonifacio High Street BGC, taman hijau asri Ayala Triangle Gardens Makati, suaka alam Ninoy "
        "Aquino Parks & Wildlife, keasrian UP Diliman Sunken Garden, hutan kota La Mesa Eco Park, hingga Manila Bay Sunset Boardwalk."
    ),
    "Seoul": (
        "Seoul menawarkan harmoni sempurna antara kemegahan istana Gyeongbokgung & Gwanghwamun Plaza, Changdeokgung, "
        "Bukchon Hanok Village, kelezatan otentik Makan Halal Korean Restaurant Itaewon, keasrian Gyeongui Line Forest Park, "
        "panorama benteng Seoul City Wall Naksan, resto halal Usadan-ro, taman gantung Seoullo 7017, hingga Myeongdong."
    ),
    "Bali": (
        "Bali adalah destinasi pulau tropis kelas dunia yang tersohor dengan keindahan Danau Beratan & Masjid Al-Hidayah "
        "Bedugul, sawah Tegallalang, kemegahan patung Taman Dedari Ubud, Air Terjun Tegenungan, Desa Wisata Candikuning & "
        "Penglipuran, kaldera Kintamani, serta pesona pantai ramah keluarga di Pantai Mengiat Nusa Dua, Padang Padang, Jimbaran, dan Sanur."
    ),
    "Tokyo": (
        "Tokyo menyuguhkan perpaduan menakjubkan antara keasrian taman Shinjuku Gyoen, Ueno Park, kelezatan Gyumon Halal "
        "Ramen Asakusa, pesona sakura Meguro Riverside Park, lanskap danau Kiyosumi Gardens, taman klasik Rikugi Garden, "
        "air terjun Shinjuku Central Park, pesisir Kasai Rinkai Park, kemegahan Tokyo Camii, hingga futuristik Tokyo Skytree."
    ),
    "Kyoto": (
        "Kyoto merupakan jantung kebudayaan dan warisan sejarah Jepang yang kaya akan istana kuno Kyoto Imperial Palace "
        "dan Nijo Castle, keasrian Kyoto Botanical Gardens & Kyoto Gyoen, ketenangan jalur Philosopher's Path, jembatan "
        "Togetsukyo Arashiyama, biota air Kyoto Aquarium Umekoji, Kyoto City Zoo, Kamo River Delta, Maruyama Park, hingga Nishiki Market."
    ),
    "Osaka": (
        "Osaka merupakan kota metropolitan terbesar di wilayah Kansai yang dikenal sebagai ibukota kuliner Jepang dengan "
        "kanal Dotonbori, kastil bersejarah Osakajo, pantai marmer putih Rinku Park, kemegahan arsitektur Osaka City Central Public Hall & "
        "Nakanoshima Rose Garden, Minoo Park, Expo '70 Commemorative Park, taman botani Nagai Park, sains Osaka Science Museum, hingga Kaiyukan."
    ),
    "Dubai": (
        "Dubai merupakan pusat wisata halal dan metropolitan modern terkemuka di Asia Barat yang menyuguhkan kemegahan "
        "Jumeirah Mosque dan Dubai Quranic Park, kemewahan The Dubai Mall, danau pirus Hatta Dam di Pegunungan Hajar, kubah tropis "
        "The Green Planet, kubah kupu-kupu Dubai Butterfly Garden, pesisir Dubai Islands Beach, Al Mamzar Beach Park, hingga safari gurun."
    )
}

CITY_IMAGES = {
    "Jakarta": "https://images.unsplash.com/photo-1555899434-94d1368aa7af?w=800&auto=format&fit=crop&q=80",
    "Bandung": "https://images.unsplash.com/photo-1588668214407-6ea9a6d8c272?w=800&auto=format&fit=crop&q=80",
    "Yogyakarta": "https://images.unsplash.com/photo-1584810359583-96fc3448beaa?w=800&auto=format&fit=crop&q=80",
    "Surabaya": "https://images.unsplash.com/photo-1605810230434-7631ac76ec81?w=800&auto=format&fit=crop&q=80",
    "Medan": "https://images.unsplash.com/photo-1596402184320-417e7178b2cd?w=800&auto=format&fit=crop&q=80",
    "Singapore": "https://images.unsplash.com/photo-1525625293386-3f8f99389edd?w=800&auto=format&fit=crop&q=80",
    "Kuala Lumpur": "https://images.unsplash.com/photo-1596422846543-75c6fc197f07?w=800&auto=format&fit=crop&q=80",
    "Penang": "https://images.unsplash.com/photo-1571210862729-78a52d3779a2?w=800&auto=format&fit=crop&q=80",
    "Bangkok": "https://images.unsplash.com/photo-1508009603885-50cf7c579365?w=800&auto=format&fit=crop&q=80",
    "Manila": "https://images.unsplash.com/photo-1518509562904-e7ef99cdcc86?w=800&auto=format&fit=crop&q=80",
    "Seoul": "https://images.unsplash.com/photo-1538485399081-7191377e8241?w=800&auto=format&fit=crop&q=80",
    "Bali": "https://images.unsplash.com/photo-1537996194471-e657df975ab4?w=800&auto=format&fit=crop&q=80",
    "Tokyo": "https://images.unsplash.com/photo-1503899036084-c55cdd92da26?w=800&auto=format&fit=crop&q=80",
    "Kyoto": "https://images.unsplash.com/photo-1493976040374-85c8e12f0c0e?w=800&auto=format&fit=crop&q=80",
    "Osaka": "https://images.unsplash.com/photo-1589308078059-be1415eab4c3?w=800&auto=format&fit=crop&q=80",
    "Dubai": "https://images.unsplash.com/photo-1512453979798-5ea266f8880c?w=800&auto=format&fit=crop&q=80"
}


def get_destination_image(data_or_row: dict) -> str:
    """Mengembalikan URL foto placeholder Unsplash berkualitas tinggi sesuai jenis destinasi."""
    name = str(data_or_row.get("name", "")).lower()
    types = str(data_or_row.get("types", "")).lower()
    text = name + " " + types

    if any(k in text for k in ["hotel", "resort", "accommodation", "suites", "syariah", "homestay"]):
        return "https://images.unsplash.com/photo-1566073771259-6a8506099945?w=800&auto=format&fit=crop&q=80"
    if any(k in text for k in ["aquarium", "ocean park", "sea life", "water"]):
        return "https://images.unsplash.com/photo-1544551763-46a013bb70d5?w=800&auto=format&fit=crop&q=80"
    if any(k in text for k in ["taman mini", "ancol", "lotte world", "dino", "theme park", "theme_park", "amusement"]):
        return "https://images.unsplash.com/photo-1513889961551-628c1e5e2ee9?w=800&auto=format&fit=crop&q=80"
    if any(k in text for k in ["bird", "zoo", "safari", "wildlife", "butterfly"]):
        return "https://images.unsplash.com/photo-1555169062-013468b47731?w=800&auto=format&fit=crop&q=80"
    if any(k in text for k in ["pantai", "beach", "quay", "jetty", "jetties", "harbor"]):
        return "https://images.unsplash.com/photo-1507525428034-b723cf961d3e?w=800&auto=format&fit=crop&q=80"
    if any(k in text for k in ["masjid", "mosque"]):
        return "https://images.unsplash.com/photo-1584551246679-0daf3d275d0f?w=800&auto=format&fit=crop&q=80"
    if any(k in text for k in ["temple", "vihara", "kuil", "wat", "church", "gereja", "katedral", "shrine"]):
        return "https://images.unsplash.com/photo-1548013146-72479768bada?w=800&auto=format&fit=crop&q=80"
    if any(k in text for k in ["palace", "istana", "keraton", "throne"]):
        return "https://images.unsplash.com/photo-1548013146-72479768bada?w=800&auto=format&fit=crop&q=80"
    if any(k in text for k in ["menara", "tower", "skywalk", "skypark", "flyer", "supertree", "helix", "deck"]):
        return "https://images.unsplash.com/photo-1506973035872-a4ec16b8e8d9?w=800&auto=format&fit=crop&q=80"
    if any(k in text for k in ["mural", "street art", "art & culture", "bloc", "cyber", "village", "hanok"]):
        return "https://images.unsplash.com/photo-1561055657-b9e0bf0fa360?w=800&auto=format&fit=crop&q=80"
    if any(k in text for k in ["malioboro", "myeongdong", "market", "shopping", "chinatown", "slasar", "braga"]):
        return "https://images.unsplash.com/photo-1519671482749-fd09be7ccebf?w=800&auto=format&fit=crop&q=80"
    if any(k in text for k in ["tebing", "hutan", "forest", "botanic", "garden", "park", "taman", "kawah", "flower dome"]):
        return "https://images.unsplash.com/photo-1448375240586-882707db888b?w=800&auto=format&fit=crop&q=80"
    if any(k in text for k in ["restoran", "restaurant", "kuliner", "sate", "gudeg", "warung", "cafe", "bistro", "dining", "nasi", "ayam", "kebab", "ramen", "bakso", "catering"]):
        return "https://images.unsplash.com/photo-1555396273-367ea4eb4db5?w=800&auto=format&fit=crop&q=80"
    if any(k in text for k in ["museum", "monumen", "monument", "statue", "arca", "mansion", "benteng", "fort", "kapal selam"]):
        return "https://images.unsplash.com/photo-1565008447742-97f6f38c985c?w=800&auto=format&fit=crop&q=80"
    return CITY_IMAGES.get(data_or_row.get("city"), "https://images.unsplash.com/photo-1507525428034-b723cf961d3e?w=800&auto=format&fit=crop&q=80")


def recalculate_features(df: pd.DataFrame) -> pd.DataFrame:
    """
    Menghitung ulang fitur turunan ketika dataset berubah:
    1. category_count = penjumlahan kolom kategori (culinary, culture, nature, shopping, adventure, history, family)
    2. review_log = log1p(review_count)
    3. rating_norm = MinMax scaling rating terhadap seluruh dataset
    4. popularity_norm = MinMax scaling review_log terhadap seluruh dataset
    """
    if df.empty:
        return df

    # 1. category_count
    df["category_count"] = df[CATEGORY_COLUMNS].sum(axis=1).astype(int)

    # 2. review_log
    df["review_log"] = np.log1p(df["review_count"].astype(float))

    # 3. rating_norm
    rating_min = df["rating"].min()
    rating_max = df["rating"].max()
    if rating_max > rating_min:
        df["rating_norm"] = (df["rating"] - rating_min) / (rating_max - rating_min)
    else:
        df["rating_norm"] = 1.0

    # 4. popularity_norm
    rev_log_min = df["review_log"].min()
    rev_log_max = df["review_log"].max()
    if rev_log_max > rev_log_min:
        df["popularity_norm"] = (df["review_log"] - rev_log_min) / (rev_log_max - rev_log_min)
    else:
        df["popularity_norm"] = 1.0

    return df


def _save_and_sync(df: pd.DataFrame):
    """
    Menyimpan perubahan ke file destinations_clean.csv dan memperbarui variabel memori df_destinations.
    Harus dipanggil di dalam _data_lock.
    """
    global df_destinations
    df.to_csv(DATA_PATH, index=False)
    df_destinations = df.copy()


# ==========================================
# 2. CRUD OPERATIONS
# ==========================================

def get_all_destinations() -> List[Dict[str, Any]]:
    """Mengambil daftar semua destinasi wisata dari dataset."""
    with _data_lock:
        records = []
        for _, row in df_destinations.iterrows():
            item = {
                "id": int(row["id"]),
                "name": str(row["name"]),
                "city": str(row["city"]),
                "country": str(row["country"]),
                "rating": float(row["rating"]),
                "review_count": int(row["review_count"]),
            }
            if "description" in row and pd.notna(row["description"]):
                item["description"] = str(row["description"])
            if "image_url" in row and pd.notna(row["image_url"]):
                item["image_url"] = str(row["image_url"])
            records.append(item)
        return records


def get_destination_by_id(destination_id: int) -> Optional[Dict[str, Any]]:
    """Mengambil satu destinasi wisata berdasarkan ID."""
    with _data_lock:
        matches = df_destinations[df_destinations["id"] == destination_id]
        if matches.empty:
            return None
        row = matches.iloc[0]
        item = {
            "id": int(row["id"]),
            "name": str(row["name"]),
            "city": str(row["city"]),
            "country": str(row["country"]),
            "rating": float(row["rating"]),
            "review_count": int(row["review_count"]),
        }
        if "description" in row and pd.notna(row["description"]):
            item["description"] = str(row["description"])
        if "image_url" in row and pd.notna(row["image_url"]):
            item["image_url"] = str(row["image_url"])
        return item


def create_destination(data: dict) -> Dict[str, Any]:
    """
    Menambahkan destinasi baru.
    ID otomatis dibuat: integer terbesar + 1 (mencegah duplikat).
    Menghitung ulang fitur dan menyimpan ke CSV.
    """
    with _data_lock:
        global df_destinations
        if df_destinations.empty or "id" not in df_destinations.columns:
            new_id = 1
        else:
            new_id = int(df_destinations["id"].max()) + 1

        desc = data.get("description") or CITY_DESCRIPTIONS.get(data["city"], "")
        img_url = data.get("image_url") or get_destination_image(data)

        new_row = {
            "id": new_id,
            "name": data["name"],
            "city": data["city"],
            "country": data["country"],
            "description": desc,
            "image_url": img_url,
            "address": data["address"],
            "rating": float(data["rating"]),
            "review_count": int(data["review_count"]),
            "types": data.get("types", ""),
            "latitude": float(data["latitude"]),
            "longitude": float(data["longitude"]),
            "culinary": int(data["culinary"]),
            "culture": int(data["culture"]),
            "nature": int(data["nature"]),
            "shopping": int(data["shopping"]),
            "adventure": int(data["adventure"]),
            "history": int(data["history"]),
            "family": int(data["family"]),
        }

        new_df = pd.concat([df_destinations, pd.DataFrame([new_row])], ignore_index=True)
        new_df = recalculate_features(new_df)
        _save_and_sync(new_df)

        return {
            "id": new_id,
            "name": new_row["name"],
            "city": new_row["city"],
            "country": new_row["country"],
            "rating": new_row["rating"],
            "review_count": new_row["review_count"],
            "description": new_row["description"],
            "image_url": new_row["image_url"],
        }


def update_destination(destination_id: int, data: dict) -> Optional[Dict[str, Any]]:
    """
    Memperbarui destinasi berdasarkan ID.
    ID tidak boleh diubah.
    Menghitung ulang fitur dan menyimpan ke CSV.
    """
    with _data_lock:
        global df_destinations
        matches = df_destinations.index[df_destinations["id"] == destination_id].tolist()
        if not matches:
            return None
        idx = matches[0]

        df = df_destinations.copy()
        df.loc[idx, "name"] = data["name"]
        df.loc[idx, "city"] = data["city"]
        df.loc[idx, "country"] = data["country"]
        if "description" in data and data["description"]:
            df.loc[idx, "description"] = data["description"]
        elif "description" not in df.columns or pd.isna(df.loc[idx, "description"]):
            df.loc[idx, "description"] = CITY_DESCRIPTIONS.get(data["city"], "")

        if "image_url" in data and data["image_url"]:
            df.loc[idx, "image_url"] = data["image_url"]
        elif "image_url" not in df.columns or pd.isna(df.loc[idx, "image_url"]):
            df.loc[idx, "image_url"] = get_destination_image(data)

        df.loc[idx, "address"] = data["address"]
        df.loc[idx, "rating"] = float(data["rating"])
        df.loc[idx, "review_count"] = int(data["review_count"])
        df.loc[idx, "types"] = data.get("types", "")
        df.loc[idx, "latitude"] = float(data["latitude"])
        df.loc[idx, "longitude"] = float(data["longitude"])
        df.loc[idx, "culinary"] = int(data["culinary"])
        df.loc[idx, "culture"] = int(data["culture"])
        df.loc[idx, "nature"] = int(data["nature"])
        df.loc[idx, "shopping"] = int(data["shopping"])
        df.loc[idx, "adventure"] = int(data["adventure"])
        df.loc[idx, "history"] = int(data["history"])
        df.loc[idx, "family"] = int(data["family"])

        df = recalculate_features(df)
        _save_and_sync(df)

        return {
            "id": destination_id,
            "name": data["name"],
            "city": data["city"],
            "country": data["country"],
            "rating": float(data["rating"]),
            "review_count": int(data["review_count"]),
            "description": str(df.loc[idx, "description"]) if "description" in df.columns and pd.notna(df.loc[idx, "description"]) else "",
            "image_url": str(df.loc[idx, "image_url"]) if "image_url" in df.columns and pd.notna(df.loc[idx, "image_url"]) else "",
        }


def update_destination_image(destination_id: int, image_url: str) -> Optional[Dict[str, Any]]:
    """
    Memperbarui atau menetapkan URL gambar destinasi wisata berdasarkan ID.
    Menyimpan perubahan langsung ke CSV.
    """
    with _data_lock:
        global df_destinations
        matches = df_destinations.index[df_destinations["id"] == destination_id].tolist()
        if not matches:
            return None
        idx = matches[0]

        df = df_destinations.copy()
        df.loc[idx, "image_url"] = image_url
        _save_and_sync(df)

        row = df.loc[idx]
        return {
            "id": destination_id,
            "name": str(row["name"]),
            "city": str(row["city"]),
            "country": str(row["country"]),
            "rating": float(row["rating"]),
            "review_count": int(row["review_count"]),
            "description": str(row["description"]) if "description" in df.columns and pd.notna(row["description"]) else "",
            "image_url": str(row["image_url"]),
        }


def update_destination_description(destination_id: int, description: str) -> Optional[Dict[str, Any]]:
    """
    Memperbarui atau menetapkan deskripsi tempat wisata berdasarkan ID.
    Menyimpan perubahan langsung ke CSV.
    """
    with _data_lock:
        global df_destinations
        matches = df_destinations.index[df_destinations["id"] == destination_id].tolist()
        if not matches:
            return None
        idx = matches[0]

        df = df_destinations.copy()
        df.loc[idx, "description"] = description
        _save_and_sync(df)

        row = df.loc[idx]
        return {
            "id": destination_id,
            "name": str(row["name"]),
            "city": str(row["city"]),
            "country": str(row["country"]),
            "rating": float(row["rating"]),
            "review_count": int(row["review_count"]),
            "description": str(row["description"]),
            "image_url": str(row["image_url"]) if "image_url" in df.columns and pd.notna(row["image_url"]) else "",
        }


def update_destination_details(destination_id: int, description: Optional[str] = None, image_url: Optional[str] = None) -> Optional[Dict[str, Any]]:
    """
    Memperbarui gambar dan/atau deskripsi destinasi wisata sekaligus berdasarkan ID.
    Menyimpan perubahan langsung ke CSV.
    """
    with _data_lock:
        global df_destinations
        matches = df_destinations.index[df_destinations["id"] == destination_id].tolist()
        if not matches:
            return None
        idx = matches[0]

        df = df_destinations.copy()
        if description is not None:
            df.loc[idx, "description"] = description
        if image_url is not None:
            df.loc[idx, "image_url"] = image_url
        _save_and_sync(df)

        row = df.loc[idx]
        return {
            "id": destination_id,
            "name": str(row["name"]),
            "city": str(row["city"]),
            "country": str(row["country"]),
            "rating": float(row["rating"]),
            "review_count": int(row["review_count"]),
            "description": str(row["description"]) if "description" in df.columns and pd.notna(row["description"]) else "",
            "image_url": str(row["image_url"]) if "image_url" in df.columns and pd.notna(row["image_url"]) else "",
        }


def delete_destination(destination_id: int) -> bool:
    """
    Menghapus destinasi berdasarkan ID.
    Menghitung ulang fitur pada sisa dataset dan menyimpan ke CSV.
    """
    with _data_lock:
        global df_destinations
        matches = df_destinations.index[df_destinations["id"] == destination_id].tolist()
        if not matches:
            return False

        df = df_destinations.drop(index=matches[0]).reset_index(drop=True)
        df = recalculate_features(df)
        _save_and_sync(df)
        return True


# ==========================================
# 3. ACTIVITY MAPPING
# ==========================================

activity_mapping = {
    "Relaxing": [
        "nature",
        "culture"
    ],
    "Exploration": [
        "culture",
        "history",
        "shopping"
    ],
    "Adventure": [
        "adventure",
        "nature"
    ]
}


# ==========================================
# 4. TRAVEL TYPE MAPPING
# ==========================================

travel_type_mapping = {
    "Solo": [
        "culture",
        "history",
        "shopping",
        "adventure"
    ],
    "Couple": [
        "nature",
        "culture",
        "culinary"
    ],
    "Family": [
        "family",
        "nature",
        "adventure"
    ],
    "Friends": [
        "adventure",
        "shopping",
        "culinary"
    ]
}


# ==========================================
# 5. RECOMMEND CITIES
# ==========================================

def recommend_cities(
    interests,
    activity,
    travel_type,
    top_n=5
):
    with _data_lock:
        df = df_destinations.copy()

    # Interest Match
    df["interest_match"] = (
        df[interests].sum(axis=1) / len(interests)
    )

    # Activity Match
    activity_categories = activity_mapping.get(
        activity,
        []
    )

    if activity_categories:
        df["activity_match"] = (
            df[activity_categories].sum(axis=1)
            / len(activity_categories)
        )
    else:
        df["activity_match"] = 0

    # Travel Type Match
    travel_categories = travel_type_mapping.get(
        travel_type,
        []
    )

    if travel_categories:
        df["travel_type_match"] = (
            df[travel_categories].sum(axis=1)
            / len(travel_categories)
        )
    else:
        df["travel_type_match"] = 0

    # Weighted Score
    df["score"] = (
        (df["interest_match"] * 0.40) +
        (df["activity_match"] * 0.15) +
        (df["travel_type_match"] * 0.15) +
        (df["rating_norm"] * 0.15) +
        (df["popularity_norm"] * 0.15)
    )

    # Ambil 3 destinasi terbaik dari setiap kota
    top_destinations = (
        df.sort_values(
            ["city", "score"],
            ascending=[True, False]
        )
        .groupby("city")
        .head(3)
    )

    # Hitung skor kota
    city_scores = (
        top_destinations
        .groupby(
            ["city", "country"],
            as_index=False
        )
        .agg(
            city_score=("score", "mean"),
            best_destination_score=("score", "max")
        )
    )

    city_scores["city_score_percent"] = (
        city_scores["city_score"] * 100
    )

    city_scores["description"] = city_scores["city"].map(CITY_DESCRIPTIONS).fillna("")
    city_scores["image_url"] = city_scores["city"].map(CITY_IMAGES).fillna("")

    # Ranking kota
    city_scores = city_scores.sort_values(
        "city_score",
        ascending=False
    )

    return city_scores.head(top_n)


# ==========================================
# 6. RECOMMEND DESTINATIONS BY CITY
# ==========================================

def recommend_destinations_by_city(
    city,
    interests,
    activity,
    travel_type,
    top_n=5
):
    with _data_lock:
        df = df_destinations.copy()

    # Filter berdasarkan kota
    df = df[
        df["city"].str.lower() == city.lower()
    ].copy()

    if df.empty:
        return pd.DataFrame()

    # Interest Match
    df["interest_match"] = (
        df[interests].sum(axis=1) / len(interests)
    )

    # Activity Match
    activity_categories = activity_mapping.get(
        activity,
        []
    )

    if activity_categories:
        df["activity_match"] = (
            df[activity_categories].sum(axis=1)
            / len(activity_categories)
        )
    else:
        df["activity_match"] = 0

    # Travel Type Match
    travel_categories = travel_type_mapping.get(
        travel_type,
        []
    )

    if travel_categories:
        df["travel_type_match"] = (
            df[travel_categories].sum(axis=1)
            / len(travel_categories)
        )
    else:
        df["travel_type_match"] = 0

    # Weighted Score
    df["score"] = (
        (df["interest_match"] * 0.40) +
        (df["activity_match"] * 0.15) +
        (df["travel_type_match"] * 0.15) +
        (df["rating_norm"] * 0.15) +
        (df["popularity_norm"] * 0.15)
    )

    df["score_percent"] = df["score"] * 100

    # Ranking destinasi
    result = df.sort_values(
        "score",
        ascending=False
    ).head(top_n)

    cols = [
        "name",
        "city",
        "country",
        "rating",
        "review_count",
        "score_percent"
    ]
    if "description" in result.columns:
        cols.append("description")
    if "image_url" in result.columns:
        cols.append("image_url")

    return result[cols]