"""
Smart Inventory Management System — Database Seed Script
Populates MySQL database with realistic random Indian business data.
"""

import os
import random
from datetime import datetime, timedelta
from pathlib import Path
import mysql.connector
from dotenv import load_dotenv

# Set random seed for reproducibility
random.seed(42)

# Load environment variables
ENV_PATH = Path(__file__).resolve().parent / ".env"
load_dotenv(dotenv_path=ENV_PATH)

DB_HOST = os.getenv("DB_HOST", "localhost")
DB_USER = os.getenv("DB_USER", "root")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")
DB_NAME = os.getenv("DB_NAME", "smart_inventory")
DB_PORT = int(os.getenv("DB_PORT", "3306"))

SCHEMA_PATH = Path(__file__).resolve().parent / "database" / "schema.sql"

# -----------------------------------------------------------------------------
# Seed Data Definitions
# -----------------------------------------------------------------------------

SUPPLIERS_DATA = [
    {
        "supplier_name": "Tata Electronics Pvt Ltd",
        "phone": "+91 98201 12345",
        "email": "contact@tataelectronics.co.in",
        "address": "Plot 42, MIDC Industrial Area, Andheri East, Mumbai, Maharashtra 400093",
    },
    {
        "supplier_name": "Reliance Retail Wholesale Ltd",
        "phone": "+91 98450 67890",
        "email": "orders@reliancesupplies.in",
        "address": "3rd Floor, Maker Chambers IV, Nariman Point, Mumbai, Maharashtra 400021",
    },
    {
        "supplier_name": "Flipkart Wholesale India",
        "phone": "+91 80 4123 4567",
        "email": "b2b@flipkartwholesale.com",
        "address": "Alyssa & Begonia, Embassy Tech Village, Outer Ring Road, Bengaluru, Karnataka 560103",
    },
    {
        "supplier_name": "Mahindra Industrial Parts Ltd",
        "phone": "+91 98220 54321",
        "email": "sales@mahindraparts.com",
        "address": "Gateway Building, Apollo Bunder, Colaba, Mumbai, Maharashtra 400001",
    },
    {
        "supplier_name": "Larsen & Toubro Electricals",
        "phone": "+91 22 6752 5656",
        "email": "supply@lntelectricals.com",
        "address": "L&T House, Ballard Estate, Fort, Mumbai, Maharashtra 400001",
    },
    {
        "supplier_name": "Godrej Enterprise Logistics",
        "phone": "+91 98190 87654",
        "email": "support@godrejlogistics.com",
        "address": "Pirojshanagar, Eastern Express Highway, Vikhroli East, Mumbai, Maharashtra 400079",
    },
    {
        "supplier_name": "Aditya Birla Fashion & Retail",
        "phone": "+91 98330 11223",
        "email": "sales@adityabirlaretail.in",
        "address": "A-4, Aditya Birla Centre, S.K. Ahire Marg, Worli, Mumbai, Maharashtra 400030",
    },
    {
        "supplier_name": "Raymond Apparel Logistics",
        "phone": "+91 22 4036 7000",
        "email": "trade@raymondapparel.com",
        "address": "New Hind Mills Compound, N.M. Joshi Marg, Lower Parel, Mumbai, Maharashtra 400013",
    },
    {
        "supplier_name": "ITC Distribution Network",
        "phone": "+91 33 2288 9371",
        "email": "dist@itcwholesale.co.in",
        "address": "Virginia House, 37 J.L. Nehru Road, Park Street, Kolkata, West Bengal 700071",
    },
    {
        "supplier_name": "Hindustan Unilever Wholesale",
        "phone": "+91 22 3983 0000",
        "email": "b2b@hulsupplies.com",
        "address": "B.D. Sawant Marg, Chakala, Andheri East, Mumbai, Maharashtra 400099",
    },
    {
        "supplier_name": "Dabur India Supply Hub",
        "phone": "+91 11 2325 3488",
        "email": "info@daburhub.com",
        "address": "8/3, Asaf Ali Road, Daryaganj, New Delhi, Delhi 110002",
    },
    {
        "supplier_name": "Havells India Components",
        "phone": "+91 120 4771 000",
        "email": "b2b@havellsparts.com",
        "address": "904, Surya Kiran Building, K.G. Marg, Connaught Place, New Delhi, Delhi 110001",
    },
    {
        "supplier_name": "Wipro Consumer Care B2B",
        "phone": "+91 80 2844 0011",
        "email": "sales@wiprob2b.com",
        "address": "Doddakannelli, Sarjapur Road, Kaikondrahalli, Bengaluru, Karnataka 560035",
    },
    {
        "supplier_name": "Nilkamal Furniture Depots",
        "phone": "+91 22 2582 8282",
        "email": "orders@nilkamaldepots.com",
        "address": "Survey No. 348/1, Mumbai-Nashik Highway, Bhiwandi, Maharashtra 421302",
    },
    {
        "supplier_name": "Asian Paints Supply Network",
        "phone": "+91 22 6218 1000",
        "email": "dealer@asianpaintsnetwork.com",
        "address": "6A, Shantinagar, Santacruz East, Mumbai, Maharashtra 400055",
    },
    {
        "supplier_name": "Bajaj Consumer Care Ltd",
        "phone": "+91 294 2490 280",
        "email": "care@bajajconsumer.com",
        "address": "Old Station Road, Sevashram Chauraha, Udaipur, Rajasthan 313001",
    },
    {
        "supplier_name": "Nivia Sports Goods Pvt Ltd",
        "phone": "+91 181 225 3521",
        "email": "info@niviasports.com",
        "address": "1, Leather Complex, Kapurthala Road, Jalandhar, Punjab 144021",
    },
    {
        "supplier_name": "Cosco India Sports Ltd",
        "phone": "+91 11 2384 3000",
        "email": "sales@coscoindia.com",
        "address": "2/8, Roop Nagar, Kamla Nagar, Delhi, Delhi 110007",
    },
    {
        "supplier_name": "Classmate Paper Products",
        "phone": "+91 44 2841 8555",
        "email": "support@classmatesupplies.in",
        "address": "ITC Centre, 760 Anna Salai, Thousand Lights, Chennai, Tamil Nadu 600002",
    },
    {
        "supplier_name": "Penguin Random House India",
        "phone": "+91 124 478 5600",
        "email": "dist@penguinbooks.in",
        "address": "7th Floor, Infinity Tower C, DLF Cyber City, Gurugram, Haryana 122002",
    },
    {
        "supplier_name": "Rupa Garments Wholesale",
        "phone": "+91 33 4057 3100",
        "email": "wholesale@rupagarments.com",
        "address": "1, Ho Chi Minh Sarani, Metro Tower, 8th Floor, Kolkata, West Bengal 700071",
    },
    {
        "supplier_name": "Haldiram Snacks Distribution",
        "phone": "+91 712 268 1111",
        "email": "dispatch@haldiramfoods.com",
        "address": "Plot No. 145/146, Old Pardi Naka, Bhandara Road, Nagpur, Maharashtra 440035",
    },
    {
        "supplier_name": "Voltas Commercial Equipment",
        "phone": "+91 22 6665 6666",
        "email": "b2b@voltassolutions.com",
        "address": "Voltas House A, Dr. Babasaheb Ambedkar Road, Chinchpokli, Mumbai, Maharashtra 400033",
    },
    {
        "supplier_name": "Decathlon Sports Wholesale",
        "phone": "+91 80 6799 5000",
        "email": "b2b@decathlonwholesale.in",
        "address": "Survey No. 78/10, Chikkakannalli, Carmelaram Post, Bengaluru, Karnataka 560035",
    },
    {
        "supplier_name": "Nykaa Logistics Hub",
        "phone": "+91 11 4100 8900",
        "email": "supply@nykaalogistics.com",
        "address": "104, Vasant Square Mall, Pocket V, Sector B, Vasant Kunj, New Delhi, Delhi 110070",
    },
    {
        "supplier_name": "Jaquar Sanitary & Fittings",
        "phone": "+91 124 460 1000",
        "email": "sales@jaquarfittings.com",
        "address": "Plot No. 3, IMT Manesar, Sector 11, Gurugram, Haryana 122050",
    },
    {
        "supplier_name": "Borosil Glassworks Distribution",
        "phone": "+91 22 6740 6300",
        "email": "dist@borosilsupplies.com",
        "address": "1101, Crescenzo, G-Block, Bandra Kurla Complex, Mumbai, Maharashtra 400051",
    },
    {
        "supplier_name": "Sleepwell Mattresses Ltd",
        "phone": "+91 120 451 2200",
        "email": "orders@sleepwellcorp.com",
        "address": "C-8 to 11, Sector 3, Gautam Budh Nagar, Noida, Uttar Pradesh 201301",
    },
    {
        "supplier_name": "HarperCollins Publishers India",
        "phone": "+91 120 404 4800",
        "email": "trade@harpercollins.co.in",
        "address": "Building No. 10, Tower A, 4th Floor, DLF Cyber City, Gurugram, Haryana 122002",
    },
    {
        "supplier_name": "Camlin Kokuyo Stationery Hub",
        "phone": "+91 22 6655 7000",
        "email": "stationery@camlinhub.com",
        "address": "48/2, Hilton House, Central Road, MIDC, Andheri East, Mumbai, Maharashtra 400093",
    },
]

