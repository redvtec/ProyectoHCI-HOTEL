import urllib.request, re

hotels = [
    ("Sofitel Legend Casco Viejo", "https://www.booking.com/hotel/pa/sofitel-legend-casco-viejo-panama-city.es.html"),
    ("Hotel La Compañia", "https://www.booking.com/hotel/pa/la-compania.es.html"),
    ("Nayara Bocas del Toro", "https://www.booking.com/hotel/pa/nayara-bocas-del-toro.es.html"),
    ("Islas Secas", "https://www.booking.com/hotel/pa/islas-secas.es.html"),
    ("The Santa Maria", "https://www.booking.com/hotel/pa/the-santa-maria-a-luxury-collection-resort-golf.es.html"),
    ("American Trade Hotel", "https://www.booking.com/hotel/pa/american-trade.es.html"),
    ("Buenaventura", "https://www.booking.com/hotel/pa/the-buenaventura-golf-beach-resort-panama.es.html"),
    ("El Otro Lado", "https://www.booking.com/hotel/pa/el-otro-lado.es.html"),
    ("The Panamonte", "https://www.booking.com/hotel/pa/the-panamonte-inn-spa.es.html"),
    ("The Bristol", "https://www.booking.com/hotel/pa/the-bristol-panama.es.html"),
    ("Gran Oasis Azuero", "https://www.booking.com/hotel/pa/cubita-boutique-resort-amp-spa.es.html"), # Cubita as proxy
    ("Playa Blanca", "https://www.booking.com/hotel/pa/playa-blanca-resort.es.html"),
    ("Hotel Bambito", "https://www.booking.com/hotel/pa/bambito-resort.es.html"),
    ("Villa Caprichosa", "https://www.booking.com/hotel/pa/villa-caprichosa.es.html"),
    ("Punta Caracol", "https://www.booking.com/hotel/pa/punta-caracol-acqua-lodge.es.html")
]

req_headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}

for name, url in hotels:
    try:
        req = urllib.request.Request(url, headers=req_headers)
        html = urllib.request.urlopen(req).read().decode('utf-8', errors='ignore')
        match = re.search(r'<meta property="og:image" content="(.*?)"', html)
        if match:
            print(f'"{name}": "{match.group(1)}",')
        else:
            print(f'"{name}": "NOT_FOUND",')
    except Exception as e:
        print(f'"{name}": "ERROR",')
