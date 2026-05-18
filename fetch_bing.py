import urllib.request, re, json
hotels = [
    "Sofitel Legend Casco Viejo Panama pool", "Hotel La Compañia Panama courtyard", 
    "Nayara Bocas del Toro overwater", "Islas Secas Reserve lodge", 
    "Santa Maria Hotel Panama", "American Trade Hotel Panama lobby",
    "Buenaventura Golf Beach Panama", "El Otro Lado Portobelo panama", 
    "Panamonte Inn Boquete", "Bristol Hotel Panama", 
    "Cubita Boutique Resort Chitre", "Playa Blanca Resort Panama pool",
    "Hotel Bambito Resort Chiriqui", "Villa Caprichosa Taboga", 
    "Sweet Bocas Panama", "Punta Caracol Acqua Lodge"
]
urls = []
for h in hotels:
    try:
        url = "https://html.duckduckgo.com/html/?q=" + urllib.parse.quote(h)
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        html = urllib.request.urlopen(req).read().decode('utf-8')
        # We can't easily get image search from DDG HTML, let's try scraping images from booking.com directly...
    except Exception as e:
        pass