# 100 products (10 per category) with supplier indices (0-29) and realistic purchase prices in INR
PRODUCTS_RAW = [
    # Electronics (10)
    ("Samsung 24-inch FHD IPS Monitor", "Electronics", 0, 8500.00),
    ("boAt Bassheads 225 In-Ear Earphones", "Electronics", 0, 399.00),
    ("Logitech MK270 Wireless Keyboard & Mouse Combo", "Electronics", 0, 1350.00),
    ("TP-Link Archer C6 AC1200 Gigabit Wi-Fi Router", "Electronics", 0, 2199.00),
    ("SanDisk Ultra 128GB MicroSD Card", "Electronics", 2, 699.00),
    ("Sony WH-CH520 Wireless Bluetooth Headphones", "Electronics", 0, 3490.00),
    ("Syska Power Pro 200 20000mAh Power Bank", "Electronics", 11, 1199.00),
    ("Havells 4-Socket Surge Protector Extension Board", "Electronics", 11, 520.00),
    ("Zebronics FHD Webcam with Stereo Mic", "Electronics", 22, 980.00),
    ("Acer 21.5-inch Full HD LED Monitor", "Electronics", 22, 6200.00),

    # Clothing (10)
    ("Raymond Men Slim Fit Formal Cotton Shirt", "Clothing", 7, 1050.00),
    ("Levi's 511 Slim Fit Mid Rise Denim Jeans", "Clothing", 6, 1799.00),
    ("Allen Solly Women Solid Regular Casual Top", "Clothing", 6, 650.00),
    ("Van Heusen Men Flat-Front Formal Trousers", "Clothing", 6, 1299.00),
    ("Biba Women Printed Straight Cotton Kurta", "Clothing", 6, 899.00),
    ("Jockey Men Cotton Round Neck T-Shirt Pack of 3", "Clothing", 20, 749.00),
    ("Rupa Frontline Men Pure Cotton Vests Pack of 5", "Clothing", 20, 480.00),
    ("FabIndia Men Pure Linen Short Kurta", "Clothing", 7, 1499.00),
    ("Puma Men Regular Fit Training Track Pants", "Clothing", 6, 1150.00),
    ("W for Woman Festive Embroidered Straight Palazzo", "Clothing", 20, 950.00),

    # Food & Beverages (10)
    ("Tata Tea Gold Premium Black Tea 1kg", "Food & Beverages", 8, 440.00),
    ("Haldiram's Nagpur Bhujia Sev 1kg", "Food & Beverages", 21, 230.00),
    ("Nescafe Classic Instant Coffee Jar 200g", "Food & Beverages", 1, 410.00),
    ("Fortune Sunlite Refined Sunflower Cooking Oil 5L", "Food & Beverages", 1, 680.00),
    ("India Gate Super Basmati Rice 5kg", "Food & Beverages", 1, 550.00),
    ("Dabur 100% Pure Honey Squeezy Pack 1kg", "Food & Beverages", 10, 395.00),
    ("Kellogg's Corn Flakes Original Family Cereal 1.2kg", "Food & Beverages", 1, 360.00),
    ("Amul Pure Ghee 1L Tin", "Food & Beverages", 8, 560.00),
    ("Britannia Good Day Cashew Cookies Pack of 6", "Food & Beverages", 8, 120.00),
    ("Real Fruit Power Mixed Fruit Juice 1L Pack of 4", "Food & Beverages", 10, 399.00),

    # Office Supplies (10)
    ("Classmate Spiral Notebook A4 Single Ruled Pack of 6", "Office Supplies", 18, 290.00),
    ("JK Copier Paper A4 Size 75 GSM 500 Sheets Ream", "Office Supplies", 18, 275.00),
    ("Camlin Kokuyo Whiteboard Markers Assorted Pack of 10", "Office Supplies", 29, 199.00),
    ("Kangaro Heavy Duty Manual Stapler HD-45", "Office Supplies", 12, 185.00),
    ("Cello Butterflow Classic Blue Ballpoint Pens Box of 20", "Office Supplies", 29, 170.00),
    ("3M Post-it Sticky Notes Neon Pack of 5 Pads", "Office Supplies", 12, 220.00),
    ("Solo Lever Arch Box File Folder Heavy Duty Pack of 5", "Office Supplies", 18, 450.00),
    ("Casio FX-991CW ClassWiz Scientific Calculator", "Office Supplies", 12, 1295.00),
    ("Scotch Heavy Duty Transparent Packaging Tape Pack of 6", "Office Supplies", 29, 340.00),
    ("Bambalio Cross-Cut Heavy Duty Office Paper Shredder", "Office Supplies", 12, 4650.00),

    # Hardware (10)
    ("Bosch Professional GSB 500W Impact Drill Machine Kit", "Hardware", 3, 3350.00),
    ("Stanley 42-Piece Hand Tool Kit with Storage Case", "Hardware", 3, 1899.00),
    ("Asian Paints Berger Exterior Wall Emulsion 10L", "Hardware", 14, 2950.00),
    ("Jaquar Chrome Plated Quarter Turn Brass Pillar Tap", "Hardware", 25, 1190.00),
    ("Havells 2.5 Sq mm Copper FR Single Core Wire 90m", "Hardware", 4, 2150.00),
    ("Taparia 12-inch Heavy Duty Adjustable Spanner", "Hardware", 3, 395.00),
    ("Godrej Nav-Tal 7 Brass Padlock with 3 Keys Pack of 2", "Hardware", 5, 799.00),
    ("Black & Decker 3.6V Cordless Rechargeable Screwdriver", "Hardware", 3, 1499.00),
    ("L&T 32A Double Pole C-Curve Miniature Circuit Breaker", "Hardware", 4, 340.00),
    ("Freemans Pro 5 Meter Heavy Duty Steel Measuring Tape", "Hardware", 4, 155.00),

    # Furniture (10)
    ("Nilkamal High Back Ergonomic Mesh Office Chair", "Furniture", 13, 6700.00),
    ("Godrej Interio Heavy Gauge Steel 4-Shelf Storage Almirah", "Furniture", 5, 14800.00),
    ("Sleepwell Orthopedic Memory Foam King Size Mattress", "Furniture", 27, 18900.00),
    ("Greenpanel Engineered Wood Computer Work Desk", "Furniture", 13, 4350.00),
    ("Nilkamal Plastic Heavy Duty Arm Stackable Chairs Set of 4", "Furniture", 13, 2499.00),
    ("Wakefit Engineered Wood 3-Door Wardrobe with Mirror", "Furniture", 5, 12200.00),
    ("Urban Ladder Solid Sheesham Wood Center Coffee Table", "Furniture", 5, 5600.00),
    ("Nilkamal 4-Tier Heavy Plastic Storage Cabinet", "Furniture", 13, 1950.00),
    ("Godrej Interio 2-Drawer Metal Filing Cabinet with Lock", "Furniture", 5, 9200.00),
    ("Spacewood 4-Seater Folding Space Saver Dining Table", "Furniture", 27, 7400.00),

    # Sports (10)
    ("Nivia Storm Football Match Grade Size 5", "Sports", 16, 460.00),
    ("Cosco Light Cricket Tennis Ball Heavy Duty Pack of 12", "Sports", 17, 699.00),
    ("Yonex Muscle Power 29 Light Graphite Badminton Racket", "Sports", 23, 2150.00),
    ("Decathlon Domyos PVC Hex Dumbbell Set 5kg Pair", "Sports", 23, 990.00),
    ("Strauss Anti-Skid Yoga Mat 6mm with Carrying Strap", "Sports", 23, 540.00),
    ("Cosco Super Volleyball Match Grade Size 4", "Sports", 17, 599.00),
    ("SG Savage English Willow Cricket Bat Full Size", "Sports", 16, 4950.00),
    ("Yonex Mavis 350 Nylon Shuttlecock Yellow Tube of 6", "Sports", 23, 780.00),
    ("Nivia Pro Skipping Jump Rope with Ball Bearings", "Sports", 16, 195.00),
    ("Boldfit Resistance Exercise Bands Set of 5", "Sports", 17, 499.00),

    # Beauty (10)
    ("L'Oreal Paris Total Repair 5 Restoring Shampoo 1L", "Beauty", 9, 599.00),
    ("Nivea Soft Light Moisturizing Face & Body Cream 300ml", "Beauty", 9, 299.00),
    ("Himalaya Purifying Neem Face Wash Gentle Care 400ml", "Beauty", 24, 275.00),
    ("Dabur Vatika Ayurvedic Enriched Coconut Hair Oil 450ml", "Beauty", 10, 199.00),
    ("Lakme Absolute Matte Melt Liquid Lip Color Red", "Beauty", 9, 430.00),
    ("Maybelline New York Colossal Waterproof Volume Mascara", "Beauty", 24, 320.00),
    ("Bombay Shaving Company 6-in-1 Grooming Shaving Kit", "Beauty", 24, 1150.00),
    ("Biotique Bio Dandelion Ageless Lightening Serum 190ml", "Beauty", 10, 490.00),
    ("Mamaearth Onion Hair Fall Control Oil with Redensyl 200ml", "Beauty", 24, 350.00),
    ("Neutrogena Ultra Sheer Dry-Touch Sunscreen SPF 50+ 80ml", "Beauty", 15, 510.00),

    # Books (10)
    ("Atomic Habits by James Clear Hardcover Edition", "Books", 19, 460.00),
    ("The Psychology of Money by Morgan Housel Paperback", "Books", 19, 290.00),
    ("Ikigai The Japanese Secret to a Long and Happy Life", "Books", 19, 330.00),
    ("Sapiens A Brief History of Humankind by Yuval Noah Harari", "Books", 19, 410.00),
    ("Rich Dad Poor Dad by Robert T. Kiyosaki", "Books", 28, 275.00),
    ("Quantitative Aptitude for Competitive Exams by R.S. Aggarwal", "Books", 2, 560.00),
    ("Word Power Made Easy by Norman Lewis", "Books", 28, 145.00),
    ("Think and Grow Rich by Napoleon Hill", "Books", 28, 165.00),
    ("The Alchemist by Paulo Coelho Paperback Edition", "Books", 19, 225.00),
    ("Indian Polity for Civil Services Exams by M. Laxmikanth", "Books", 2, 640.00),

    # Home & Kitchen (10)
    ("Prestige Iris 750W Mixer Grinder with 3 Stainless Jars", "Home & Kitchen", 26, 2699.00),
    ("Pigeon by Stovekraft Cruise 1800W Induction Cooktop", "Home & Kitchen", 26, 1499.00),
    ("Hawkins Contura Hard Anodized Aluminum Pressure Cooker 3L", "Home & Kitchen", 26, 1399.00),
    ("Borosil Prima 10L Oven Toaster Griller OTG", "Home & Kitchen", 26, 2999.00),
    ("Milton Thermosteel Flip Lid Insulated Flask 1000ml", "Home & Kitchen", 26, 699.00),
    ("Philips Daily Collection Hand Blender 250W Single Speed", "Home & Kitchen", 5, 1150.00),
    ("Cello Opalware Dazzle Tropical Dinner Set 18 Pieces", "Home & Kitchen", 26, 1299.00),
    ("Wonderchef Nutri-Blend 400W Mixer Grinder with 2 Jars", "Home & Kitchen", 5, 2199.00),
    ("Kent Grand Plus RO + UV + UF Water Purifier 9L", "Home & Kitchen", 14, 13900.00),
    ("Bajaj DX 7 1000W Lightweight Dry Iron", "Home & Kitchen", 5, 540.00),
]

