# "gt0" şablonunu kurar: Supabase Auth'un kendi tabloları + oyunun public şeması
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ortak import *
K=os.environ['AUTH_KAYNAK'];ORN=os.environ['ORNEK_DB'] # Auth kaynak klasörü ve public şeması hazır yerel veritabanı
psql('postgres','drop database if exists gt0 with (force)')
if not psql('postgres',"select 1 from pg_roles where rolname='supabase_auth_admin'"):psql('postgres',"create user supabase_auth_admin noinherit createrole login password 'root'","alter user supabase_auth_admin set search_path='auth'")
psql('postgres','create database gt0');psql('gt0','create schema auth authorization supabase_auth_admin','grant create on database gt0 to supabase_auth_admin','grant usage on schema auth to anon,authenticated,service_role','grant usage on schema public to supabase_auth_admin')
r=subprocess.run([M+'auth','migrate'],cwd=K,env={**genv('gt0',9998),'GOTRUE_DB_MIGRATIONS_PATH':K+'/migrations'},capture_output=True,text=True);print('migrate',r.returncode,(r.stdout+r.stderr)[-500:])
d=subprocess.run('pg_dump -h '+A['host']+' -p '+str(A['port'])+' -U postgres --exclude-schema=auth '+ORN,shell=True,capture_output=True,text=True).stdout;d='\n'.join(x for x in d.split('\n') if not x.startswith('CREATE SCHEMA public'))
j=subprocess.run('pg_dump -h '+A['host']+' -p '+str(A['port'])+' -U postgres -s -n auth '+ORN,shell=True,capture_output=True,text=True).stdout
open(M+'gt_auth.sql','w').write(j);open(M+'gt0.sql','w').write(d)
psql('gt0',"create or replace function auth.jwt() returns jsonb language sql stable as $$ select coalesce(nullif(current_setting('request.jwt.claims',true),''),'{}')::jsonb $$",'grant execute on all functions in schema auth to anon,authenticated,service_role')
r=subprocess.run(['psql','-h',A['host'],'-p',str(A['port']),'-U','postgres','-X','-qAt','-d','gt0','-f',M+'gt0.sql'],capture_output=True,text=True);print('hatalar:',r.stderr[-1500:])
T_=[x for x in j.split('\n') if x.startswith('CREATE TRIGGER')];print(T_)
for x in T_:psql('gt0',x)
print(psql('gt0',"select count(*) from pg_proc where pronamespace='public'::regnamespace"),psql(ORN,"select count(*) from pg_proc where pronamespace='public'::regnamespace"),psql('gt0',"select count(*) from information_schema.columns where table_schema='auth' and table_name='users'"))

psql('gt0','truncate public.profiles cascade','alter table public.profiles drop constraint if exists profiles_id_fkey','alter table public.profiles add constraint profiles_id_fkey foreign key(id) references auth.users(id) on delete cascade')
