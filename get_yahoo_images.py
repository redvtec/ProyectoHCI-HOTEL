import urllib.request, re, urllib.parse

def get_image(query):
    url = "https://images.search.yahoo.com/search/images?p=" + urllib.parse.quote(query)
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        html = urllib.request.urlopen(req).read().decode('utf-8')
        match = re.search(r'imgurl=&quot;(http.*?)&quot;', html)
        if match: return match.group(1)
    except: pass
    return "NOT_FOUND"

print('h1_url = "' + get_image("Sofitel Legend Casco Viejo Panama") + '"')
print('h2_url = "' + get_image("Hotel La Compania Casco Antiguo Panama") + '"')
print('h3_url = "' + get_image("Nayara Bocas del Toro overwater panama") + '"')
print('h4_url = "' + get_image("Islas Secas Reserve panama resort") + '"')
print('h5_url = "' + get_image("The Santa Maria Hotel Panama Marriott") + '"')
print('h6_url = "' + get_image("American Trade Hotel Panama") + '"')
print('h7_url = "' + get_image("Buenaventura Golf Beach Resort Panama") + '"')
print('h8_url = "' + get_image("El Otro Lado Portobelo panama retreat") + '"')
print('h9_url = "' + get_image("Panamonte Inn Boquete Panama") + '"')
print('h10_url = "' + get_image("The Bristol Hotel Panama city") + '"')
print('h11_url = "' + get_image("Gran Oasis Azuero Cubita Chitre Panama") + '"')
print('h12_url = "' + get_image("Playa Blanca Resort Panama farallon") + '"')
print('h13_url = "' + get_image("Hotel Bambito Resort Chiriqui Panama") + '"')
print('h14_url = "' + get_image("Villa Caprichosa Taboga Panama") + '"')
print('h15_url = "' + get_image("Sweet Bocas Panama overwater") + '"')
print('h16_url = "' + get_image("Punta Caracol Acqua Lodge Bocas del Toro") + '"')