LOCATIONS = [
    "Warehouse A",
    "Warehouse B",
    "Store Front",
    "Aisle 1",
    "Aisle 2",
    "Aisle 3",
    "Aisle 4",
    "Aisle 5",
    "Aisle 6",
    "Aisle 7",
    "Aisle 8",
    "Aisle 9",
    "Aisle 10",
]


def init_database_and_schema():
    """Connects to MySQL server, creates DB if missing, and executes schema.sql."""
    print("=" * 60)
    print("STEP 1: Initializing Database and Running Schema")
    print("=" * 60)
    print(f"Connecting to MySQL server at {DB_HOST}:{DB_PORT} as {DB_USER}...")

    conn = mysql.connector.connect(
        host=DB_HOST,
        user=DB_USER,
        password=DB_PASSWORD,
        port=DB_PORT,
    )
    cursor = conn.cursor()

    print(f"Creating database '{DB_NAME}' if it does not exist...")
    cursor.execute(f"CREATE DATABASE IF NOT EXISTS `{DB_NAME}`;")
    cursor.execute(f"USE `{DB_NAME}`;")

    print(f"Executing schema from: {SCHEMA_PATH}")
    with open(SCHEMA_PATH, "r", encoding="utf-8") as f:
        schema_sql = f.read()

    # Split schema statements by semicolon and execute non-empty statements
    statements = [stmt.strip() for stmt in schema_sql.split(";") if stmt.strip()]
    for stmt in statements:
        clean_lines = [line for line in stmt.split("\n") if not line.strip().startswith("--")]
        clean_stmt = "\n".join(clean_lines).strip()
        if clean_stmt:
            cursor.execute(clean_stmt)

    conn.commit()
    cursor.close()
    conn.close()
    print("Schema applied successfully.\n")


