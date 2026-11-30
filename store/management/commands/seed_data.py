from django.core.management.base import BaseCommand
from django.utils.text import slugify
from store.models import Category, Product, ProductImage, ProductVariant, PromoCode, BlogPost


class Command(BaseCommand):
    help = "36 ta mahsulot, 8 ta kategoriya, promokodlar va blog maqolalarini yuklaydi"

    def handle(self, *args, **kwargs):
        categories_data = [
            {"name": "Elektronika", "name_ru": "Электроника", "name_en": "Electronics", "icon": "smartphone"},
            {"name": "Maishiy texnika", "name_ru": "Бытовая техника", "name_en": "Home Appliances", "icon": "tv"},
            {"name": "Avto ehtiyot qismlari", "name_ru": "Автозапчасти", "name_en": "Auto Parts", "icon": "car"},
            {"name": "Sanoat uskunalari", "name_ru": "Промышленное оборудование", "name_en": "Industrial Equipment", "icon": "wrench"},
            {"name": "Mebellar va jihozlar", "name_ru": "Мебель и интерьер", "name_en": "Furniture", "icon": "armchair"},
            {"name": "Qurilish", "name_ru": "Строительство и ремонт", "name_en": "Construction", "icon": "hammer"},
            {"name": "Santexnika", "name_ru": "Сантехника", "name_en": "Plumbing", "icon": "droplets"},
            {"name": "Kiyim-kechak", "name_ru": "Одежда и обувь", "name_en": "Clothing & Shoes", "icon": "shirt"},
        ]
        cat_objs = {}
        for c in categories_data:
            cat, _ = Category.objects.update_or_create(slug=slugify(c["name"]), defaults=c)
            cat_objs[c["name"]] = cat

        PromoCode.objects.update_or_create(code="ABUZAY10", defaults={"discount_percent": 10, "is_active": True, "description": "Yangi mijozlar uchun 10% chegirma"})
        PromoCode.objects.update_or_create(code="STAFF20", defaults={"discount_percent": 20, "is_active": True, "description": "VIP 20% chegirma vaucheri"})

        blogs = [
            {"title": "2026-yilda qanday flagman smartfon tanlash kerak?", "category_tag": "Elektronika", "summary": "iPhone 17 Pro Max, Galaxy S24 Ultra va Xiaomi 14 Pro taqqoslovi.", "content": "Abuzay Marketda barcha smartfonlarni 0% boshlang'ich to'lov bilan 12 oyga rasmiylashtirishingiz mumkin.", "image_url": "https://images.pexels.com/photos/788946/pexels-photo-788946.jpeg?auto=compress&cs=tinysrgb&w=800"},
            {"title": "0% Nasiya savdo qanday ishlaydi? To'liq qo'llanma", "category_tag": "Mijozlar uchun", "summary": "Hech qanday penya va yashirin foizlarsiz halol muddatli to'lov.", "content": "Atigi 2 daqiqa ichida Uzcard yoki Humo kartasi orqali rasmiylashtirib, o'sha kunning o'zida qo'lingizga olasiz.", "image_url": "https://images.pexels.com/photos/4968630/pexels-photo-4968630.jpeg?auto=compress&cs=tinysrgb&w=800"},
            {"title": "Uy va ofis uchun ergonomik ish joyi tashkil qilish", "category_tag": "Dizayn va Mebel", "summary": "Ortopedik kreslo va Loft stollari yordamida unumdorlikni oshiring.", "content": "IT mutaxassislari va talabalar uchun bel og'rig'ining oldini oluvchi ortopedik kreslolar to'plamimiz bilan tanishing.", "image_url": "https://images.pexels.com/photos/1957478/pexels-photo-1957478.jpeg?auto=compress&cs=tinysrgb&w=800"},
        ]
        for b in blogs:
            BlogPost.objects.update_or_create(slug=slugify(b["title"]), defaults=b)

        # 36 TA MAHSULOT (Pexels + SVG fallback)
        items = [
            # ELEKTRONIKA (6 ta)
            ("Elektronika", "Apple", "ABZ-IP17", "Apple iPhone 17 Pro Max 256GB Cosmic Blue", 16450000, 17900000, True, '6.9" OLED 120Hz • A19 Pro • 48MP Kamera', "https://images.pexels.com/photos/788946/pexels-photo-788946.jpeg?auto=compress&cs=tinysrgb&w=800"),
            ("Elektronika", "Apple", "ABZ-MBA13", "Apple MacBook Air 13 M2 8/256GB Midnight", 12450000, 13500000, True, '13.6" Liquid Retina • Apple M2 • 18 soat batareya', "https://images.pexels.com/photos/18105/pexels-photo.jpg?auto=compress&cs=tinysrgb&w=800"),
            ("Elektronika", "Samsung", "ABZ-S24U", "Samsung Galaxy S24 Ultra 12/512GB Titanium", 14200000, 15500000, True, 'Snapdragon 8 Gen 3 • S-Pen • 200MP Kamera', "https://images.pexels.com/photos/404280/pexels-photo-404280.jpeg?auto=compress&cs=tinysrgb&w=800"),
            ("Elektronika", "Xiaomi", "ABZ-RN13P", "Xiaomi Redmi Note 13 Pro 8/256GB Ocean Blue", 3290000, 3650000, True, '6.67" AMOLED 120Hz • 200MP • 67W Turbo', "https://images.pexels.com/photos/699122/pexels-photo-699122.jpeg?auto=compress&cs=tinysrgb&w=800"),
            ("Elektronika", "Sony", "ABZ-PS5S", "Sony PlayStation 5 Slim 1TB + 2 ta DualSense", 6890000, 7400000, True, '4K 120fps Gaming • Ultra-High Speed SSD', "https://images.pexels.com/photos/4219883/pexels-photo-4219883.jpeg?auto=compress&cs=tinysrgb&w=800"),
            ("Elektronika", "Apple", "ABZ-APP2", "Apple AirPods Pro 2 USB-C MagSafe Original", 2890000, 3200000, False, 'Active Noise Cancellation • H2 Chip', "https://images.pexels.com/photos/3780681/pexels-photo-3780681.jpeg?auto=compress&cs=tinysrgb&w=800"),

            # MAISHIY TEXNIKA (5 ta)
            ("Maishiy texnika", "Artel", "ABZ-AC12", "Artel Inverter Konditsioner 12 BTU Shahrisabz", 4650000, 5100000, True, '35 kv.m gacha • Full DC Inverter • 3 yil kafolat', "https://images.pexels.com/photos/3965545/pexels-photo-3965545.jpeg?auto=compress&cs=tinysrgb&w=800"),
            ("Maishiy texnika", "LG", "ABZ-LG7KG", "LG Kir yuvish mashinasi 7 kg Direct Drive", 5390000, 5890000, False, '1200 ayl/daq • Bug bilan tozalash • 10 yil kafolat', "https://images.pexels.com/photos/5591581/pexels-photo-5591581.jpeg?auto=compress&cs=tinysrgb&w=800"),
            ("Maishiy texnika", "Samsung", "ABZ-TV55", "Samsung Smart TV 55 4K Crystal UHD HDR", 6450000, 7100000, True, '55 dyuym 4K UHD • Tizen OS • Wi-Fi', "https://images.pexels.com/photos/1201996/pexels-photo-1201996.jpeg?auto=compress&cs=tinysrgb&w=800"),
            ("Maishiy texnika", "Bosch", "ABZ-VAC01", "Bosch Serie 6 Changyutgich 2200W HEPA", 2150000, 2450000, False, 'Kuchli tortish • HEPA 13 filtr • Shovqinsiz', "https://images.pexels.com/photos/4107284/pexels-photo-4107284.jpeg?auto=compress&cs=tinysrgb&w=800"),
            ("Maishiy texnika", "Hofmann", "ABZ-FRG320", "Hofmann No-Frost Muzlatkich 320L Silver", 6990000, 7600000, False, 'Total No-Frost • A++ energiya tejash', "https://images.pexels.com/photos/2343467/pexels-photo-2343467.jpeg?auto=compress&cs=tinysrgb&w=800"),

            # AVTO EHTIYOT QISMLARI (4 ta)
            ("Avto ehtiyot qismlari", "70mai", "ABZ-DVR4K", "Chevrolet Cobalt / Gentra Video Registrator 4K", 890000, 1100000, True, 'Old va orqa kamera • Tungi koʻrish • Wi-Fi GPS', "https://images.pexels.com/photos/3802510/pexels-photo-3802510.jpeg?auto=compress&cs=tinysrgb&w=800"),
            ("Avto ehtiyot qismlari", "Kumho", "ABZ-KMH15", "Kumho Solus 195/65 R15 Shinalar (4 dona)", 2480000, 2800000, False, 'Janubiy Koreya • Yumshoq protektor', "https://images.pexels.com/photos/3806288/pexels-photo-3806288.jpeg?auto=compress&cs=tinysrgb&w=800"),
            ("Avto ehtiyot qismlari", "Delkor", "ABZ-BAT60", "Delkor 60Ah Akkumulyator Koreya Original", 980000, 1150000, False, '60 Ah • Yuqori start toki • 2 yil kafolat', "https://images.pexels.com/photos/190574/pexels-photo-190574.jpeg?auto=compress&cs=tinysrgb&w=800"),
            ("Avto ehtiyot qismlari", "Teyes", "ABZ-CC3L", "Teyes CC3L Android Monitor Gentra / Cobalt", 2350000, 2700000, True, '9 dyuym QLED • CarPlay • Orqa kamera sovgʻa', "https://images.pexels.com/photos/112460/pexels-photo-112460.jpeg?auto=compress&cs=tinysrgb&w=800"),

            # SANOAT USKUNALARI (4 ta)
            ("Sanoat uskunalari", "Ingco", "ABZ-MMA250", "Ingco Inverter Payvandlash Apparati MMA-250", 1450000, 1680000, False, '250A quvvat • 1.6-5.0 mm elektrod • IGBT', "https://images.pexels.com/photos/209235/pexels-photo-209235.jpeg?auto=compress&cs=tinysrgb&w=800"),
            ("Sanoat uskunalari", "Total", "ABZ-CMP50", "Total Havo Kompressori 50 Litr 2.2 kVt", 2650000, 2950000, False, '8 Bar bosim • 50L resiver • Avtostop', "https://images.pexels.com/photos/162553/keys-workshop-mechanic-tools-162553.jpeg?auto=compress&cs=tinysrgb&w=800"),
            ("Sanoat uskunalari", "Crown", "ABZ-GEN35", "Crown Benzogenerator 3.5 kVt Mis Oʻramli", 4350000, 4800000, True, '100% mis obmotka • AVR kuchlanish nazorati', "https://images.pexels.com/photos/257736/pexels-photo-257736.jpeg?auto=compress&cs=tinysrgb&w=800"),
            ("Sanoat uskunalari", "Makita", "ABZ-BLG125", "Makita Burchakli Silliqlash Mashinasi 125mm", 940000, 1100000, False, '1100W • 11 000 ayl/daq • Yaponiya standarti', "https://images.pexels.com/photos/1249611/pexels-photo-1249611.jpeg?auto=compress&cs=tinysrgb&w=800"),

            # MEBELLAR VA JIHOZLAR (4 ta)
            ("Mebellar va jihozlar", "Cougar", "ABZ-CHR01", "Ergonomik Ortopedik Ofis va Geymer Kreslosi", 1790000, 2100000, True, 'Nafas oluvchi toʻr • Bel tayanchi • 150 kg', "https://images.pexels.com/photos/1957478/pexels-photo-1957478.jpeg?auto=compress&cs=tinysrgb&w=800"),
            ("Mebellar va jihozlar", "LoftStudio", "ABZ-DSK140", "Loft Kompyuter va Ish Stoli 140x70 sm", 1250000, 1490000, False, 'Metall karkas • Laminat LDSP • Mustahkam', "https://images.pexels.com/photos/374074/pexels-photo-374074.jpeg?auto=compress&cs=tinysrgb&w=800"),
            ("Mebellar va jihozlar", "Comfort", "ABZ-SOFA3", "Zamonaviy Yumshoq Divan Krovat Velvet Blue", 5490000, 6200000, False, 'Ortopedik prujina • Yuviladigan mato', "https://images.pexels.com/photos/1866149/pexels-photo-1866149.jpeg?auto=compress&cs=tinysrgb&w=800"),
            ("Mebellar va jihozlar", "IkeaStyle", "ABZ-SHF05", "5 Qavatli Kitob va Dekor Javoni", 790000, 950000, False, 'Zamonaviy dizayn • Oson yigʻiladi', "https://images.pexels.com/photos/1350789/pexels-photo-1350789.jpeg?auto=compress&cs=tinysrgb&w=800"),

            # QURILISH (4 ta)
            ("Qurilish", "Bosch", "ABZ-GSR180", "Bosch GSR 180-LI Akkumulyatorli Shurupovert", 1620000, 1850000, True, '2 ta 18V Li-Ion batareya • Keys va 23 nasadka', "https://images.pexels.com/photos/1249611/pexels-photo-1249611.jpeg?auto=compress&cs=tinysrgb&w=800"),
            ("Qurilish", "DeWalt", "ABZ-PRF26", "DeWalt SDS-Plus Perforator 800W Professional", 1890000, 2150000, False, '3 rejim • Beton va gʻisht uchun • Keys', "https://images.pexels.com/photos/209235/pexels-photo-209235.jpeg?auto=compress&cs=tinysrgb&w=800"),
            ("Qurilish", "Huepar", "ABZ-LZR3D", "Huepar 3D Lazer Nivelir 12 Chiziqli Yashil Nur", 1120000, 1300000, False, '360° yashil lazer • Shtativ va pult toʻplamda', "https://images.pexels.com/photos/834892/pexels-photo-834892.jpeg?auto=compress&cs=tinysrgb&w=800"),
            ("Qurilish", "Alutex", "ABZ-LDR04", "Alyuminiy Transformer Narvon 4x4 (4.7 metr)", 1180000, 1350000, False, '150 kg yuk • Yengil va mustahkam', "https://images.pexels.com/photos/2219024/pexels-photo-2219024.jpeg?auto=compress&cs=tinysrgb&w=800"),

            # SANTEXNIKA (4 ta)
            ("Santexnika", "Ariston", "ABZ-ARS80", "Ariston 80L Elektr Suv Isitgich (Boiler)", 2340000, 2600000, False, 'Titan qoplamali bak • 2.0 kVt • 5 yil kafolat', "https://images.pexels.com/photos/1457842/pexels-photo-1457842.jpeg?auto=compress&cs=tinysrgb&w=800"),
            ("Santexnika", "Grohe", "ABZ-GRH01", "Grohe Dush Tizimi Tropik Yomgʻir Termostat", 2890000, 3300000, True, 'Germaniya • Xrom qoplama • 5 yil kafolat', "https://images.pexels.com/photos/1910472/pexels-photo-1910472.jpeg?auto=compress&cs=tinysrgb&w=800"),
            ("Santexnika", "Granit", "ABZ-SNK02", "Oshxona Moykasi Qora Kvarts + Smesitel", 960000, 1150000, False, 'Tirnalmaydi • Shovqin yutuvchi qoplama', "https://images.pexels.com/photos/2062426/pexels-photo-2062426.jpeg?auto=compress&cs=tinysrgb&w=800"),
            ("Santexnika", "Grundfos", "ABZ-PMP25", "Grundfos Suv Bosimini Oshiruvchi Nasos", 1540000, 1780000, False, 'Avtomatik yoqiladi • Shovqinsiz ishlaydi', "https://images.pexels.com/photos/257736/pexels-photo-257736.jpeg?auto=compress&cs=tinysrgb&w=800"),

            # KIYIM-KECHAK (5 ta)
            ("Kiyim-kechak", "Nike", "ABZ-NKZ01", "Nike Air Zoom Pegasus Yugurish Krossovkasi", 680000, 850000, True, 'Nafas oluvchi toʻr • Yumshoq amortizatsiya', "https://images.pexels.com/photos/2529148/pexels-photo-2529148.jpeg?auto=compress&cs=tinysrgb&w=800"),
            ("Kiyim-kechak", "Adidas", "ABZ-ADU24", "Adidas Ultraboost Light Sport Oyoq Kiyimi", 740000, 890000, False, 'Boost texnologiyasi • 39-44 oʻlchamlar', "https://images.pexels.com/photos/1598505/pexels-photo-1598505.jpeg?auto=compress&cs=tinysrgb&w=800"),
            ("Kiyim-kechak", "ZaraMan", "ABZ-JKT09", "Erkaklar Klassik Kuzgi-Qishki Kurtkasi Navy", 590000, 750000, False, 'Suv oʻtkazmaydigan mato • Issiq astar', "https://images.pexels.com/photos/1040945/pexels-photo-1040945.jpeg?auto=compress&cs=tinysrgb&w=800"),
            ("Kiyim-kechak", "Lacoste", "ABZ-PLO12", "Lacoste Original Paxta Polo Futbolka", 340000, 420000, False, '100% tabiiy paxta • S, M, L, XL', "https://images.pexels.com/photos/428340/pexels-photo-428340.jpeg?auto=compress&cs=tinysrgb&w=800"),
            ("Kiyim-kechak", "Casio", "ABZ-GSH01", "Casio G-Shock Suvga Chidamli Qoʻl Soati", 1290000, 1500000, True, '200m suvga chidamli • Zarbaga bardoshli', "https://images.pexels.com/photos/190819/pexels-photo-190819.jpeg?auto=compress&cs=tinysrgb&w=800"),
        ]

        for cat_name, brand, sku, name, price, old_p, feat, mat, img in items:
            cat = cat_objs[cat_name]
            slug = slugify(name)
            product, _ = Product.objects.update_or_create(
                slug=slug,
                defaults={
                    "category": cat,
                    "brand": brand,
                    "sku_code": sku,
                    "name": name,
                    "description": f"{name} — {mat}. O'zbekiston bo'ylab rasmiy kafolat va 24 soat ichida bepul yetkazib berish xizmati bilan taqdim etiladi.",
                    "material_info": mat,
                    "specs_json": {"Brend": brand, "Artikul": sku, "Xususiyat": mat, "Kafolat": "12 oy rasmiy kafolat"},
                    "base_price": price,
                    "old_price": old_p,
                    "image_url": img,
                    "is_featured": feat,
                }
            )
            ProductVariant.objects.update_or_create(
                sku=f"{sku}-STD",
                defaults={"product": product, "color": "Royal Blue / Black", "color_hex": "#0052ff", "size": "Standard", "price": price, "stock": 24}
            )

        self.stdout.write(self.style.SUCCESS("36 ta mahsulot va barcha ma'lumotlar muvaffaqiyatli yuklandi!"))
