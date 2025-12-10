import json
import matplotlib.pyplot as plt
import numpy as np
import folium

#Parte 1 del compito:
with open("meteorites.json", "r") as file:
    s = json.loads(file.read())

print("I numeri dei meteoriti sono: ", len(s))
print("I dati disponibili sono: ", s[0].keys())
print(s[0])
print(s[1])
print(s[2])
print(s[3])
print(s[4])


#Parte 2 del compito:
masse = [float(item['mass']) for item in s if item.get('mass')]
anni = [item['year'] for item in s if item.get('year')]

plt.figure(figsize=(10, 6))
plt.hist(masse, bins=20, edgecolor='black', log=True)
plt.xlabel("Massa (g)")
plt.ylabel("Frequenza (Scala Logaritmica)")
plt.title("Distribuzione delle Masse dei Meteoriti")
plt.show()

plt.figure(figsize=(10, 6))
plt.hist(masse, bins=50, edgecolor='black', log=True)
plt.xlabel("Massa (g)")
plt.ylabel("Frequenza (Scala Logaritmica)")
plt.title("Distribuzione delle Masse dei Meteoriti")
plt.show()

plt.figure(figsize=(10, 6))
plt.hist(masse, bins=100, edgecolor='black', log=True)
plt.xlabel("Massa (g)")
plt.ylabel("Frequenza (Scala Logaritmica)")
plt.title("Distribuzione delle Masse dei Meteoriti")
plt.show()

plt.figure(figsize=(10, 6))
plt.hist(masse, bins=20, edgecolor='black')
plt.xlabel("Massa (g)")
plt.ylabel("Frequenza (Scala Logaritmica)")
plt.title("Distribuzione delle Masse dei Meteoriti")
plt.show()


#Parte 3 del compito:


m = folium.Map(location=(20.593684, 78.96288), zoom_start=2)

for item in s:
    if item.get('lat') and item.get('long') and item.get('name'):
        try:
            lat = float(item['lat'])
            lon = float(item['long'])
            if not np.isnan(lat) and not np.isnan(lon):
                folium.Marker([lat, lon], popup=item['name']).add_to(m)
        except:
            pass


m.save("meteorites.html")

from folium.plugins import HeatMap


m_heat = folium.Map(location=[20, 0], zoom_start=2)

heat = []

for item in s:
    if item.get('lat') and item.get('long'):
        try:
            lat = float(item['lat'])
            lon = float(item['long'])
            if not np.isnan(lat) and not np.isnan(lon):
                heat.append([lat, lon])
        except:
            pass

HeatMap(heat, radius=8, blur=10, max_zoom=1).add_to(m_heat)
m_heat.save("meteorites_heatmap.html")

print("meteorites_heatmap.html")