def get_db_connection():
    """Returns a connection directly to the target database."""
    return mysql.connector.connect(
        host=DB_HOST,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME,
        port=DB_PORT,
    )


def truncate_tables(conn):
    """Truncates tables in reverse FK order with foreign key checks disabled."""
    print("=" * 60)
    print("STEP 2: Truncating Existing Data (Re-runnable Mode)")
    print("=" * 60)
    cursor = conn.cursor()

    cursor.execute("SET FOREIGN_KEY_CHECKS = 0;")
    tables = [
        "purchase_order_items",
        "purchase_orders",
        "transactions",
        "products",
        "suppliers",
    ]
    for table in tables:
        cursor.execute(f"TRUNCATE TABLE `{table}`;")
        print(f"  Truncated table: {table}")

    cursor.execute("SET FOREIGN_KEY_CHECKS = 1;")
    conn.commit()
    cursor.close()
    print("All tables truncated successfully.\n")


def seed_suppliers(conn):
    """Inserts ~30 realistic Indian suppliers."""
    print("=" * 60)
    print("STEP 3: Seeding Suppliers (~30 records)")
    print("=" * 60)
    cursor = conn.cursor()

    insert_sql = """
        INSERT INTO suppliers (supplier_name, phone, email, address)
        VALUES (%s, %s, %s, %s)
    """

    supplier_ids = []
    for s in SUPPLIERS_DATA:
        cursor.execute(insert_sql, (s["supplier_name"], s["phone"], s["email"], s["address"]))
        supplier_ids.append(cursor.lastrowid)

    conn.commit()
    cursor.close()
    print(f"Inserted {len(supplier_ids)} suppliers.\n")
    return supplier_ids


