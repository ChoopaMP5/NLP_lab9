'''
База даних будівельного супермаркету "БудМаркет".
Містить інформацію про магазин, відділи та товари.
Підтримує українську та англійську мови.
'''


# Загальна інформація про магазин
STORE_INFO = {
    'uk': {
        'name'   : 'БудМаркет',
        'address': 'вул. Будівельна, 1, м. Київ',
        'hours'  : 'Пн-Нд: 08:00 - 21:00',
        'phone'  : '+38 (044) 123-45-67',
        'area'   : '5 000 м², 1 поверх',
    },
    'en': {
        'name'   : 'BudMarket',
        'address': '1 Budivelna St, Kyiv',
        'hours'  : 'Mon-Sun: 08:00 - 21:00',
        'phone'  : '+38 (044) 123-45-67',
        'area'   : '5,000 m², 1 floor',
    }
}


# Відділи магазину
DEPARTMENTS = {
    'building_materials': {
        'uk': {'name': 'Будівельні матеріали', 'zone': 'Зона А', 'shelves': 'стелажі 1-10'},
        'en': {'name': 'Building Materials', 'zone': 'Zone A', 'shelves': 'shelves 1-10'},
        'keywords_uk': ['цегла', 'блок', 'бетон', 'цемент', 'пісок', 'щебінь',
                        'газоблок', 'піноблок', 'будматеріал', 'будівельний матеріал'],
        'keywords_en': ['brick', 'block', 'concrete', 'cement', 'sand', 'gravel',
                        'aerated concrete', 'building material'],
    },
    'tools': {
        'uk': {'name': 'Інструменти', 'zone': 'Зона Б', 'shelves': 'стелажі 11-22'},
        'en': {'name': 'Tools', 'zone': 'Zone B', 'shelves': 'shelves 11-22'},
        'keywords_uk': ['інструмент', 'дриль', 'перфоратор', 'шуруповерт',
                        'молоток', 'пила', 'болгарка', 'лобзик', 'ключ'],
        'keywords_en': ['tool', 'drill', 'hammer drill', 'screwdriver',
                        'hammer', 'saw', 'grinder', 'jigsaw', 'wrench'],
    },
    'electrical': {
        'uk': {'name': 'Електрика', 'zone': 'Зона В', 'shelves': 'стелажі 23-32'},
        'en': {'name': 'Electrical', 'zone': 'Zone C', 'shelves': 'shelves 23-32'},
        'keywords_uk': ['кабель', 'провід', 'розетка', 'вимикач', 'щиток',
                        'автомат', 'лампа', 'електрика', 'освітлення', 'прожектор'],
        'keywords_en': ['cable', 'wire', 'outlet', 'socket', 'switch',
                        'panel', 'lamp', 'lighting', 'electrical', 'bulb'],
    },
    'plumbing': {
        'uk': {'name': 'Сантехніка', 'zone': 'Зона Г', 'shelves': 'стелажі 33-44'},
        'en': {'name': 'Plumbing', 'zone': 'Zone D', 'shelves': 'shelves 33-44'},
        'keywords_uk': ['труба', 'кран', 'змішувач', 'унітаз', 'раковина',
                        'ванна', 'душ', 'фітинг', 'сантехніка', 'радіатор'],
        'keywords_en': ['pipe', 'faucet', 'tap', 'mixer', 'toilet',
                        'sink', 'bath', 'shower', 'fitting', 'plumbing', 'radiator'],
    },
    'flooring': {
        'uk': {'name': 'Підлогові покриття', 'zone': 'Зона Д', 'shelves': 'стелажі 45-54'},
        'en': {'name': 'Flooring', 'zone': 'Zone E', 'shelves': 'shelves 45-54'},
        'keywords_uk': ['плитка', 'ламінат', 'паркет', 'лінолеум', 'підлога', 'покриття', 'килим'],
        'keywords_en': ['tile', 'laminate', 'parquet', 'linoleum', 'floor', 'flooring', 'carpet'],
    },
    'doors_windows': {
        'uk': {'name': 'Двері та вікна', 'zone': 'Зона Е', 'shelves': 'стелажі 55-62'},
        'en': {'name': 'Doors & Windows', 'zone': 'Zone F', 'shelves': 'shelves 55-62'},
        'keywords_uk': ['двері', 'вікно', 'рама', 'ручка', 'петля', 'замок', 'вхідні'],
        'keywords_en': ['door', 'window', 'frame', 'handle', 'hinge', 'lock', 'entry door'],
    },
    'paint': {
        'uk': {'name': 'Фарби та оздоблення', 'zone': 'Зона Ж', 'shelves': 'стелажі 63-72'},
        'en': {'name': 'Paint & Finishing', 'zone': 'Zone G', 'shelves': 'shelves 63-72'},
        'keywords_uk': ['фарба', 'шпаклівка', 'штукатурка', 'грунтівка',
                        'лак', 'шпалери', 'клей', 'оздоблення', 'колер'],
        'keywords_en': ['paint', 'putty', 'plaster', 'primer',
                        'varnish', 'wallpaper', 'glue', 'finishing', 'stain'],
    },
    'garden': {
        'uk': {'name': 'Садовий центр', 'zone': 'Зона З', 'shelves': 'стелажі 73-80'},
        'en': {'name': 'Garden Center', 'zone': 'Zone H', 'shelves': 'shelves 73-80'},
        'keywords_uk': ['сад', 'грунт', 'добриво', 'лопата', 'шланг',
                        'газон', 'рослина', 'горщик', 'садовий'],
        'keywords_en': ['garden', 'soil', 'fertilizer', 'shovel',
                        'hose', 'lawn', 'plant', 'pot'],
    },
}


