from duckduckgo_search import DDGS
import json

hotels = [
    "Sofitel Legend Casco Viejo", "Hotel La Compañia Panama", "Nayara Bocas del Toro",
    "Islas Secas Reserve", "Santa Maria Hotel Panama", "American Trade Hotel Panama",
    "Buenaventura Golf Beach Panama", "El Otro Lado Portobelo", "Panamonte Inn Boquete",
    "Bristol Hotel Panama", "Cubita Boutique Resort Chitre", "Playa Blanca Resort Panama",
    "Hotel Bambito Resort", "Villa Caprichosa Taboga", "Sweet Bocas Panama", "Punta Caracol Acqua Lodge"
]

results = {}
with DDGS() as ddgs:
    for h in hotels:
        try:
            res = list(ddgs.images(h, max_results=1))
            if res:
                results[h] = res[0]['image']
            else:
                results[h] = "NOT_FOUND"
        except Exception as e:
            results[h] = str(e)

print(json.dumps(results, indent=2))