def seed_products(conn, supplier_ids):
    """Inserts ~100 products with realistic stock distribution and Indian pricing."""
    print("=" * 60)
    print("STEP 4: Seeding Products (~100 records)")
    print("=" * 60)
    cursor = conn.cursor()

    # Pre-select stock states:
    # ~10 products out of stock (current_stock = 0)
    # ~15 products low stock (current_stock <= minimum_stock)
    # ~75 products normal stock (mostly 20-500)
    num_products = len(PRODUCTS_RAW)
    all_indices = list(range(num_products))
    out_of_stock_indices = set(random.sample(all_indices, 10))
    remaining_indices = [i for i in all_indices if i not in out_of_stock_indices]
    low_stock_indices = set(random.sample(remaining_indices, 15))

    insert_sql = """
        INSERT INTO products (
            product_name, category, supplier_id, purchase_price,
            selling_price, current_stock, minimum_stock, location
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
    """

    products = []
    for i, (p_name, category, supp_idx, purchase_price) in enumerate(PRODUCTS_RAW):
        supplier_id = supplier_ids[supp_idx]
        markup = random.uniform(1.15, 1.60)
        selling_price = round(purchase_price * markup, 2)
        minimum_stock = random.randint(10, 50)

        if i in out_of_stock_indices:
            current_stock = 0
        elif i in low_stock_indices:
            current_stock = random.randint(1, minimum_stock)
        else:
            current_stock = random.randint(max(minimum_stock + 1, 20), 500)

        location = random.choice(LOCATIONS)

        cursor.execute(
            insert_sql,
            (
                p_name,
                category,
                supplier_id,
                purchase_price,
                selling_price,
                current_stock,
                minimum_stock,
                location,
            ),
        )
        product_id = cursor.lastrowid
        products.append(
            {
                "product_id": product_id,
                "product_name": p_name,
                "category": category,
                "supplier_id": supplier_id,
                "purchase_price": purchase_price,
                "selling_price": selling_price,
                "current_stock": current_stock,
                "minimum_stock": minimum_stock,
                "location": location,
            }
        )

    conn.commit()
    cursor.close()
    print(f"Inserted {len(products)} products.\n")
    return products


