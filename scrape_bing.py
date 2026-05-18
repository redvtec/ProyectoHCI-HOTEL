import requests, re
from bs4 import BeautifulSoup

def get_img(q):
    url = f"https://www.bing.com/images/search?q={q.replace(' ', '+')}&form=HDRSC2"
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
    try:
        r = requests.get(url, headers=headers)
        m = re.search(r'murl&quot;:&quot;(http.*?)&quot;', r.text)
        if m: return m.group(1)
    except: pass
    return "https://images.unsplash.com/photo-1542314831-c6a4d4598eb7?auto=format&fit=crop&w=800"

print('h1_url = "' + get_img("Sofitel Legend Casco Viejo Panama exterior") + '"')
print('h2_url = "' + get_img("Hotel La Compania Casco Antiguo Panama Hyatt") + '"')
print('h3_url = "' + get_img("Nayara Bocas del Toro overwater") + '"')
print('h4_url = "' + get_img("Islas Secas Reserve panama lodge") + '"')
print('h5_url = "' + get_img("The Santa Maria Hotel Panama Marriott") + '"')
print('h6_url = "' + get_img("American Trade Hotel Panama") + '"')
print('h7_url = "' + get_img("Buenaventura Golf Beach Resort Panama") + '"')
print('h8_url = "' + get_img("El Otro Lado Portobelo panama retreat") + '"')
print('h9_url = "' + get_img("Panamonte Inn Boquete Panama") + '"')
print('h10_url = "' + get_img("The Bristol Hotel Panama city") + '"')
print('h11_url = "' + get_img("Cubita Boutique Resort Chitre Panama") + '"')
print('h12_url = "' + get_img("Playa Blanca Resort Panama farallon pool") + '"')
print('h13_url = "' + get_img("Hotel Bambito Resort Chiriqui Panama") + '"')
print('h14_url = "' + get_img("Villa Caprichosa Taboga Panama") + '"')
print('h15_url = "' + get_img("Sweet Bocas Panama overwater") + '"')
print('h16_url = "' + get_img("Punta Caracol Acqua Lodge Bocas del Toro") + '"')
