from http.server import *

Teikums = [b""" """, b""" """, b""" """, b""" """, b""" """, b""" """, b""" """, b""" """, b""" """, b""" """, b""" """]
line = 0
class Resp(BaseHTTPRequestHandler):
    def do_GET(self):
        global Teikums
        Result = ""
        EncodedRes = b""" """
        for i in range(len(Teikums)-1):
            Result = Result + str(i+1) + ": " + str(Teikums[i])[2:-1] + '<br>'

        EncodedRes = Result.encode()

        self.wfile.write(b"""HTTP/1.1 200 OK
Content-Type: text/html
Location: localhost:8000

<html>
<head><title> Centralizetais zinu centra projekts</title></head>
<body> <p style="font-size: 50px;">""" + EncodedRes + b"""</body>
</html>
""")
    def do_POST(self):
        global Teikums, line
        # 1. Get content length (how many bytes to read)
        content_length = int(self.headers['Content-Length'])
        
        # 2. Read raw body
        Teikums[line] = self.rfile.read(content_length)
        
        print(Teikums[line])

        if line >= 10:
            line = line - 1
            Teikums.pop(0)
            Teikums.append(b""" """)
        else:
            line = line + 1

        print("Raw body:", Teikums[:-1])

        # 3. Send response
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"POST received")


def run(server_class=HTTPServer, handler_class=BaseHTTPRequestHandler):
    server_address = ('', 8000)
    httpd = server_class(server_address, handler_class)
    httpd.serve_forever()

run(HTTPServer, Resp)