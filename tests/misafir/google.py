# Yerel sahte Google: Auth'un Google'a giden bağlantısı bu bilgisayardaki sunucuya yönlenir (yalnızca o süreç için)
from ortak import *
import ssl,socket,datetime,socketserver,secrets
from cryptography import x509
from cryptography.x509.oid import NameOID
from cryptography.hazmat.primitives import hashes,serialization as sz
from cryptography.hazmat.primitives.asymmetric import rsa,padding
CID='deneme.apps.googleusercontent.com'
class Google:
    def __init__(s):
        s.k=rsa.generate_private_key(65537,2048);ad=x509.Name([x509.NameAttribute(NameOID.COMMON_NAME,'yerel deneme')]);n=datetime.datetime(2026,1,1)
        c=x509.CertificateBuilder().subject_name(ad).issuer_name(ad).public_key(s.k.public_key()).serial_number(7).not_valid_before(n).not_valid_after(datetime.datetime(2028,1,1)).add_extension(x509.SubjectAlternativeName([x509.DNSName(x) for x in('accounts.google.com','oauth2.googleapis.com','www.googleapis.com','openidconnect.googleapis.com')]),False).add_extension(x509.BasicConstraints(True,None),True).sign(s.k,hashes.SHA256())
        d=M+'gg%d/'%os.getpid();os.makedirs(d,exist_ok=True);s.ca=d+'ca.pem';open(s.ca,'wb').write(c.public_bytes(sz.Encoding.PEM));open(d+'k.pem','wb').write(s.k.private_bytes(sz.Encoding.PEM,sz.PrivateFormat.PKCS8,sz.NoEncryption()));s.kod={}
        N=s.k.public_key().public_numbers();i6=lambda v:b6(v.to_bytes((v.bit_length()+7)//8,'big'))
        class H(BaseHTTPRequestHandler):
            protocol_version='HTTP/1.1'
            def log_message(h,*a):pass
            def y(h,b):d=json.dumps(b).encode();h.send_response(200);h.send_header('content-type','application/json');h.send_header('content-length',str(len(d)));h.end_headers();h.wfile.write(d)
            def do_GET(h):
                if 'openid-configuration' in h.path:return h.y({'issuer':'https://accounts.google.com','authorization_endpoint':'https://accounts.google.com/o/oauth2/v2/auth','token_endpoint':'https://oauth2.googleapis.com/token','jwks_uri':'https://www.googleapis.com/oauth2/v3/certs','userinfo_endpoint':'https://openidconnect.googleapis.com/v1/userinfo','id_token_signing_alg_values_supported':['RS256'],'response_types_supported':['code'],'subject_types_supported':['public']})
                h.y({'keys':[{'kty':'RSA','alg':'RS256','use':'sig','kid':'k1','n':i6(N.n),'e':i6(N.e)}]})
            def do_POST(h):
                q=dict(up.parse_qsl(h.rfile.read(int(h.headers['content-length'])).decode()));h.y({'access_token':'a','token_type':'Bearer','expires_in':3600,'id_token':s.jeton(q['code'])})
        t=ThreadingHTTPServer(('127.0.0.1',0),H);x=ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER);x.load_cert_chain(s.ca,d+'k.pem');t.socket=x.wrap_socket(t.socket,server_side=True);threading.Thread(target=t.serve_forever,daemon=True).start();tp=t.server_port
        class V(socketserver.StreamRequestHandler):
            def handle(h):
                h.rfile.readline()
                while h.rfile.readline().strip():pass
                u=socket.create_connection(('127.0.0.1',tp));h.wfile.write(b'HTTP/1.1 200 OK\r\n\r\n')
                def p(a,b):
                    try:
                        while (z:=a.recv(65536)):b.sendall(z)
                    except OSError:pass
                    for w in(a,b):
                        try:w.shutdown(2)
                        except OSError:pass
                threading.Thread(target=p,args=(u,h.connection),daemon=True).start();p(h.connection,u)
        class SV(socketserver.ThreadingTCPServer):daemon_threads=True;request_queue_size=512
        v=SV(('127.0.0.1',0),V);threading.Thread(target=v.serve_forever,daemon=True).start()
        s.env=dict(HTTPS_PROXY='http://127.0.0.1:%d'%v.server_address[1],SSL_CERT_FILE=s.ca,GOTRUE_EXTERNAL_GOOGLE_ENABLED='true',GOTRUE_EXTERNAL_GOOGLE_CLIENT_ID=CID,GOTRUE_EXTERNAL_GOOGLE_SECRET='x',GOTRUE_EXTERNAL_GOOGLE_REDIRECT_URI='http://127.0.0.1/callback',GOTRUE_SECURITY_MANUAL_LINKING_ENABLED='true',GOTRUE_RATE_LIMIT_EMAIL_SENT='100000')
    def jeton(s,kim,nonce=None):
        n=int(time.time());b={'iss':'https://accounts.google.com','aud':CID,'azp':CID,'sub':str(int(hashlib.sha256(kim.encode()).hexdigest()[:15],16)),'email':kim+'@gmail.example','email_verified':True,'name':kim,'iat':n,'exp':n+3600}
        if nonce:b['nonce']=hashlib.sha256(nonce.encode()).hexdigest()
        h=b6(b'{"alg":"RS256","kid":"k1","typ":"JWT"}')+'.'+b6(json.dumps(b).encode());return h+'.'+b6(s.k.sign(h.encode(),padding.PKCS1v15(),hashes.SHA256()))
class U:
    # oyuncunun doğrudan Auth'a yaptığı istekler
    def __init__(s,o,g):s.o,s.g=o,g
    def c(s,m,p,b=None,t=None):
        c=http.client.HTTPConnection('127.0.0.1',s.o.GP,timeout=60);c.request(m,p,json.dumps(b) if b is not None else None,dict({'content-type':'application/json'},**({'authorization':'Bearer '+t} if t else {})));r=c.getresponse();d=r.read();c.close()
        try:j=json.loads(d)
        except Exception:j={}
        return r.status,j,r.getheader('location') or ''
    def gjet(s,kim,link=None):n='n'+secrets.token_hex(8);return s.c('POST','/token?grant_type=id_token',dict({'provider':'google','id_token':s.g.jeton(kim,n),'nonce':n},**({'link_identity':True} if link else {})),link)
    def gyon(s,kim,link=None):
        if link:l=s.c('GET','/user/identities/authorize?provider=google&skip_http_redirect=true',t=link)[1]['url']
        else:l=s.c('GET','/authorize?provider=google')[2]
        st=dict(up.parse_qsl(up.urlparse(l).query))['state'];r=s.c('GET','/callback?'+up.urlencode({'code':kim,'state':st}));f=dict(up.parse_qsl(up.urlparse(r[2]).fragment));return (200 if 'access_token' in f else r[0],f if f else dict(up.parse_qsl(up.urlparse(r[2]).query)),r[2])
    def gir(s,e,p='parola-123'):return s.c('POST','/token?grant_type=password',{'email':e,'password':p})
mep=lambda n:'m-'+n.lower().encode().hex()+'@misafir.fetiharenasi.app'
uid=lambda t:json.loads(base64.urlsafe_b64decode(t.split('.')[1]+'=='))['sub']
