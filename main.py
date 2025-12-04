from wsgiref.util import setup_testing_defaults
from wsgiref.simple_server import make_server
import time

def application(environ, start_response):
    status =  '200 OK'
    output = b'hello world!'

    response_headers = [
        ('Content-type', 'text/html'),
        #('Content-Length', str(len(output)))
    ]

    start_response(status, response_headers)
    
    #let URI = environ["REQUEST_URI"]
    #let query = environ["QUERY_STRING"]
    
    ret = "<h1>Welcome To My Website!</h1><p>Hi, stranger! Welcome to my website.</p><h3>The time now is:</h3><p>" + getTime() + "</p>"
    return [ret.encode("utf-8")]

def getTime():
    return time.ctime()
