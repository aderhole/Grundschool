#!/usr/bin/env python3
"""Check essential deployment settings without printing credentials."""
import sys
from pathlib import Path
from urllib.parse import urlparse
def check(path):
    data={}
    for line in path.read_text().splitlines():
        if line.strip() and not line.lstrip().startswith('#') and '=' in line:
            key,val=line.split('=',1);data[key.strip()]=val.strip().strip('"').strip("'")
    errors=[]
    for key,value in {'ENABLE_AUTH':'1','ENABLE_GUESTS':'0','AUTH_TYPE':'ldap','LDAP_TLS_CHECK_PEER':'1'}.items():
        if data.get(key)!=value:errors.append(key+' must be '+value)
    for k,scheme in [('PUBLIC_URL','https'),('LDAP_URL','ldaps')]:
        try:
            u=urlparse(data.get(k,''))
            if u.scheme!=scheme or not u.hostname or u.username or u.password or u.hostname.endswith('.invalid'): errors.append(k+' must be a real trusted '+scheme+' URL')
        except ValueError:errors.append(k+' invalid')
    for key in ('LDAP_BASE','LDAP_FILTER','LDAP_BINDDN','LDAP_BINDPW','LDAP_TLS_CACERT_FILE'):
        val=data.get(key,'')
        if not val or 'REPLACE_' in val:errors.append(key+' missing or placeholder')
    if path.stat().st_mode & 0o077:errors.append('.env permissions must be 0600')
    if errors:raise SystemExit('\n'.join(errors))
    print('Grundlegende LDAP/TLS-Konfiguration vorhanden; Raumrechte und Netzwerkzugriff separat prüfen.')
if __name__=='__main__':
    if len(sys.argv)!=2:raise SystemExit('check-meeting.py /path/to/.env')
    check(Path(sys.argv[1]))