# Товари магазину
PRODUCTS = {
    'uk': [
        # Будівельні матеріали
        {'name': 'Цегла червона М150',
         'dept': 'building_materials', 'price': '8.50 грн/шт',
         'desc': 'Будівельна цегла для зведення стін та перегородок'},
        {'name': 'Газоблок Ytong D400 (600×250×200 мм)',
         'dept': 'building_materials', 'price': '45 грн/шт',
         'desc': 'Легкий газобетонний блок для будівництва стін'},
        {'name': 'Цемент ПЦ М400 (50 кг)',
         'dept': 'building_materials', 'price': '185 грн/мішок',
         'desc': 'Портландцемент для бетонних та мурувальних робіт'},
        {'name': 'Щебінь гранітний 20-40 мм (50 кг)',
         'dept': 'building_materials', 'price': '95 грн/мішок',
         'desc': 'Щебінь для приготування бетонних сумішей'},

        # Інструменти
        {'name': 'Перфоратор Bosch GBH 2-28 F',
         'dept': 'tools', 'price': '4 200 грн',
         'desc': 'Потужний перфоратор 880 Вт для свердління бетону, цегли та каменю'},
        {'name': 'Шуруповерт Makita DF333D',
         'dept': 'tools', 'price': '2 850 грн',
         'desc': 'Акумуляторний шуруповерт 12В, у комплекті 2 акумулятори'},
        {'name': 'Болгарка DeWalt DWE4120',
         'dept': 'tools', 'price': '3 100 грн',
         'desc': 'Кутова шліфмашина 900 Вт, диск 125 мм'},
        {'name': 'Дриль ударна Bosch PSB 13',
         'dept': 'tools', 'price': '1 650 грн',
         'desc': 'Ударна дриль 600 Вт для свердління у дереві, металі та бетоні'},

        # Електрика
        {'name': 'Кабель ВВГнг 3×2.5 (100 м)',
         'dept': 'electrical', 'price': '1 850 грн/бухта',
         'desc': 'Мідний силовий кабель для прихованої електропроводки'},
        {'name': 'Розетка подвійна Legrand Valena',
         'dept': 'electrical', 'price': '125 грн',
         'desc': 'Подвійна розетка із заземленням, колір білий'},
        {'name': 'LED-лампа Philips 12 Вт E27',
         'dept': 'electrical', 'price': '75 грн',
         'desc': 'Енергоощадна LED-лампа, теплий білий колір 3000 К'},
        {'name': 'Щиток електричний ABB 12 місць',
         'dept': 'electrical', 'price': '485 грн',
         'desc': 'Вбудований щиток під 12 автоматичних вимикачів'},

        # Сантехніка
        {'name': 'Труба ПВХ каналізаційна 110 мм (2 м)',
         'dept': 'plumbing', 'price': '185 грн',
         'desc': 'Сіра каналізаційна труба для внутрішньої каналізації'},
        {'name': 'Змішувач для ванни Grohe Eurostyle',
         'dept': 'plumbing', 'price': '3 200 грн',
         'desc': 'Двоважільний змішувач для ванни та душу'},
        {'name': 'Унітаз підвісний Cersanit Crea',
         'dept': 'plumbing', 'price': '8 500 грн',
         'desc': 'Підвісний унітаз компактної rimless форми'},
        {'name': 'Кран кульовий 1/2" Valtec',
         'dept': 'plumbing', 'price': '85 грн',
         'desc': 'Прямий кульовий кран для водопровідних труб'},

        # Підлогові покриття
        {'name': 'Плитка керамічна Opoczno 30×60 (упак.)',
         'dept': 'flooring', 'price': '420 грн/упак.',
         'desc': 'Керамічна плитка для підлоги та стін, 1.44 м² в упак.'},
        {'name': 'Ламінат Quick-Step Impressive 8 мм',
         'dept': 'flooring', 'price': '680 грн/упак.',
         'desc': '32 клас, 1.84 м² в упак., стійкий до подряпин'},
        {'name': 'Паркетна дошка Barlinek Дуб 14 мм',
         'dept': 'flooring', 'price': '1 250 грн/упак.',
         'desc': 'Натуральна паркетна дошка з дуба, 2.07 м² в упак.'},

        # Двері та вікна
        {'name': 'Двері вхідні сталеві Булат Стандарт',
         'dept': 'doors_windows', 'price': '12 500 грн',
         'desc': 'Металеві вхідні двері з утепленням та замком Abloy'},
        {'name': 'Вікно металопластикове Rehau 1200×1400',
         'dept': 'doors_windows', 'price': '9 800 грн',
         'desc': 'Двокамерний склопакет із фурнітурою Roto'},
        {'name': 'Двері міжкімнатні ПВХ Леодор Прима',
         'dept': 'doors_windows', 'price': '4 200 грн',
         'desc': 'Ламіновані міжкімнатні двері з коробкою та лиштвою'},

        # Фарби та оздоблення
        {'name': "Фарба інтер'єрна Dulux EasyCare 10 л",
         'dept': 'paint', 'price': '650 грн',
         'desc': 'Акрилова миюча фарба для стін та стелі, колір білий'},
        {'name': 'Шпаклівка фінішна Knauf Ротбанд 25 кг',
         'dept': 'paint', 'price': '280 грн',
         'desc': 'Гіпсова шпаклівка для фінішного вирівнювання стін'},
        {'name': 'Грунтівка Ceresit CT 17 глибокого проникнення 10 л',
         'dept': 'paint', 'price': '195 грн',
         'desc': 'Грунтівка для пористих і сильновбирних поверхонь'},
        {'name': 'Шпалери вінілові на флізеліні (рулон)',
         'dept': 'paint', 'price': '320 грн/рул.',
         'desc': 'Вінілові шпалери 1.06×10 м, різні кольори та фактури'},

        # Садовий центр
        {'name': 'Шланг поливальний армований 1/2" 50 м',
         'dept': 'garden', 'price': '485 грн',
         'desc': 'Тришаровий армований шланг для поливання саду'},
        {'name': 'Лопата штикова господарська',
         'dept': 'garden', 'price': '185 грн',
         'desc': 'Штикова лопата з металевим черешком'},
        {'name': 'Грунт універсальний 50 л',
         'dept': 'garden', 'price': '145 грн',
         'desc': 'Торф\'яний грунт для рослин у горщиках та відкритому грунті'},
    ],

    'en': [
        # Building Materials
        {'name': 'Red Brick M150',
         'dept': 'building_materials', 'price': '8.50 UAH/pc',
         'desc': 'Building brick for wall and partition construction'},
        {'name': 'Ytong D400 Aerated Block (600×250×200 mm)',
         'dept': 'building_materials', 'price': '45 UAH/pc',
         'desc': 'Lightweight aerated concrete block for wall building'},
        {'name': 'Portland Cement M400 (50 kg)',
         'dept': 'building_materials', 'price': '185 UAH/bag',
         'desc': 'Portland cement for concrete and masonry work'},
        {'name': 'Granite Gravel 20-40 mm (50 kg)',
         'dept': 'building_materials', 'price': '95 UAH/bag',
         'desc': 'Granite gravel for preparing concrete mixes'},

        # Tools
        {'name': 'Bosch GBH 2-28 F Rotary Hammer',
         'dept': 'tools', 'price': '4,200 UAH',
         'desc': '880W rotary hammer for drilling concrete, brick and stone'},
        {'name': 'Makita DF333D Cordless Screwdriver',
         'dept': 'tools', 'price': '2,850 UAH',
         'desc': '12V cordless screwdriver/drill, 2 batteries included'},
        {'name': 'DeWalt DWE4120 Angle Grinder',
         'dept': 'tools', 'price': '3,100 UAH',
         'desc': '900W angle grinder, 125 mm disc'},
        {'name': 'Bosch PSB 13 Impact Drill',
         'dept': 'tools', 'price': '1,650 UAH',
         'desc': '600W impact drill for wood, metal and concrete'},

        # Electrical
        {'name': 'VVGng Power Cable 3×2.5 (100 m)',
         'dept': 'electrical', 'price': '1,850 UAH/roll',
         'desc': 'Copper power cable for concealed electrical wiring'},
        {'name': 'Legrand Valena Double Outlet',
         'dept': 'electrical', 'price': '125 UAH',
         'desc': 'Double outlet with grounding, white'},
        {'name': 'Philips LED Bulb 12W E27',
         'dept': 'electrical', 'price': '75 UAH',
         'desc': 'Energy-saving LED bulb, warm white 3000K'},
        {'name': 'ABB 12-Module Electrical Panel',
         'dept': 'electrical', 'price': '485 UAH',
         'desc': 'Recessed panel for 12 circuit breakers'},

        # Plumbing
        {'name': 'PVC Sewer Pipe 110 mm (2 m)',
         'dept': 'plumbing', 'price': '185 UAH',
         'desc': 'Grey sewer pipe for indoor drainage'},
        {'name': 'Grohe Eurostyle Bath Mixer',
         'dept': 'plumbing', 'price': '3,200 UAH',
         'desc': 'Two-handle mixer for bath and shower'},
        {'name': 'Cersanit Crea Wall-Hung Toilet',
         'dept': 'plumbing', 'price': '8,500 UAH',
         'desc': 'Compact rimless wall-hung toilet'},
        {'name': 'Valtec 1/2" Ball Valve',
         'dept': 'plumbing', 'price': '85 UAH',
         'desc': 'Straight ball valve for water supply pipes'},

        # Flooring
        {'name': 'Opoczno Ceramic Tile 30×60 (pack)',
         'dept': 'flooring', 'price': '420 UAH/pack',
         'desc': 'Ceramic tiles for floor and walls, 1.44 m² per pack'},
        {'name': 'Quick-Step Impressive Laminate 8 mm',
         'dept': 'flooring', 'price': '680 UAH/pack',
         'desc': 'Class 32 laminate, 1.84 m² per pack, scratch-resistant'},
        {'name': 'Barlinek Oak Parquet Board 14 mm',
         'dept': 'flooring', 'price': '1,250 UAH/pack',
         'desc': 'Natural oak parquet board, 2.07 m² per pack'},

        # Doors & Windows
        {'name': 'Bulat Standard Steel Entry Door',
         'dept': 'doors_windows', 'price': '12,500 UAH',
         'desc': 'Insulated metal entry door with Abloy lock'},
        {'name': 'Rehau Plastic Window 1200×1400',
         'dept': 'doors_windows', 'price': '9,800 UAH',
         'desc': 'Double-glazed unit with Roto hardware'},
        {'name': 'Leodor Prima PVC Interior Door',
         'dept': 'doors_windows', 'price': '4,200 UAH',
         'desc': 'Laminated interior door with frame and casing'},

        # Paint & Finishing
        {'name': 'Dulux EasyCare Interior Paint 10L (white)',
         'dept': 'paint', 'price': '650 UAH',
         'desc': 'Washable acrylic paint for walls and ceilings'},
        {'name': 'Knauf Rotband Finish Putty 25 kg',
         'dept': 'paint', 'price': '280 UAH',
         'desc': 'Gypsum putty for fine wall leveling'},
        {'name': 'Ceresit CT 17 Deep Penetration Primer 10L',
         'dept': 'paint', 'price': '195 UAH',
         'desc': 'Primer for porous and highly absorbent surfaces'},
        {'name': 'Vinyl Non-Woven Wallpaper (roll)',
         'dept': 'paint', 'price': '320 UAH/roll',
         'desc': 'Vinyl wallpaper 1.06×10 m, various colors and textures'},

        # Garden Center
        {'name': 'Reinforced Garden Hose 1/2" 50 m',
         'dept': 'garden', 'price': '485 UAH',
         'desc': 'Three-layer reinforced hose for garden watering'},
        {'name': 'Steel Spade Shovel',
         'dept': 'garden', 'price': '185 UAH',
         'desc': 'Spade shovel with metal handle'},
        {'name': 'Universal Potting Soil 50L',
         'dept': 'garden', 'price': '145 UAH',
         'desc': 'Peat soil for potted plants and open-ground gardening'},
    ]
}