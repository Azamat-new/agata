import http.server
import json
import urllib.parse
import os

if not os.path.exists('data/database.json'):
    database = [
        {"id":1,"name":"Солнышко","address":"6-й мкр, 15","lat":42.875,"lon":74.588,"price":8000,"age":"2-6 лет","phone":"+996 555 111222","desc":"Тёплые полы, логопед.","rating":4.8},
        {"id":2,"name":"Ак-Шумкар","address":"7-й мкр, 28","lat":42.878,"lon":74.592,"price":10000,"age":"1.5-5 лет","phone":"+996 700 333444","desc":"Английский, бассейн.","rating":4.5},
        {"id":3,"name":"Балапан","address":"Джал, 45","lat":42.87,"lon":74.575,"price":6500,"age":"2-7 лет","phone":"+996 770 555666","desc":"Площадка, продлёнка.","rating":4.2},
        {"id":4,"name":"Эрудит","address":"Восток-5","lat":42.882,"lon":74.6,"price":12000,"age":"1-6 лет","phone":"+996 558 777888","desc":"VIP, Монтессори.","rating":4.9},
        {"id":5,"name":"Келечек","address":"Кок-Жар","lat":42.865,"lon":74.56,"price":7000,"age":"2-5 лет","phone":"+996 701 999000","desc":"Семейный.","rating":4.0}
    ]
    with open('data/database.json','w') as f:
        json.dump(database,f)

if not os.path.exists('data/users.json'):
    with open('data/users.json','w') as f:
        json.dump([],f)

class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        path=self.path.split('?')[0]
        if path=='/api/sadiki':
            with open('data/database.json') as f:
                data=json.load(f)
            self.send_response(200)
            self.send_header('Content-type','application/json')
            self.end_headers()
            self.wfile.write(json.dumps(data).encode())
            return
        pages={'/':'templates/index.html','/login':'templates/login.html','/register':'templates/register.html','/about':'templates/about.html','/contacts':'templates/contacts.html','/static/style.css':'static/style.css','/static/script.js':'static/script.js'}
        if path in pages:
            ct='text/html'
            if path.endswith('.css'): ct='text/css'
            elif path.endswith('.js'): ct='text/javascript'
            with open(pages[path]) as f:
                content=f.read()
            self.send_response(200)
            self.send_header('Content-type',ct)
            self.end_headers()
            self.wfile.write(content.encode())
        else:
            self.send_error(404)
    def do_POST(self):
        self.send_response(302)
        self.send_header('Location','/')
        self.end_headers()

print('http://localhost:8000')
http.server.HTTPServer(('',8000),Handler).serve_forever()