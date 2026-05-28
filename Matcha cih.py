
import os
import tkinter as tk
from tkinter import ttk
from tkinter.messagebox import askyesno, showerror, showinfo
from PIL import Image, ImageTk

CONFIG = {'app_name': 'Matcha cih', 'window_title': 'Matcha cih - Aplikasi Kasir Minuman Matcha', 'subtitle': 'Kasir matcha aesthetic dengan ukuran cup, level gula, es, topping, searching, dan sorting', 'badge': 'Drink Personalization', 'mode': 'custom', 'default_theme': 'matcha', 'theme_labels': {'matcha': 'Tema Matcha Soft', 'cream': 'Tema Cream Cafe', 'latte': 'Tema Latte Brown'}, 'themes': {'matcha': {'bg': '#EDF7E5', 'card': '#FFFFFF', 'accent': '#6A994E', 'accent_dark': '#386641', 'soft': '#DDEED0', 'text': '#273321', 'button': '#B7D7A8'}, 'cream': {'bg': '#FFF8EA', 'card': '#FFFFFF', 'accent': '#A3B18A', 'accent_dark': '#5E503F', 'soft': '#EFE6D1', 'text': '#2C2C2C', 'button': '#DAD7CD'}, 'latte': {'bg': '#F5EFE6', 'card': '#FFFFFF', 'accent': '#8B6F47', 'accent_dark': '#4A3B2A', 'soft': '#E7D8C9', 'text': '#2E241B', 'button': '#CBB79D'}}, 'product_frame_title': 'Daftar Menu Matcha', 'form_title': 'Form Pesanan Matcha', 'product_label': 'Pilih Minuman', 'product_name_heading': 'Nama Minuman', 'about': 'Matcha cih adalah aplikasi kasir minuman matcha aesthetic dengan personalisasi ukuran cup, level gula, level es, topping, diskon, searching, sorting, dan struk pembayaran.', 'products': [{'kode': 'M001', 'nama': 'Matcha Latte', 'kategori': 'Signature', 'harga': 18000, 'stok': 40}, {'kode': 'M002', 'nama': 'Iced Matcha Cream', 'kategori': 'Cream Series', 'harga': 22000, 'stok': 28}, {'kode': 'M003', 'nama': 'Matcha Boba Milk', 'kategori': 'Boba', 'harga': 24000, 'stok': 32}, {'kode': 'M004', 'nama': 'Matcha Strawberry', 'kategori': 'Fruit Matcha', 'harga': 25000, 'stok': 24}, {'kode': 'M005', 'nama': 'Matcha Coffee Fusion', 'kategori': 'Coffee', 'harga': 23000, 'stok': 26}, {'kode': 'M006', 'nama': 'Pure Matcha Tea', 'kategori': 'Tea', 'harga': 15000, 'stok': 35}, {'kode': 'M007', 'nama': 'Matcha Pudding Cup', 'kategori': 'Dessert Drink', 'harga': 21000, 'stok': 22}, {'kode': 'M008', 'nama': 'Houjicha Latte', 'kategori': 'Tea Latte', 'harga': 19000, 'stok': 25}, {'kode': 'M009', 'nama': 'Matcha Cheese Foam', 'kategori': 'Cheese Series', 'harga': 26000, 'stok': 20}, {'kode': 'M010', 'nama': 'Matcha Brown Sugar', 'kategori': 'Brown Sugar', 'harga': 24000, 'stok': 27}], 'options': [{'key': 'size', 'label': 'Ukuran Cup', 'required': True, 'choices': [{'name': 'Regular', 'price': 0}, {'name': 'Large', 'price': 5000}]}, {'key': 'sugar', 'label': 'Level Gula', 'required': True, 'choices': [{'name': '0%', 'price': 0}, {'name': '25%', 'price': 0}, {'name': '50%', 'price': 0}, {'name': '75%', 'price': 0}, {'name': '100%', 'price': 0}]}, {'key': 'ice', 'label': 'Level Es', 'required': True, 'choices': [{'name': 'Less Ice', 'price': 0}, {'name': 'Normal Ice', 'price': 0}, {'name': 'Extra Ice', 'price': 0}]}, {'key': 'topping', 'label': 'Topping', 'choices': [{'name': 'Tanpa Topping', 'price': 0}, {'name': 'Boba', 'price': 4000}, {'name': 'Cheese Cream', 'price': 6000}, {'name': 'Pudding', 'price': 5000}]}], 'geometry': '1280x860+40+10'}
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ASSET_DIR = os.path.join(BASE_DIR, "assets")
COVER_IMAGE = os.path.join(ASSET_DIR, "cover.png")
os.makedirs(ASSET_DIR, exist_ok=True)


def rupiah(value):
    return f"Rp {value:,.0f}".replace(",", ".")