def seed_purchase_orders_and_items(conn, products, supplier_ids):
    """
    Inserts ~20 purchase orders and ~25+ purchase order items.
    - ~12 RECEIVED, ~8 PENDING
    - Spread over the last 60 days
    - 1-2 items per purchase order linked to real products and their purchase prices
    - purchase_orders.total_amount matches the sum of item total prices
    """
    print("=" * 60)
    print("STEP 5: Seeding Purchase Orders & Items (~20 POs, ~28 Items)")
    print("=" * 60)
    cursor = conn.cursor()

    now = datetime.now()

    # Map supplier_id -> products supplied by this supplier
    supp_to_prods = {}
    for p in products:
        supp_to_prods.setdefault(p["supplier_id"], []).append(p)

    active_suppliers = [sid for sid in supplier_ids if sid in supp_to_prods]

    num_orders = 20
    # Generate random order dates over last 60 days
    po_dates = [
        now - timedelta(days=random.uniform(0.5, 60.0), seconds=random.randint(0, 86400))
        for _ in range(num_orders)
    ]
    # Sort chronologically so older orders are earlier
    po_dates.sort()

    # 12 RECEIVED, 8 PENDING (older orders more likely RECEIVED, recent ones PENDING)
    po_statuses = ["RECEIVED"] * 12 + ["PENDING"] * 8

    po_records = []
    po_items_records = []

    # Choose item counts per order: 12 orders with 1 item, 8 orders with 2 items = 28 items
    item_counts = [1] * 12 + [2] * 8
    random.shuffle(item_counts)

    po_insert_sql = """
        INSERT INTO purchase_orders (supplier_id, total_amount, status, order_date)
        VALUES (%s, %s, %s, %s)
    """

    item_insert_sql = """
        INSERT INTO purchase_order_items (purchase_order_id, product_id, quantity, unit_price, total_price)
        VALUES (%s, %s, %s, %s, %s)
    """

    for i in range(num_orders):
        supplier_id = random.choice(active_suppliers)
        order_date = po_dates[i].strftime("%Y-%m-%d %H:%M:%S")
        status = po_statuses[i]
        available_products = supp_to_prods[supplier_id]

        count = min(item_counts[i], len(available_products))
        chosen_products = random.sample(available_products, count)

        # Calculate items and total amount
        items_for_order = []
        po_total = 0.0
        for prod in chosen_products:
            qty = random.randint(10, 100)
            unit_price = float(prod["purchase_price"])
            total_price = round(qty * unit_price, 2)
            po_total += total_price
            items_for_order.append(
                {
                    "product_id": prod["product_id"],
                    "quantity": qty,
                    "unit_price": unit_price,
                    "total_price": total_price,
                }
            )

        po_total = round(po_total, 2)

        # Insert PO
        cursor.execute(po_insert_sql, (supplier_id, po_total, status, order_date))
        po_id = cursor.lastrowid
        po_records.append(po_id)

        # Insert items for this PO
        for item in items_for_order:
            cursor.execute(
                item_insert_sql,
                (
                    po_id,
                    item["product_id"],
                    item["quantity"],
                    item["unit_price"],
                    item["total_price"],
                ),
            )
            po_items_records.append(cursor.lastrowid)

    conn.commit()
    cursor.close()
    print(f"Inserted {len(po_records)} purchase orders.")
    print(f"Inserted {len(po_items_records)} purchase order items.\n")
    return len(po_records), len(po_items_records)


