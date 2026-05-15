import http.server
import json
import urllib.parse
import os

os.makedirs('data', exist_ok=True)

if not os.path.exists('data/database.json'):
    database = [
        {"id":1,"name":"Солнышко","address":"6-й мкр, 15","lat":42.875,"lon":74.588,"price":8000,"age":"2-6 лет","phone":"+996 555 111222","desc":"Тёплые полы, логопед.","rating":4.8,"free":3,"photo":"https://images.unsplash.com/photo-1580582932707-520aed937b7b?w=400","conditions":"✅ Видеонаблюдение ✅ Логопед ✅ Тёплые полы ✅ Прогулки","reviews":[{"name":"Айгуль","text":"Хороший садик!","rating":5}]},
        {"id":2,"name":"Ак-Шумкар","address":"7-й мкр, 28","lat":42.878,"lon":74.592,"price":10000,"age":"1.5-5 лет","phone":"+996 700 333444","desc":"Английский, бассейн.","rating":4.5,"free":5,"photo":"https://images.unsplash.com/photo-1600047509358-9dc75507daeb?w=400","conditions":"✅ Английский ✅ Бассейн ✅ Питание 3 раза","reviews":[{"name":"Нурлан","text":"Супер!","rating":5}]},
        {"id":3,"name":"Балапан","address":"Джал, Айтматова 45","lat":42.87,"lon":74.575,"price":6500,"age":"2-7 лет","phone":"+996 770 555666","desc":"Площадка, продлёнка.","rating":4.2,"free":2,"photo":"https://images.unsplash.com/photo-1497366216548-37526070297c?w=400","conditions":"✅ Площадка ✅ Продлёнка ✅ Подготовка к школе","reviews":[{"name":"Айдай","text":"Близко.","rating":4}]},
        {"id":4,"name":"Эрудит","address":"Восток-5, Чуй 102","lat":42.882,"lon":74.6,"price":12000,"age":"1-6 лет","phone":"+996 558 777888","desc":"VIP, Монтессори.","rating":4.9,"free":2,"photo":"https://images.unsplash.com/photo-1587654780291-39c9404d746b?w=400","conditions":"✅ Камеры ✅ Монтессори ✅ Шведский стол","reviews":[{"name":"Эркин","text":"Лучший!","rating":5}]},
        {"id":5,"name":"Келечек","address":"Кок-Жар, Юнусалиева 8","lat":42.865,"lon":74.56,"price":7000,"age":"2-5 лет","phone":"+996 701 999000","desc":"Семейный, до 10 детей.","rating":4.0,"free":4,"photo":"https://images.unsplash.com/photo-1497366811353-6870744d04b2?w=400","conditions":"✅ Домашняя кухня ✅ Мини-группа ✅ Парк рядом","reviews":[{"name":"Гульнара","text":"Уютно.","rating":4}]}
    ]
    with open('data/database.json','w', encoding='utf-8') as f:
        json.dump(database, f, ensure_ascii=False)

if not os.path.exists('data/users.json'):
    with open('data/users.json','w') as f:
        json.dump([],f)

class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        path=self.path.split('?')[0]
        if path=='/api/sadiki':
            with open('data/database.json', encoding='utf-8') as f:
                data=json.load(f)
            self.send_response(200)
            self.send_header('Content-type','application/json; charset=utf-8')
            self.end_headers()
            self.wfile.write(json.dumps(data, ensure_ascii=False).encode('utf-8'))
            return
        pages={'/':'templates/index.html','/login':'templates/login.html','/register':'templates/register.html','/about':'templates/about.html','/contacts':'templates/contacts.html','/static/style.css':'static/style.css','/static/script.js':'static/script.js'}
        if path in pages:
            ct='text/html; charset=utf-8'
            if path.endswith('.css'): ct='text/css; charset=utf-8'
            elif path.endswith('.js'): ct='text/javascript; charset=utf-8'
            with open(pages[path], encoding='utf-8') as f:
                content=f.read()
            self.send_response(200)
            self.send_header('Content-type',ct)
            self.end_headers()
            self.wfile.write(content.encode('utf-8'))
        else:
            self.send_error(404)
    def do_POST(self):
        self.send_response(302)
        self.send_header('Location','/')
        self.end_headers()

port = int(os.environ.get('PORT', 8000))
print(f'http://localhost:{port}')
http.server.HTTPServer(('', port), Handler).serve_forever()
