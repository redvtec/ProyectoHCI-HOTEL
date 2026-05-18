import urllib.request, json
hotels = [
    "Sofitel Legend Casco Viejo", "Hotel La Compañia Panama", "Nayara Bocas del Toro",
    "Islas Secas Reserve", "Santa Maria Hotel Panama", "American Trade Hotel Panama",
    "Buenaventura Golf Beach Panama", "El Otro Lado Portobelo", "Panamonte Inn Boquete",
    "Bristol Hotel Panama", "Cubita Boutique Resort Chitre", "Playa Blanca Resort Panama",
    "Hotel Bambito Resort", "Villa Caprichosa Taboga", "Sweet Bocas Panama", "Punta Caracol Acqua Lodge"
]
for h in hotels:
    try:
        url = "https://en.wikipedia.org/w/api.php?action=query&format=json&prop=pageimages&generator=search&gsrsearch=" + urllib.parse.quote(h) + "&pithumbsize=800"
        req = urllib.request.urlopen(url)
        res = json.loads(req.read())
        pages = res['query']['pages']
        first_page = list(pages.values())[0]
        img = first_page.get('thumbnail', {}).get('source', '')
        print(f"{h}: {img}")
    except:
        print(f"{h}: NOT FOUND")