class KasirApp:
    def __init__(self, window):
        self.window = window
        self.window.title(CONFIG["window_title"])
        self.window.geometry(CONFIG.get("geometry", "1280x860+40+10"))
        self.window.minsize(1160, 760)
        self.window.resizable(True, True)

        self.products = [self.copy_product(product) for product in CONFIG["products"]]
        self.cart = []
        self.transactions = []
        self.selected_product = None
        self.current_photo = None
        self.colors = CONFIG["themes"][CONFIG["default_theme"]]

        self.search_var = tk.StringVar()
        self.buyer_var = tk.StringVar()
        self.product_var = tk.StringVar()
        self.code_var = tk.StringVar()
        self.name_var = tk.StringVar()
        self.category_var = tk.StringVar()
        self.price_var = tk.StringVar()
        self.stock_var = tk.StringVar()
        self.size_var = tk.StringVar()
        self.color_var = tk.StringVar()
        self.qty_var = tk.StringVar(value="1")
        self.discount_var = tk.StringVar(value="0")
        self.pay_var = tk.StringVar()
        self.total_var = tk.StringVar(value="Rp 0")
        self.change_var = tk.StringVar(value="Rp 0")
        self.status_var = tk.StringVar(value=f"Selamat datang di {CONFIG['app_name']}.")
        self.option_vars = {item["key"]: tk.StringVar() for item in CONFIG.get("options", [])}

        self.bg_widgets = []
        self.card_widgets = []
        self.soft_widgets = []
        self.bg_labels = []
        self.header_labels = []

        self.style = ttk.Style()
        self.style.theme_use("clam")
        self.setup_style()
        self.create_menu()
        self.create_header()
        self.create_main_layout()
        self.create_footer()
        self.apply_theme(CONFIG["default_theme"])
        self.load_products_to_tree(self.products)
        self.update_product_dropdown()
        self.display_cover()

    def copy_product(self, product):
        copied = product.copy()
        if "stok" in copied and isinstance(copied["stok"], dict):
            copied["stok"] = {size: colors.copy() for size, colors in copied["stok"].items()}
        return copied

    def setup_style(self):
        self.style.configure("Treeview", font=("Segoe UI", 9), rowheight=25)
        self.style.configure("Treeview.Heading", font=("Segoe UI", 9, "bold"))
        self.style.configure("TButton", font=("Segoe UI", 9), padding=5)
        self.style.configure("TEntry", font=("Segoe UI", 9))
        self.style.configure("TCombobox", font=("Segoe UI", 9))
        self.style.configure("TLabelframe.Label", font=("Segoe UI", 10, "bold"))

    def create_menu(self):
        menubar = tk.Menu(self.window)

        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label="Reset Form", command=self.reset_form)
        if CONFIG["mode"] == "cart":
            file_menu.add_command(label="Kosongkan Keranjang", command=self.clear_cart)
        file_menu.add_separator()
        file_menu.add_command(label="Keluar Aplikasi", command=self.exit_app)
        menubar.add_cascade(label="File", menu=file_menu)

        theme_menu = tk.Menu(menubar, tearoff=0)
        for theme_name, theme_label in CONFIG["theme_labels"].items():
            theme_menu.add_command(label=theme_label, command=lambda name=theme_name: self.apply_theme(name))
        menubar.add_cascade(label="Tema", menu=theme_menu)

        algorithm_menu = tk.Menu(menubar, tearoff=0)
        algorithm_menu.add_command(label="Cari Produk - Linear Search", command=self.linear_search_product)
        algorithm_menu.add_command(label="Cari Produk - Binary Search", command=self.binary_search_product)
        algorithm_menu.add_separator()
        algorithm_menu.add_command(label="Urutkan Nama A-Z", command=self.sort_product_name_ascending)
        algorithm_menu.add_command(label="Urutkan Harga Termurah", command=self.sort_product_price_ascending)
        algorithm_menu.add_command(label="Urutkan Harga Termahal", command=self.sort_product_price_descending)
        if CONFIG["mode"] in ("custom", "shoe"):
            algorithm_menu.add_command(label="Urutkan Stok Terbanyak", command=self.sort_stock_descending)
        if CONFIG["mode"] == "cart":
            algorithm_menu.add_command(label="Urutkan Stok Paling Sedikit", command=self.sort_stock_ascending)
            algorithm_menu.add_command(label="Urutkan Transaksi Terbesar", command=self.sort_transaction_total_descending)
        menubar.add_cascade(label="Algoritma", menu=algorithm_menu)

        help_menu = tk.Menu(menubar, tearoff=0)
        help_menu.add_command(label="Tentang Aplikasi", command=self.show_about)
        menubar.add_cascade(label="Bantuan", menu=help_menu)
        self.window.config(menu=menubar)

    def create_header(self):
        self.header_frame = tk.Frame(self.window, height=88)
        self.header_frame.pack(fill="x")
        self.header_frame.pack_propagate(False)

        self.title_label = tk.Label(self.header_frame, text=CONFIG["app_name"].upper(), font=("Segoe UI", 22, "bold"))
        self.title_label.place(x=24, y=12)
        self.subtitle_label = tk.Label(self.header_frame, text=CONFIG["subtitle"], font=("Segoe UI", 10))
        self.subtitle_label.place(x=27, y=53)
        self.badge_label = tk.Label(self.header_frame, text=CONFIG["badge"], font=("Segoe UI", 10, "bold"), padx=14, pady=7)
        self.badge_label.place(x=1000, y=26)

        self.header_labels.extend([self.title_label, self.subtitle_label])
        self.card_widgets.append(self.badge_label)

    def create_main_layout(self):
        self.main_frame = tk.Frame(self.window)
        self.main_frame.pack(fill="both", expand=True, padx=14, pady=12)
        self.main_frame.columnconfigure(0, weight=3)
        self.main_frame.columnconfigure(1, weight=1, minsize=430)
        self.main_frame.rowconfigure(0, weight=5)
        self.main_frame.rowconfigure(1, weight=2)
        if CONFIG["mode"] == "cart":
            self.main_frame.rowconfigure(2, weight=2)
        self.bg_widgets.append(self.main_frame)

        self.create_product_area()
        self.create_form_area()
        if CONFIG["mode"] == "cart":
            self.create_cart_area()
        self.create_transaction_area()

    def create_product_area(self):
        self.product_frame = ttk.LabelFrame(self.main_frame, text=CONFIG["product_frame_title"], style="App.TLabelframe")
        self.product_frame.grid(row=0, column=0, sticky="nsew", padx=(0, 10), pady=(0, 10))

        self.search_frame = tk.Frame(self.product_frame)
        self.search_frame.pack(fill="x", padx=10, pady=8)
        self.bg_widgets.append(self.search_frame)
        self.search_label = tk.Label(self.search_frame, text="Cari Produk:", font=("Segoe UI", 9, "bold"))
        self.search_label.grid(row=0, column=0, padx=4, pady=4)
        self.bg_labels.append(self.search_label)
        ttk.Entry(self.search_frame, textvariable=self.search_var, width=30).grid(row=0, column=1, padx=4, pady=4)
        ttk.Button(self.search_frame, text="Cari Linear", command=self.linear_search_product).grid(row=0, column=2, padx=4, pady=4)
        ttk.Button(self.search_frame, text="Cari Binary", command=self.binary_search_product).grid(row=0, column=3, padx=4, pady=4)
        ttk.Button(self.search_frame, text="Tampilkan Semua", command=lambda: self.load_products_to_tree(self.products)).grid(row=0, column=4, padx=4, pady=4)

        self.sort_frame = tk.Frame(self.product_frame)
        self.sort_frame.pack(fill="x", padx=10, pady=(0, 8))
        self.bg_widgets.append(self.sort_frame)
        ttk.Button(self.sort_frame, text="Nama A-Z", command=self.sort_product_name_ascending).grid(row=0, column=0, padx=4)
        ttk.Button(self.sort_frame, text="Harga Termurah", command=self.sort_product_price_ascending).grid(row=0, column=1, padx=4)
        ttk.Button(self.sort_frame, text="Harga Termahal", command=self.sort_product_price_descending).grid(row=0, column=2, padx=4)
        if CONFIG["mode"] in ("custom", "shoe"):
            ttk.Button(self.sort_frame, text="Stok Terbanyak", command=self.sort_stock_descending).grid(row=0, column=3, padx=4)
        if CONFIG["mode"] == "cart":
            ttk.Button(self.sort_frame, text="Stok Sedikit", command=self.sort_stock_ascending).grid(row=0, column=3, padx=4)

        self.tree_container = tk.Frame(self.product_frame)
        self.tree_container.pack(fill="both", expand=True, padx=10, pady=(0, 10))
        self.card_widgets.append(self.tree_container)

        columns = ("kode", "nama", "kategori", "harga", "stok")
        self.product_tree = ttk.Treeview(self.tree_container, columns=columns, show="headings", height=CONFIG.get("product_tree_height", 12))
        headings = {"kode": "Kode", "nama": CONFIG["product_name_heading"], "kategori": "Kategori", "harga": "Harga", "stok": "Stok"}
        widths = {"kode": 75, "nama": 240, "kategori": 140, "harga": 120, "stok": 80}
        for col in columns:
            self.product_tree.heading(col, text=headings[col])
            self.product_tree.column(col, width=widths[col], anchor="w" if col == "nama" else "center")

        scrollbar = ttk.Scrollbar(self.tree_container, orient="vertical", command=self.product_tree.yview)
        self.product_tree.configure(yscrollcommand=scrollbar.set)
        self.product_tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        self.product_tree.bind("<<TreeviewSelect>>", self.on_product_selected)

    def create_form_area(self):
        self.form_area = ttk.LabelFrame(self.main_frame, text=CONFIG["form_title"], style="App.TLabelframe")
        rowspan = 2 if CONFIG["mode"] != "cart" else 2
        self.form_area.grid(row=0, column=1, rowspan=rowspan, sticky="nsew")
        self.form_area.columnconfigure(0, weight=1)

        self.preview_frame = tk.Frame(self.form_area)
        self.preview_frame.grid(row=0, column=0, sticky="ew", padx=10, pady=(4, 1))
        self.bg_widgets.append(self.preview_frame)
        self.preview_title = tk.Label(self.preview_frame, text="Cover / Gambar Usaha", font=("Segoe UI", 10, "bold"))
        self.preview_title.pack(anchor="w")
        self.bg_labels.append(self.preview_title)
        self.image_canvas = tk.Canvas(self.preview_frame, width=220, height=106, highlightthickness=1)
        self.image_canvas.pack(pady=(2, 1))
        self.image_name_label = tk.Label(self.preview_frame, text=CONFIG["app_name"], font=("Segoe UI", 9, "italic"))
        self.image_name_label.pack()
        self.bg_labels.append(self.image_name_label)

        self.input_frame = tk.Frame(self.form_area)
        self.input_frame.grid(row=1, column=0, sticky="ew", padx=10, pady=0)
        self.input_frame.columnconfigure(0, minsize=88)
        self.input_frame.columnconfigure(1, weight=1, minsize=130)
        self.input_frame.columnconfigure(2, minsize=78)
        self.input_frame.columnconfigure(3, weight=1, minsize=130)
        self.bg_widgets.append(self.input_frame)

        left_fields = [("Nama Pembeli", self.buyer_var, "entry"), (CONFIG["product_label"], self.product_var, "product")]
        if CONFIG["mode"] == "shoe":
            left_fields.extend([("Ukuran", self.size_var, "size"), ("Warna", self.color_var, "color")])
        for opt in CONFIG.get("options", []):
            left_fields.append((opt["label"], self.option_vars[opt["key"]], "option"))

        right_fields = [("Kode", self.code_var, "entry"), ("Nama", self.name_var, "entry"), ("Kategori", self.category_var, "entry"), ("Harga", self.price_var, "entry")]
        if CONFIG["mode"] == "shoe":
            right_fields.insert(0, ("Stok Varian", self.stock_var, "entry"))
        if CONFIG["mode"] in ("custom", "cart"):
            right_fields.append(("Stok", self.stock_var, "entry"))
        right_fields.extend([("Jumlah", self.qty_var, "entry"), (CONFIG.get("discount_label", "Diskon (%)"), self.discount_var, "entry"), ("Uang Bayar", self.pay_var, "entry")])

        def add_field(row, label_column, input_column, text, var, kind):
            label = tk.Label(self.input_frame, text=text, font=("Segoe UI", 8))
            label.grid(row=row, column=label_column, sticky="w", padx=(3, 2), pady=1)
            self.bg_labels.append(label)
            if kind in ("product", "size", "color", "option"):
                combo = ttk.Combobox(self.input_frame, textvariable=var, width=15, state="readonly")
                combo.grid(row=row, column=input_column, sticky="ew", padx=(2, 4), pady=1)
                if kind == "product":
                    self.product_combo = combo
                    combo.bind("<<ComboboxSelected>>", self.on_product_combo_selected)
                elif kind == "size":
                    self.size_combo = combo
                    combo.bind("<<ComboboxSelected>>", self.on_size_selected)
                elif kind == "color":
                    self.color_combo = combo
                    combo.bind("<<ComboboxSelected>>", self.on_color_selected)
                else:
                    opt = next(item for item in CONFIG["options"] if self.option_vars[item["key"]] is var)
                    combo["values"] = [choice["name"] for choice in opt["choices"]]
                    combo.bind("<<ComboboxSelected>>", lambda event: self.calculate_total(False))
            else:
                ttk.Entry(self.input_frame, textvariable=var, width=15).grid(row=row, column=input_column, sticky="ew", padx=(2, 4), pady=1)

        for row, (text, var, kind) in enumerate(left_fields):
            add_field(row, 0, 1, text, var, kind)
        for row, (text, var, kind) in enumerate(right_fields):
            add_field(row, 2, 3, text, var, kind)

        self.button_frame = tk.Frame(self.form_area)
        self.button_frame.grid(row=2, column=0, sticky="ew", padx=10, pady=(4, 2))
        self.bg_widgets.append(self.button_frame)
        columns = 4 if CONFIG["mode"] != "cart" else 3
        for i in range(columns):
            self.button_frame.columnconfigure(i, weight=1)

        if CONFIG["mode"] == "cart":
            ttk.Button(self.button_frame, text="Tambah", command=self.add_to_cart).grid(row=0, column=0, padx=3, pady=2, sticky="ew")
            ttk.Button(self.button_frame, text="Bayar", command=self.process_payment).grid(row=0, column=1, padx=3, pady=2, sticky="ew")
            ttk.Button(self.button_frame, text="Reset", command=self.reset_form).grid(row=0, column=2, padx=3, pady=2, sticky="ew")
            ttk.Button(self.button_frame, text="Hapus Item", command=self.remove_cart_item).grid(row=1, column=0, padx=3, pady=2, sticky="ew")
            ttk.Button(self.button_frame, text="Kosongkan", command=self.clear_cart).grid(row=1, column=1, padx=3, pady=2, sticky="ew")
            ttk.Button(self.button_frame, text="Keluar", command=self.exit_app).grid(row=1, column=2, padx=3, pady=2, sticky="ew")
        else:
            ttk.Button(self.button_frame, text="Hitung", command=lambda: self.calculate_total(True)).grid(row=0, column=0, padx=3, pady=2, sticky="ew")
            ttk.Button(self.button_frame, text="Bayar", command=self.process_payment).grid(row=0, column=1, padx=3, pady=2, sticky="ew")
            ttk.Button(self.button_frame, text="Reset", command=self.reset_form).grid(row=0, column=2, padx=3, pady=2, sticky="ew")
            ttk.Button(self.button_frame, text="Keluar", command=self.exit_app).grid(row=0, column=3, padx=3, pady=2, sticky="ew")

        self.result_frame = tk.Frame(self.form_area, bd=1, relief="solid")
        self.result_frame.grid(row=3, column=0, sticky="ew", padx=10, pady=(2, 4))
        self.soft_widgets.append(self.result_frame)
        self.result_title = tk.Label(self.result_frame, text=CONFIG.get("result_title", "Ringkasan Pembayaran"), font=("Segoe UI", 10, "bold"))
        self.result_title.pack(pady=(4, 1))
        self.soft_widgets.append(self.result_title)
        self.total_label = tk.Label(self.result_frame, textvariable=self.total_var, font=("Segoe UI", 14, "bold"))
        self.total_label.pack(pady=(0, 1))
        self.soft_widgets.append(self.total_label)
        self.change_label = tk.Label(self.result_frame, textvariable=self.change_var, font=("Segoe UI", 10, "bold"))
        self.change_label.pack(pady=(0, 4))
        self.soft_widgets.append(self.change_label)

    def create_cart_area(self):
        self.cart_frame = ttk.LabelFrame(self.main_frame, text="Keranjang Belanja", style="App.TLabelframe")
        self.cart_frame.grid(row=1, column=0, sticky="nsew", padx=(0, 10), pady=(0, 10))
        columns = ("no", "kode", "produk", "jumlah", "harga", "subtotal")
        self.cart_tree = ttk.Treeview(self.cart_frame, columns=columns, show="headings", height=7)
        for col, text, width in [("no", "No", 45), ("kode", "Kode", 70), ("produk", "Produk", 240), ("jumlah", "Jumlah", 70), ("harga", "Harga", 120), ("subtotal", "Subtotal", 130)]:
            self.cart_tree.heading(col, text=text)
            self.cart_tree.column(col, width=width, anchor="center" if col in ("no", "kode", "jumlah") else "w")
        self.cart_tree.pack(fill="both", expand=True, padx=10, pady=10)

    def create_transaction_area(self):
        if CONFIG["mode"] == "cart":
            self.transaction_frame = ttk.LabelFrame(self.main_frame, text="Riwayat Transaksi", style="App.TLabelframe")
            self.transaction_frame.grid(row=2, column=0, columnspan=2, sticky="nsew")
            height = 5
            columns = ("no", "pembeli", "items", "total", "bayar", "kembalian")
            headings = [("no", "No", 45), ("pembeli", "Nama Pembeli", 170), ("items", "Jumlah Item", 100), ("total", "Total", 160), ("bayar", "Uang Bayar", 160), ("kembalian", "Kembalian", 160)]
        else:
            self.transaction_frame = ttk.LabelFrame(self.main_frame, text="Riwayat Transaksi", style="App.TLabelframe")
            self.transaction_frame.grid(row=1, column=0, sticky="nsew", padx=(0, 10))
            height = 8
            columns = ("no", "pembeli", "produk", "detail", "jumlah", "total", "bayar", "kembalian")
            headings = [("no", "No", 45), ("pembeli", "Nama Pembeli", 140), ("produk", "Produk", 180), ("detail", "Detail", 240), ("jumlah", "Jumlah", 70), ("total", "Total", 120), ("bayar", "Uang Bayar", 120), ("kembalian", "Kembalian", 120)]

        self.control_frame = tk.Frame(self.transaction_frame)
        self.control_frame.pack(fill="x", padx=10, pady=6)
        self.bg_widgets.append(self.control_frame)
        ttk.Button(self.control_frame, text="Urut Total Terbesar", command=self.sort_transaction_total_descending).pack(side="left", padx=4)
        ttk.Button(self.control_frame, text="Urut Total Termurah", command=self.sort_transaction_total_ascending).pack(side="left", padx=4)
        ttk.Button(self.control_frame, text="Hapus Semua Transaksi", command=self.clear_transactions).pack(side="left", padx=4)

        self.transaction_tree = ttk.Treeview(self.transaction_frame, columns=columns, show="headings", height=height)
        for col, text, width in headings:
            self.transaction_tree.heading(col, text=text)
            self.transaction_tree.column(col, width=width, anchor="center" if col in ("no", "jumlah", "items") else "w")
        self.transaction_tree.pack(fill="both", expand=True, padx=10, pady=(0, 10))

    def create_footer(self):
        self.footer = tk.Label(self.window, textvariable=self.status_var, anchor="w", padx=12, pady=6, font=("Segoe UI", 9))
        self.footer.pack(fill="x")

    def apply_theme(self, theme_name):
        self.colors = CONFIG["themes"][theme_name]
        bg = self.colors["bg"]
        card = self.colors["card"]
        accent = self.colors["accent"]
        accent_dark = self.colors["accent_dark"]
        soft = self.colors["soft"]
        text = self.colors["text"]
        button = self.colors["button"]

        self.window.configure(bg=bg)
        self.header_frame.configure(bg=accent)
        self.footer.configure(bg=accent_dark, fg="white")
        for widget in self.bg_widgets:
            widget.configure(bg=bg)
        for widget in self.card_widgets:
            widget.configure(bg=card)
        for widget in self.bg_labels:
            widget.configure(bg=bg, fg=text)
        for widget in self.header_labels:
            widget.configure(bg=accent, fg="white")
        for widget in self.soft_widgets:
            try:
                widget.configure(bg=soft)
            except tk.TclError:
                pass
        self.badge_label.configure(bg=soft, fg=accent_dark)
        self.image_canvas.configure(bg=card, highlightbackground=accent_dark)
        self.result_title.configure(bg=soft, fg=accent_dark)
        self.total_label.configure(bg=soft, fg=accent)
        self.change_label.configure(bg=soft, fg=accent_dark)
        self.style.configure("App.TLabelframe", background=bg)
        self.style.configure("App.TLabelframe.Label", background=bg, foreground=accent_dark)
        self.style.configure("TButton", background=button, foreground=text)
        self.style.map("TButton", background=[("active", soft)])
        self.style.configure("Treeview", background=card, fieldbackground=card, foreground=text)
        self.style.configure("Treeview.Heading", background=soft, foreground=accent_dark)
        self.display_cover()

    def product_stock(self, product):
        if CONFIG["mode"] == "shoe":
            return sum(stock for colors in product["stok"].values() for stock in colors.values())
        return product.get("stok", "-")

    def variant_stock(self):
        if not self.selected_product or not self.size_var.get() or not self.color_var.get():
            return 0
        return self.selected_product["stok"].get(self.size_var.get(), {}).get(self.color_var.get(), 0)

    def load_products_to_tree(self, data):
        for item in self.product_tree.get_children():
            self.product_tree.delete(item)
        for product in data:
            self.product_tree.insert("", "end", values=(product["kode"], product["nama"], product["kategori"], rupiah(product["harga"]), self.product_stock(product)))

    def update_product_dropdown(self):
        self.product_combo["values"] = [product["nama"] for product in self.products]

    def on_product_combo_selected(self, event=None):
        for product in self.products:
            if product["nama"] == self.product_var.get():
                self.fill_product_form(product)
                self.select_product_in_tree(product["kode"])
                break

    def on_product_selected(self, event=None):
        selected = self.product_tree.selection()
        if not selected:
            return
        kode = self.product_tree.item(selected[0], "values")[0]
        for product in self.products:
            if product["kode"] == kode:
                self.fill_product_form(product)
                break

    def fill_product_form(self, product):
        self.selected_product = product
        self.product_var.set(product["nama"])
        self.code_var.set(product["kode"])
        self.name_var.set(product["nama"])
        self.category_var.set(product["kategori"])
        self.price_var.set(str(product["harga"]))
        self.stock_var.set(str(self.product_stock(product)))
        self.qty_var.set("1")
        self.discount_var.set("0")
        self.total_var.set("Rp 0")
        self.change_var.set("Rp 0")
        if CONFIG["mode"] == "shoe":
            self.size_var.set("")
            self.color_var.set("")
            self.size_combo["values"] = list(product["stok"].keys())
            self.color_combo["values"] = []
            self.stock_var.set("0")
        for var in self.option_vars.values():
            var.set("")
        self.status_var.set(f"Produk dipilih: {product['nama']}.")

    def on_size_selected(self, event=None):
        if not self.selected_product:
            return
        self.color_var.set("")
        self.color_combo["values"] = list(self.selected_product["stok"].get(self.size_var.get(), {}).keys())
        self.stock_var.set("0")

    def on_color_selected(self, event=None):
        self.stock_var.set(str(self.variant_stock()))

    def select_product_in_tree(self, kode):
        for item in self.product_tree.get_children():
            if self.product_tree.item(item, "values")[0] == kode:
                self.product_tree.selection_set(item)
                self.product_tree.focus(item)
                self.product_tree.see(item)
                break

    def selected_option_detail(self):
        detail = []
        extra_price = 0
        for option in CONFIG.get("options", []):
            selected = self.option_vars[option["key"]].get().strip()
            if option.get("required") and selected == "":
                showerror("Input Belum Lengkap", f"{option['label']} wajib dipilih.")
                return None
            choice = next((item for item in option["choices"] if item["name"] == selected), None)
            if choice:
                extra_price += choice.get("price", 0)
                detail.append(f"{option['label']}: {choice['name']}")
        return extra_price, "; ".join(detail) if detail else "Tanpa detail tambahan"

    def calculate_total(self, show_message=False):
        try:
            if self.selected_product is None:
                showerror("Produk Kosong", "Pilih produk terlebih dahulu.")
                return None
            qty = int(self.qty_var.get())
            discount = float(self.discount_var.get())
            if qty <= 0:
                showerror("Input Tidak Valid", "Jumlah harus lebih dari 0.")
                return None
            if discount < 0 or discount > 100:
                showerror("Input Tidak Valid", "Diskon harus di antara 0 sampai 100.")
                return None

            detail = "Produk reguler"
            unit_price = self.selected_product["harga"]
            if CONFIG["mode"] == "custom":
                option_result = self.selected_option_detail()
                if option_result is None:
                    return None
                extra_price, detail = option_result
                unit_price += extra_price
                if "stok" in self.selected_product and qty > self.selected_product["stok"]:
                    showerror("Stok Tidak Cukup", f"Stok tersedia hanya {self.selected_product['stok']}.")
                    return None
            if CONFIG["mode"] == "shoe":
                if not self.size_var.get() or not self.color_var.get():
                    showerror("Varian Kosong", "Pilih ukuran dan warna terlebih dahulu.")
                    return None
                if qty > self.variant_stock():
                    showerror("Stok Tidak Cukup", f"Stok varian tersedia hanya {self.variant_stock()}.")
                    return None
                detail = f"Ukuran {self.size_var.get()} / {self.color_var.get()}"

            subtotal = unit_price * qty
            discount_value = subtotal * discount / 100
            total = subtotal - discount_value
            self.total_var.set(f"Total: {rupiah(total)}")
            if self.pay_var.get().strip():
                self.change_var.set(f"Kembalian: {rupiah(float(self.pay_var.get()) - total)}")
            else:
                self.change_var.set("Kembalian: Rp 0")
            if show_message:
                showinfo("Total Pembayaran", f"Produk: {self.selected_product['nama']}\nDetail: {detail}\nHarga Satuan: {rupiah(unit_price)}\nJumlah: {qty}\nSubtotal: {rupiah(subtotal)}\nDiskon: {discount}%\nTotal: {rupiah(total)}")
            return {"unit_price": unit_price, "subtotal": subtotal, "discount_value": discount_value, "total": total, "detail": detail}
        except ValueError:
            showerror("Input Tidak Valid", "Jumlah, diskon, dan uang bayar harus berupa angka.")
            return None

    def add_to_cart(self):
        if self.selected_product is None:
            showerror("Produk Kosong", "Pilih produk terlebih dahulu.")
            return
        try:
            qty = int(self.qty_var.get())
        except ValueError:
            showerror("Input Tidak Valid", "Jumlah harus berupa angka.")
            return
        if qty <= 0:
            showerror("Input Tidak Valid", "Jumlah harus lebih dari 0.")
            return
        if qty > self.selected_product["stok"]:
            showerror("Stok Tidak Cukup", f"Stok tersedia hanya {self.selected_product['stok']}.")
            return
        self.selected_product["stok"] -= qty
        self.cart.append({"kode": self.selected_product["kode"], "produk": self.selected_product["nama"], "jumlah": qty, "harga": self.selected_product["harga"], "subtotal": self.selected_product["harga"] * qty})
        self.stock_var.set(str(self.selected_product["stok"]))
        self.refresh_cart_tree()
        self.load_products_to_tree(self.products)
        self.status_var.set(f"{self.selected_product['nama']} ditambahkan ke keranjang.")

    def cart_subtotal(self):
        return sum(item["subtotal"] for item in self.cart)

    def cart_total(self):
        try:
            discount = float(self.discount_var.get())
        except ValueError:
            discount = 0
        subtotal = self.cart_subtotal()
        return subtotal - (subtotal * discount / 100)

    def refresh_cart_tree(self):
        for item in self.cart_tree.get_children():
            self.cart_tree.delete(item)
        for index, item in enumerate(self.cart, start=1):
            self.cart_tree.insert("", "end", values=(index, item["kode"], item["produk"], item["jumlah"], rupiah(item["harga"]), rupiah(item["subtotal"])))
        total = self.cart_total()
        self.total_var.set(f"Total: {rupiah(total)}")
        if self.pay_var.get().strip():
            try:
                self.change_var.set(f"Kembalian: {rupiah(float(self.pay_var.get()) - total)}")
            except ValueError:
                self.change_var.set("Kembalian: Rp 0")

    def remove_cart_item(self):
        selected = self.cart_tree.selection()
        if not selected:
            showerror("Item Kosong", "Pilih item keranjang yang ingin dihapus.")
            return
        index = int(self.cart_tree.item(selected[0], "values")[0]) - 1
        item = self.cart.pop(index)
        for product in self.products:
            if product["kode"] == item["kode"]:
                product["stok"] += item["jumlah"]
                break
        self.refresh_cart_tree()
        self.load_products_to_tree(self.products)

    def clear_cart(self):
        for item in self.cart:
            for product in self.products:
                if product["kode"] == item["kode"]:
                    product["stok"] += item["jumlah"]
        self.cart.clear()
        self.refresh_cart_tree()
        self.load_products_to_tree(self.products)

    def process_payment(self):
        buyer = self.buyer_var.get().strip()
        if buyer == "":
            showerror("Nama Pembeli Kosong", "Masukkan nama pembeli terlebih dahulu.")
            return
        if self.pay_var.get().strip() == "":
            showerror("Uang Bayar Kosong", "Masukkan uang bayar terlebih dahulu.")
            return

        if CONFIG["mode"] == "cart":
            if not self.cart:
                showerror("Keranjang Kosong", "Tambahkan produk ke keranjang terlebih dahulu.")
                return
            try:
                discount = float(self.discount_var.get())
                pay = float(self.pay_var.get())
            except ValueError:
                showerror("Input Tidak Valid", "Diskon dan uang bayar harus berupa angka.")
                return
            if discount < 0 or discount > 100:
                showerror("Input Tidak Valid", "Diskon harus di antara 0 sampai 100.")
                return
            total = self.cart_total()
            if pay < total:
                showerror("Uang Tidak Cukup", f"Total: {rupiah(total)}\nUang bayar: {rupiah(pay)}")
                return
            receipt_lines = ["========= STRUK PEMBAYARAN =========", CONFIG["app_name"].upper(), "====================================", f"Nama Pembeli : {buyer}"]
            for item in self.cart:
                receipt_lines.append(f"- {item['produk']} x{item['jumlah']} = {rupiah(item['subtotal'])}")
            receipt_lines.extend(["------------------------------------", f"Subtotal     : {rupiah(self.cart_subtotal())}", f"Diskon       : {discount}%", f"Total Harga  : {rupiah(total)}", f"Uang Bayar   : {rupiah(pay)}", f"Kembalian    : {rupiah(pay - total)}", "====================================", "Terima kasih sudah berbelanja!"])
            self.transactions.append({"pembeli": buyer, "items": sum(item["jumlah"] for item in self.cart), "total": total, "bayar": pay, "kembalian": pay - total})
            self.cart.clear()
            self.refresh_cart_tree()
            self.refresh_transaction_tree()
            showinfo("Pembayaran Berhasil", "\n".join(receipt_lines))
            return

        result = self.calculate_total(False)
        if result is None:
            return
        try:
            pay = float(self.pay_var.get())
        except ValueError:
            showerror("Input Tidak Valid", "Uang bayar harus berupa angka.")
            return
        if pay < result["total"]:
            showerror("Uang Tidak Cukup", f"Total: {rupiah(result['total'])}\nUang bayar: {rupiah(pay)}")
            return
        qty = int(self.qty_var.get())
        if CONFIG["mode"] == "custom" and "stok" in self.selected_product:
            self.selected_product["stok"] -= qty
            self.stock_var.set(str(self.product_stock(self.selected_product)))
            self.load_products_to_tree(self.products)
        if CONFIG["mode"] == "shoe":
            self.selected_product["stok"][self.size_var.get()][self.color_var.get()] -= qty
            self.stock_var.set(str(self.variant_stock()))
            self.load_products_to_tree(self.products)

        transaction = {"pembeli": buyer, "produk": self.selected_product["nama"], "detail": result["detail"], "jumlah": qty, "total": result["total"], "bayar": pay, "kembalian": pay - result["total"]}
        self.transactions.append(transaction)
        self.refresh_transaction_tree()
        receipt = f"========= STRUK PEMBAYARAN =========\n{CONFIG['app_name'].upper()}\n====================================\nNama Pembeli : {buyer}\nProduk       : {transaction['produk']}\nDetail       : {transaction['detail']}\nJumlah       : {transaction['jumlah']}\nTotal Harga  : {rupiah(transaction['total'])}\nUang Bayar   : {rupiah(pay)}\nKembalian    : {rupiah(transaction['kembalian'])}\n====================================\nTerima kasih sudah berbelanja!"
        showinfo("Pembayaran Berhasil", receipt)

    def refresh_transaction_tree(self):
        for item in self.transaction_tree.get_children():
            self.transaction_tree.delete(item)
        for index, transaction in enumerate(self.transactions, start=1):
            if CONFIG["mode"] == "cart":
                values = (index, transaction["pembeli"], transaction["items"], rupiah(transaction["total"]), rupiah(transaction["bayar"]), rupiah(transaction["kembalian"]))
            else:
                values = (index, transaction["pembeli"], transaction["produk"], transaction["detail"], transaction["jumlah"], rupiah(transaction["total"]), rupiah(transaction["bayar"]), rupiah(transaction["kembalian"]))
            self.transaction_tree.insert("", "end", values=values)

    def linear_search_product(self):
        keyword = self.search_var.get().strip().lower()
        if keyword == "":
            showerror("Pencarian Kosong", "Masukkan kata kunci pencarian.")
            return
        found = [product for product in self.products if keyword in product["nama"].lower() or keyword in product["kode"].lower() or keyword in product["kategori"].lower()]
        self.load_products_to_tree(found)
        showinfo("Linear Search", f"Ditemukan {len(found)} produk." if found else "Produk tidak ditemukan.")

    def binary_search_product(self):
        keyword = self.search_var.get().strip().lower()
        if keyword == "":
            showerror("Pencarian Kosong", "Masukkan nama produk lengkap untuk Binary Search.")
            return
        sorted_products = self.bubble_sort(self.products.copy(), "nama", False)
        low, high, found = 0, len(sorted_products) - 1, None
        while low <= high:
            mid = (low + high) // 2
            name = sorted_products[mid]["nama"].lower()
            if name == keyword:
                found = sorted_products[mid]
                break
            if keyword < name:
                high = mid - 1
            else:
                low = mid + 1
        if found:
            self.load_products_to_tree([found])
            self.fill_product_form(found)
            showinfo("Binary Search", f"Produk ditemukan: {found['nama']}")
        else:
            showinfo("Binary Search", "Produk tidak ditemukan. Gunakan nama produk lengkap.")

    def bubble_sort(self, data, key, descending=False):
        for i in range(len(data)):
            for j in range(0, len(data) - i - 1):
                left = self.product_stock(data[j]) if key == "stok" else data[j][key]
                right = self.product_stock(data[j + 1]) if key == "stok" else data[j + 1][key]
                if isinstance(left, str):
                    left, right = left.lower(), right.lower()
                if (left < right and descending) or (left > right and not descending):
                    data[j], data[j + 1] = data[j + 1], data[j]
        return data

    def sort_product_name_ascending(self):
        self.load_products_to_tree(self.bubble_sort(self.products.copy(), "nama", False))

    def sort_product_price_ascending(self):
        self.load_products_to_tree(self.bubble_sort(self.products.copy(), "harga", False))

    def sort_product_price_descending(self):
        self.load_products_to_tree(self.bubble_sort(self.products.copy(), "harga", True))

    def sort_stock_ascending(self):
        self.load_products_to_tree(self.bubble_sort(self.products.copy(), "stok", False))

    def sort_stock_descending(self):
        self.load_products_to_tree(self.bubble_sort(self.products.copy(), "stok", True))

    def sort_transaction_total_ascending(self):
        self.transactions = self.bubble_sort(self.transactions.copy(), "total", False)
        self.refresh_transaction_tree()

    def sort_transaction_total_descending(self):
        self.transactions = self.bubble_sort(self.transactions.copy(), "total", True)
        self.refresh_transaction_tree()

    def reset_form(self):
        for var in [self.buyer_var, self.product_var, self.code_var, self.name_var, self.category_var, self.price_var, self.stock_var, self.size_var, self.color_var, self.pay_var]:
            var.set("")
        for var in self.option_vars.values():
            var.set("")
        self.qty_var.set("1")
        self.discount_var.set("0")
        self.total_var.set("Rp 0")
        self.change_var.set("Rp 0")
        self.selected_product = None
        self.load_products_to_tree(self.products)

    def clear_transactions(self):
        if not self.transactions:
            showinfo("Transaksi Kosong", "Belum ada transaksi yang perlu dihapus.")
            return
        if askyesno("Hapus Transaksi", "Hapus semua riwayat transaksi?"):
            self.transactions.clear()
            self.refresh_transaction_tree()

    def display_cover(self):
        self.image_canvas.delete("all")
        if os.path.exists(COVER_IMAGE):
            try:
                width, height = 220, 106
                image = Image.open(COVER_IMAGE).convert("RGBA")
                ratio = image.width / image.height
                target_ratio = width / height
                if ratio > target_ratio:
                    crop_width = int(image.height * target_ratio)
                    left = (image.width - crop_width) // 2
                    image = image.crop((left, 0, left + crop_width, image.height))
                else:
                    crop_height = int(image.width / target_ratio)
                    top = (image.height - crop_height) // 2
                    image = image.crop((0, top, image.width, top + crop_height))
                image = image.resize((width, height), Image.Resampling.LANCZOS)
                self.current_photo = ImageTk.PhotoImage(image)
                self.image_canvas.create_image(0, 0, image=self.current_photo, anchor="nw")
                self.image_canvas.create_rectangle(1, 1, width - 2, height - 2, outline=self.colors["accent_dark"], width=2)
            except Exception:
                self.draw_placeholder("Gambar tidak bisa dibuka")
        else:
            self.draw_placeholder("Cover belum tersedia")

    def draw_placeholder(self, note):
        self.image_canvas.create_rectangle(6, 6, 214, 100, fill=self.colors["soft"], outline=self.colors["accent_dark"], width=2)
        self.image_canvas.create_text(110, 38, text=CONFIG["app_name"].upper(), font=("Segoe UI", 12, "bold"), fill=self.colors["accent_dark"])
        self.image_canvas.create_text(110, 72, text=note, font=("Segoe UI", 8, "italic"), fill=self.colors["accent_dark"])

    def show_about(self):
        showinfo("Tentang Aplikasi", CONFIG["about"])

    def exit_app(self):
        if askyesno("Keluar Aplikasi", "Apakah kamu yakin ingin keluar aplikasi?"):
            self.window.destroy()


if __name__ == "__main__":
    window = tk.Tk()
    app = KasirApp(window)
    window.mainloop()