def seed_transactions(conn, products):
    """
    Inserts ~370 transactions (~260 SALE, ~110 PURCHASE):
    - Spread over the last 90 days with realistic random dates
    - For SALE: supplier_id is NULL, price = selling_price, quantity 1-20
    - For PURCHASE: supplier_id = product.supplier_id, price = purchase_price, quantity 10-100
    - total_amount = quantity * price
    - Does NOT modify current_stock
    """
    print("=" * 60)
    print("STEP 6: Seeding Transactions (~370 records: 260 SALE, 110 PURCHASE)")
    print("=" * 60)
    cursor = conn.cursor()

    now = datetime.now()

    num_sales = 260
    num_purchases = 110
    total_tx = num_sales + num_purchases

    # Generate dates across last 90 days
    tx_dates = [
        now - timedelta(days=random.uniform(0.1, 90.0), seconds=random.randint(0, 86400))
        for _ in range(total_tx)
    ]
    # Sort chronologically for realistic ID progression
    tx_dates.sort()

    # Create transaction types and shuffle
    tx_types = ["SALE"] * num_sales + ["PURCHASE"] * num_purchases
    random.shuffle(tx_types)

    tx_insert_sql = """
        INSERT INTO transactions (
            product_id, supplier_id, transaction_type, quantity, price, total_amount, transaction_date
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """

    tx_rows = []
    for i in range(total_tx):
        ttype = tx_types[i]
        prod = random.choice(products)
        tx_date = tx_dates[i].strftime("%Y-%m-%d %H:%M:%S")

        if ttype == "SALE":
            supplier_id = None
            price = float(prod["selling_price"])
            quantity = random.randint(1, 20)
        else:  # PURCHASE
            supplier_id = prod["supplier_id"]
            price = float(prod["purchase_price"])
            quantity = random.randint(10, 100)

        total_amount = round(quantity * price, 2)

        tx_rows.append(
            (
                prod["product_id"],
                supplier_id,
                ttype,
                quantity,
                price,
                total_amount,
                tx_date,
            )
        )

    cursor.executemany(tx_insert_sql, tx_rows)
    conn.commit()
    inserted_count = cursor.rowcount
    cursor.close()
    print(f"Inserted {inserted_count} transactions.\n")
    return inserted_count


