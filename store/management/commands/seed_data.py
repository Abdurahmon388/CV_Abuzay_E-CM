from django.core.management.base import BaseCommand
from django.utils.text import slugify
from store.models import Category, Product, ProductVariant, PromoCode


class Command(BaseCommand):
    help = "Faqat Smartfonlar, Noutbuklar va Aksessuarlarni 8 ta to'liq ishlaydigan kategoriya bilan yuklaydi"

    def handle(self, *args, **kwargs):
        Category.objects.all().delete()

        categories_data = [
            {"name": "Smartfonlar", "name_ru": "Смартфоны", "name_en": "Smartphones", "name_ar": "الهواتف الذكية", "icon": "smartphone"},
            {"name": "Noutbuklar", "name_ru": "Ноутбуки", "name_en": "Laptops", "name_ar": "أجهزة اللابتوب", "icon": "laptop"},
            {"name": "Smart soatlar", "name_ru": "Смарт-часы", "name_en": "Smartwatches", "name_ar": "الساعات الذكية", "icon": "watch"},
            {"name": "Audio va Quloqchinlar", "name_ru": "Аудио и наушники", "name_en": "Audio & Headphones", "name_ar": "السماعات والصوتيات", "icon": "headphones"},
            {"name": "Zaryadlovchi va PowerBank", "name_ru": "Зарядки и PowerBank", "name_en": "Chargers & PowerBanks", "name_ar": "الشواحن وبنوك الطاقة", "icon": "battery-charging"},
            {"name": "Chexol va Himoya oynasi", "name_ru": "Чехлы и стекла", "name_en": "Cases & Screen Protectors", "name_ar": "أغطية وحماية الشاشة", "icon": "shield"},
            {"name": "Noutbuk aksessuarlari", "name_ru": "Аксессуары для ноутбуков", "name_en": "Laptop Accessories", "name_ar": "إكسسوارات اللابتوب", "icon": "mouse"},
            {"name": "Planshetlar", "name_ru": "Планшеты", "name_en": "Tablets", "name_ar": "الأجهزة اللوحية", "icon": "tablet"},
        ]
        cat_objs = {}
        for c in categories_data:
            cat, _ = Category.objects.update_or_create(slug=slugify(c["name"]), defaults=c)
            cat_objs[c["name"]] = cat

        PromoCode.objects.update_or_create(code="ABUZAY10", defaults={"discount_percent": 10, "is_active": True})
        PromoCode.objects.update_or_create(code="STAFF20", defaults={"discount_percent": 20, "is_active": True})

        items = [
            # SMARTFONLAR
            ("Smartfonlar", "Apple", "ABZ-IP16PM", "Apple iPhone 16 Pro Max 256GB Desert Titanium", "Смартфон Apple iPhone 16 Pro Max 256GB", "Apple iPhone 16 Pro Max 256GB", "آيفون 16 برو ماكس 256 جيجابايت", 14950000, 16500000, True, '6.9" Super Retina XDR • A18 Pro • 48MP', "https://images.pexels.com/photos/788946/pexels-photo-788946.jpeg?auto=compress&cs=tinysrgb&w=800"),
            ("Smartfonlar", "Apple", "ABZ-IP15P", "Apple iPhone 15 Pro 256GB Natural Titanium", "Смартфон Apple iPhone 15 Pro 256GB", "Apple iPhone 15 Pro 256GB", "آيفون 15 برو 256 جيجابايت", 12450000, 13800000, True, '6.1" OLED 120Hz • A17 Pro • Titan korpus', "https://images.pexels.com/photos/699122/pexels-photo-699122.jpeg?auto=compress&cs=tinysrgb&w=800"),
            ("Smartfonlar", "Samsung", "ABZ-S24U", "Samsung Galaxy S24 Ultra 12/256GB Titanium", "Смартфон Samsung Galaxy S24 Ultra 256GB", "Samsung Galaxy S24 Ultra 256GB", "سامسونج جالاكسي S24 ألترا", 11890000, 13200000, True, 'Snapdragon 8 Gen 3 • S-Pen • 200MP Kamera', "https://images.pexels.com/photos/404280/pexels-photo-404280.jpeg?auto=compress&cs=tinysrgb&w=800"),
            ("Smartfonlar", "Xiaomi", "ABZ-XM14U", "Xiaomi 14 Ultra 16/512GB Leica Edition", "Смартфон Xiaomi 14 Ultra Leica", "Xiaomi 14 Ultra 16/512GB", "شاومي 14 ألترا لايكا", 9490000, 10800000, False, 'Leica Summilux linza • 90W HyperCharge', "https://images.pexels.com/photos/1092644/pexels-photo-1092644.jpeg?auto=compress&cs=tinysrgb&w=800"),

            # NOUTBUKLAR
            ("Noutbuklar", "Apple", "ABZ-MBP14", "Apple MacBook Pro 14 M3 Pro 18/512GB Space Black", "Ноутбук Apple MacBook Pro 14 M3 Pro", "Apple MacBook Pro 14 M3 Pro", "ماك بوك برو 14 معالج M3 Pro", 21900000, 24200000, True, '14.2" Liquid Retina XDR • M3 Pro 11-Core', "https://images.pexels.com/photos/18105/pexels-photo.jpg?auto=compress&cs=tinysrgb&w=800"),
            ("Noutbuklar", "Apple", "ABZ-MBA13", "Apple MacBook Air 13 M2 8/256GB Midnight", "Ноутбук Apple MacBook Air 13 M2", "Apple MacBook Air 13 M2", "ماك بوك إير 13 معالج M2", 10450000, 11800000, True, '13.6" Liquid Retina • 18 soat batareya', "https://images.pexels.com/photos/303383/pexels-photo-303383.jpeg?auto=compress&cs=tinysrgb&w=800"),
            ("Noutbuklar", "ASUS", "ABZ-ROG16", "ASUS ROG Strix G16 i7-13650HX RTX 4060 16/512GB", "Игровой ноутбук ASUS ROG Strix G16", "ASUS ROG Strix G16 Gaming Laptop", "لابتوب ألعاب أسوس ROG Strix G16", 13850000, 15400000, True, '16" FHD+ 165Hz • RTX 4060 8GB • DDR5', "https://images.pexels.com/photos/2047905/pexels-photo-2047905.jpeg?auto=compress&cs=tinysrgb&w=800"),
            ("Noutbuklar", "Lenovo", "ABZ-LOQ15", "Lenovo LOQ 15 Ryzen 7 RTX 4050 16/512GB", "Ноутбук Lenovo LOQ 15 RTX 4050", "Lenovo LOQ 15 Gaming Laptop", "لابتوب لينوفو LOQ 15", 9650000, 10900000, False, '15.6" IPS 144Hz • Ryzen 7 • RTX 4050', "https://images.pexels.com/photos/7974/pexels-photo.jpg?auto=compress&cs=tinysrgb&w=800"),

            # SMART SOATLAR
            ("Smart soatlar", "Apple", "ABZ-AWU2", "Apple Watch Ultra 2 49mm Titanium Alpine Loop", "Смарт-часы Apple Watch Ultra 2", "Apple Watch Ultra 2 49mm Titanium", "ساعة أبل ألترا 2 تيتانيوم", 8890000, 9900000, True, 'Titan korpus • 36 soat quvvat • 100m suvga chidamli', "https://images.pexels.com/photos/437037/pexels-photo-437037.jpeg?auto=compress&cs=tinysrgb&w=800"),
            ("Smart soatlar", "Samsung", "ABZ-GW7", "Samsung Galaxy Watch 7 44mm Green", "Смарт-часы Samsung Galaxy Watch 7", "Samsung Galaxy Watch 7 44mm", "ساعة سامسونج جالاكسي واتش 7", 2950000, 3450000, False, 'Galaxy AI • BioActive sensor • Sapphire oyna', "https://images.pexels.com/photos/190819/pexels-photo-190819.jpeg?auto=compress&cs=tinysrgb&w=800"),

            # AUDIO VA QULOQCHINLAR
            ("Audio va Quloqchinlar", "Apple", "ABZ-APP2", "Apple AirPods Pro 2 USB-C MagSafe Original", "Наушники Apple AirPods Pro 2 USB-C", "Apple AirPods Pro 2 USB-C", "سماعات أبل إيربودز برو 2", 2290000, 2650000, True, 'H2 Chip • Faol shovqinni bostirish (ANC)', "https://images.pexels.com/photos/3780681/pexels-photo-3780681.jpeg?auto=compress&cs=tinysrgb&w=800"),
            ("Audio va Quloqchinlar", "Sony", "ABZ-XM5", "Sony WH-1000XM5 Wireless Noise Cancelling Gold", "Наушники Sony WH-1000XM5", "Sony WH-1000XM5 Wireless Headphones", "سماعات سوني WH-1000XM5", 3690000, 4300000, True, '30 soat batareya • Hi-Res Audio • 8 mikrofon', "https://images.pexels.com/photos/3394650/pexels-photo-3394650.jpeg?auto=compress&cs=tinysrgb&w=800"),

            # ZARYADLOVCHI VA POWERBANK
            ("Zaryadlovchi va PowerBank", "Anker", "ABZ-ANK24", "Anker Prime 20000mAh 200W Noutbuk va Telefon PowerBank", "PowerBank Anker Prime 200W 20000mAh", "Anker Prime 200W Laptop & Phone PowerBank", "بنك طاقة أنكر برايم 200 واط", 1450000, 1750000, True, 'MacBook va iPhone ni bir vaqtda tez zaryadlaydi', "https://images.pexels.com/photos/4526407/pexels-photo-4526407.jpeg?auto=compress&cs=tinysrgb&w=800"),
            ("Zaryadlovchi va PowerBank", "Apple", "ABZ-MGSF", "Apple MagSafe Charger 25W + 30W USB-C Adapter", "Зарядка Apple MagSafe 25W + Адаптер", "Apple MagSafe 25W Charger Bundle", "شاحن أبل ماج سيف الأصلي", 690000, 850000, False, 'Magnitli tez simsiz quvvatlash', "https://images.pexels.com/photos/4219862/pexels-photo-4219862.jpeg?auto=compress&cs=tinysrgb&w=800"),

            # CHEXOL VA HIMOYA OYNASI
            ("Chexol va Himoya oynasi", "Pitaka", "ABZ-PTK16", "Pitaka MagEZ Case 5 Aramid Fiber iPhone 16 Pro Max", "Чехол Pitaka MagEZ Aramid Fiber", "Pitaka MagEZ Aramid Fiber Case", "غطاء بيتاكا أراميد فايبر الفاخر", 590000, 740000, False, 'Ultra yupqa 0.88mm • MagSafe magnitli', "https://images.pexels.com/photos/1275929/pexels-photo-1275929.jpeg?auto=compress&cs=tinysrgb&w=800"),
            ("Chexol va Himoya oynasi", "Spigen", "ABZ-SPG16", "Spigen Glas.tR EZ Fit Privacy Himoya Oynasi iPhone 16 Pro", "Защитное стекло Spigen Glas.tR Privacy", "Spigen Glas.tR EZ Fit Privacy Screen Protector", "زجاج حماية Spigen الأصلي", 280000, 350000, False, '9H mustahkamlik • Anti-Spy maxfiylik qatlami', "https://images.pexels.com/photos/699122/pexels-photo-699122.jpeg?auto=compress&cs=tinysrgb&w=800"),

            # NOUTBUK AKSESSUARLARI
            ("Noutbuk aksessuarlari", "Logitech", "ABZ-MX3S", "Logitech MX Master 3S Wireless Bluetooth Sichqoncha", "Мышь Logitech MX Master 3S Wireless", "Logitech MX Master 3S Wireless Mouse", "ماوس لوجيتك MX Master 3S اللاسلكي", 1150000, 1390000, True, '8K DPI shisha yuzada ham ishlaydi • Shovqinsiz', "https://images.pexels.com/photos/2115256/pexels-photo-2115256.jpeg?auto=compress&cs=tinysrgb&w=800"),
            ("Noutbuk aksessuarlari", "Keychron", "ABZ-K2PRO", "Keychron K2 Pro QMK/VIA Wireless Mexanik Klaviatura", "Клавиатура Keychron K2 Pro Mechanical", "Keychron K2 Pro Wireless Mechanical Keyboard", "لوحة مفاتيح ميكانيكية Keychron K2 Pro", 1290000, 1550000, False, 'Mac va Windows uchun • RGB yoritish', "https://images.pexels.com/photos/1772123/pexels-photo-1772123.jpeg?auto=compress&cs=tinysrgb&w=800"),
            ("Noutbuk aksessuarlari", "Baseus", "ABZ-HUB8", "Baseus 8-in-1 USB-C Hub HDMI 4K 60Hz + 100W PD", "USB-C Хаб Baseus 8-в-1 HDMI 4K", "Baseus 8-in-1 USB-C Hub Adapter", "موزع منافذ Baseus 8 في 1", 420000, 540000, False, 'MacBook va Ultrabooklar uchun 8 ta port', "https://images.pexels.com/photos/3945659/pexels-photo-3945659.jpeg?auto=compress&cs=tinysrgb&w=800"),

            # PLANSHETLAR
            ("Planshetlar", "Apple", "ABZ-IPADP", "Apple iPad Pro 11 M4 256GB Space Black", "Планшет Apple iPad Pro 11 M4 256GB", "Apple iPad Pro 11 M4 256GB", "آيباد برو 11 معالج M4", 11490000, 12900000, True, 'Ultra Retina XDR Tandem OLED • Apple M4', "https://images.pexels.com/photos/1334597/pexels-photo-1334597.jpeg?auto=compress&cs=tinysrgb&w=800"),
            ("Planshetlar", "Samsung", "ABZ-TABS9", "Samsung Galaxy Tab S9 Ultra 12/256GB Graphite", "Планшет Samsung Galaxy Tab S9 Ultra", "Samsung Galaxy Tab S9 Ultra 256GB", "سامسونج جالاكسي تاب S9 ألترا", 10850000, 12100000, False, '14.6" Dynamic AMOLED 2X • S-Pen toʻplamda', "https://images.pexels.com/photos/1334597/pexels-photo-1334597.jpeg?auto=compress&cs=tinysrgb&w=800"),
        ]

        for cat_name, brand, sku, uz, ru, en, ar, price, old_p, feat, mat, img in items:
            cat = cat_objs[cat_name]
            slug = slugify(uz)
            product, _ = Product.objects.update_or_create(
                slug=slug,
                defaults={
                    "category": cat, "brand": brand, "sku_code": sku,
                    "name": uz, "name_ru": ru, "name_en": en, "name_ar": ar,
                    "description": f"{uz} — {mat}. Rasmiy 12 oylik kafolat, 0% nasiya va O'zbekiston bo'ylab 24 soat ichida tezkor yetkazib berish.",
                    "description_ru": f"{ru} — {mat}. Официальная гарантия 12 месяцев и быстрая доставка за 24 часа.",
                    "description_en": f"{en} — {mat}. Official 12-month warranty and 24-hour express delivery.",
                    "description_ar": f"{ar} — {mat}. ضمان رسمي لمدة 12 شهراً وتوصيل سريع خلال 24 ساعة.",
                    "material_info": mat,
                    "specs_json": {"Brend": brand, "Artikul": sku, "Parametrlar": mat, "Kafolat": "12 oy rasmiy"},
                    "base_price": price, "old_price": old_p, "image_url": img, "is_featured": feat,
                }
            )
            ProductVariant.objects.update_or_create(
                sku=f"{sku}-STD",
                defaults={"product": product, "color": "Desert Titanium", "color_hex": "#c2a378", "size": "256GB", "price": price, "stock": 20}
            )
        self.stdout.write(self.style.SUCCESS("8 ta ishlaydigan kategoriya va mahsulotlar yuklandi!"))
