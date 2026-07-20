"""
Sample supplier texts — simulated messy, unstructured inputs
that mimic real-world B2B supplier descriptions.

Each entry represents a different product listing scraped from
an email, a web page, or a chat message.
"""

SAMPLE_SUPPLIER_TEXTS = [
    # 1 — Steel supplier from Mumbai
    (
        "We sell steel rods, min order 100, price 2500 rupees per ton. "
        "Contact: Rajesh, Mumbai. Grade: IS 2062. Delivery in 7 days."
    ),

    # 2 — Chemical supplier with mixed formatting
    (
        "SODIUM HYDROXIDE (caustic soda) available in bulk. "
        "Purity 98%, 50 kg bags. Rate: ₹45 per kg. MOQ 500 kg. "
        "Location: Ahmedabad, Gujarat. Call Mehul - 9876543210."
    ),

    # 3 — Textile supplier with informal language
    (
        "hi we have cotton fabric plain and printed both available "
        "rate is 120 rs per meter minimum 500 meters order karna hoga "
        "we are from surat contact ankit bhai"
    ),

    # 4 — Electronics components
    (
        "Capacitors — Ceramic, 100nF, 50V. Pack of 1000 pcs @ ₹0.50/pc. "
        "Also have resistors 10K ohm 1/4W. ₹0.20 each. "
        "Min order ₹5000. Based in Bangalore. Lead time: 3-5 days."
    ),

    # 5 — Agricultural products
    (
        "Fresh turmeric from Erode, Tamil Nadu. Current rate 8500 per quintal. "
        "Organic certified. Curcumin content 4.5%. "
        "Minimum 10 quintals. Transport arranged. Contact Murugan."
    ),

    # 6 — Packaging materials
    (
        "Corrugated boxes all sizes available. 3-ply and 5-ply. "
        "Price depends on size, starting ₹12 per box for 12x10x8 inch. "
        "MOQ: 1000 boxes. Pune based manufacturer. GST billing available."
    ),

    # 7 — Industrial lubricants
    (
        "Engine oil SAE 15W40 API CI-4. 210L barrel — ₹18,500. "
        "Also have hydraulic oil AW68 at ₹16,000/barrel. "
        "Delivery anywhere in Maharashtra. Bharat Petroleum authorized distributor."
    ),

    # 8 — Extremely messy / minimal info
    (
        "copper wire available cheap rate contact me 9988776655 delhi"
    ),

    # 9 — Multi-product listing
    (
        "We supply:\n"
        "1) PVC pipes 1 inch - Rs.85/meter\n"
        "2) PVC pipes 2 inch - Rs.140/meter\n"
        "3) PVC fittings (elbows, tees) - Rs.15 each\n"
        "Minimum order Rs.25000. Factory in Rajkot."
    ),

    # 10 — Formal but dense
    (
        "M/s Gupta Enterprises, Kanpur — Manufacturer of leather goods. "
        "Product: Genuine leather belts (buffalo hide). Width: 35mm. "
        "Colors: Black, Brown, Tan. MOQ: 200 pcs. "
        "Ex-factory price: ₹180 per piece. FOB available for export orders. "
        "MSME registered. Contact: Amit Gupta, +91-512-XXXXXXX."
    ),
]
