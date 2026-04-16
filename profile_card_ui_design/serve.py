# serve.py
from livereload import Server

server = Server()
server.watch('*.html')
server.watch('*.css')
server.watch('*.js')
server.watch('*.json')
server.watch('images/*')
server.serve(root='.', port=8005, host='localhost')