def verify_and_print_summary(conn, counts):
    """Queries actual row counts from database and prints a formatted summary."""
    print("=" * 60)
    print("SEED DATA INSERTION SUMMARY")
    print("=" * 60)

    cursor = conn.cursor()
    tables = [
        "suppliers",
        "products",
        "transactions",
        "purchase_orders",
        "purchase_order_items",
    ]

    db_counts = {}
    for table in tables:
        cursor.execute(f"SELECT COUNT(*) FROM `{table}`;")
        row = cursor.fetchone()
        db_counts[table] = row[0] if row else 0

    total_records = sum(db_counts.values())

    print(f"{'Table Name':<25} | {'Inserted':<12} | {'DB Row Count':<12}")
    print("-" * 55)
    print(f"{'suppliers':<25} | {counts['suppliers']:<12} | {db_counts['suppliers']:<12}")
    print(f"{'products':<25} | {counts['products']:<12} | {db_counts['products']:<12}")
    print(f"{'transactions':<25} | {counts['transactions']:<12} | {db_counts['transactions']:<12}")
    print(f"{'purchase_orders':<25} | {counts['purchase_orders']:<12} | {db_counts['purchase_orders']:<12}")
    print(f"{'purchase_order_items':<25} | {counts['purchase_order_items']:<12} | {db_counts['purchase_order_items']:<12}")
    print("-" * 55)
    print(f"{'TOTAL RECORDS':<25} | {counts['total']:<12} | {total_records:<12}")
    print("=" * 60)

    # Additional audit information
    cursor.execute("SELECT COUNT(*) FROM products WHERE current_stock = 0;")
    out_of_stock = cursor.fetchone()[0]
    cursor.execute("SELECT COUNT(*) FROM products WHERE current_stock > 0 AND current_stock <= minimum_stock;")
    low_stock = cursor.fetchone()[0]
    cursor.execute("SELECT COUNT(*) FROM products WHERE current_stock > minimum_stock;")
    normal_stock = cursor.fetchone()[0]
    cursor.execute("SELECT transaction_type, COUNT(*) FROM transactions GROUP BY transaction_type;")
    tx_breakdown = dict(cursor.fetchall())
    cursor.execute("SELECT status, COUNT(*) FROM purchase_orders GROUP BY status;")
    po_breakdown = dict(cursor.fetchall())

    cursor.close()

    print("\nStock Health Breakdown:")
    print(f"  Out of Stock (stock = 0):              {out_of_stock} products")
    print(f"  Low Stock (0 < stock <= minimum_stock): {low_stock} products")
    print(f"  Normal Stock (stock > minimum_stock):   {normal_stock} products")

    print("\nTransaction Breakdown:")
    for ttype, count in tx_breakdown.items():
        print(f"  {ttype}: {count}")

    print("\nPurchase Order Breakdown:")
    for status, count in po_breakdown.items():
        print(f"  {status}: {count}")

    print("=" * 60)
    print("Database seeding completed successfully!")
    print("=" * 60)


def main():
    # 1. Create DB if missing and run schema
    init_database_and_schema()

    # 2. Connect to database
    conn = get_db_connection()

    try:
        # 3. Truncate tables in reverse FK order
        truncate_tables(conn)

        # 4. Insert suppliers
        supplier_ids = seed_suppliers(conn)

        # 5. Insert products
        products = seed_products(conn, supplier_ids)

        # 6. Insert purchase orders and items
        num_pos, num_po_items = seed_purchase_orders_and_items(conn, products, supplier_ids)

        # 7. Insert transactions
        num_tx = seed_transactions(conn, products)

        counts = {
            "suppliers": len(supplier_ids),
            "products": len(products),
            "transactions": num_tx,
            "purchase_orders": num_pos,
            "purchase_order_items": num_po_items,
            "total": len(supplier_ids) + len(products) + num_tx + num_pos + num_po_items,
        }

        # 8. Verify and print summary
        verify_and_print_summary(conn, counts)

    finally:
        conn.close()


if __name__ == "__main__":
    main()
