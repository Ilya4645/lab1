import requests
import matplotlib.pyplot as plt

base_url = 'https://pokeapi.co/api/v2/'
limit = 10
url = f'{base_url}pokemon?limit={limit}'

data = []
try:
    response = requests.get(url)
    if response.status_code == 200:
        results = response.json().get('results', [])

    for item in results:
        p_url = item.get('url')
        if not p_url:
            continue

        p_response = requests.get(p_url)
        if p_response.status_code == 200:
            p = p_response.json()

        stats = {st['stat']['name']: st['base_stat'] for st in p.get('stats', [])}


        pokemon = {
                'id': p.get('id'),
                'name': p.get('name'),
                'height': p.get('height'),
                'weight': p.get('weight'),
                'hp': stats.get('hp'),
                'attack': stats.get('attack'),
                'defense': stats.get('defense'),
                'base_experience': p.get('base_experience'),
                  }

        data.append(pokemon)

except requests.RequestException as e:
    print("Ошибка запроса:", e)

d_pltn = []
d_plth = []
d_plthp = []
d_plta = []
d_pltw = []
d_pltd = []
for d in data:
    print(d)
    d_pltn.append(d['name'])
    d_plth.append(d['height'])
    d_plta.append(d['attack'])
    d_plthp.append(d['hp'])
    d_pltw.append(d['weight'])
    d_pltd.append(d['defense'])

plt.plot(d_pltn, d_plth)
plt.xlabel('Name')
plt.ylabel('Height')
plt.title('Линейный график: Рост')
plt.show()

plt.bar(d_pltn, d_plta)
plt.xlabel('Name')
plt.ylabel('Attack')
plt.title('Столбчатая диаграмма: Атака')
plt.show()

plt.barh(d_pltn, d_pltd)
plt.xlabel('Defense')
plt.ylabel('Name')
plt.title('Горизонтальная столбчатая диаграмма: Защита')
plt.show()

plt.scatter(d_pltn, d_plthp)
plt.plot(d_pltn, d_plthp)
plt.xlabel('Name')
plt.ylabel('HP')
plt.title('Точечная диаграмма: Здоровье')
plt.show()

plt.step(d_pltn, d_pltw)
plt.xlabel('Name')
plt.ylabel('Weight')
plt.title('Ступенчатый график: Вес')
plt.show()


