import json,re,os,grp
from pathlib import Path
from urllib.parse import urlparse
PATH=Path('/etc/grundschule-2ab/site.json')
def load(path=PATH):
    if not path.is_file():return {}
    st=path.stat()
    if st.st_uid!=0 or st.st_mode & 0o022:return {}
    try:
        data=json.loads(path.read_text())
        if not isinstance(data,dict):return {}
        return data
    except (OSError,ValueError):return {}
def valid_room(value):
    if not isinstance(value,str) or not value:return False
    try:
        p=urlparse(value)
        return bool(p.scheme=='https' and p.hostname and not p.username and not p.password
                    and p.path.strip('/') and not p.query and not p.fragment
                    and not any(c.isspace() for c in value) and p.port in (None,443))
    except ValueError:return False
def authorized(config,groups=None):
    if groups is None:
        groups=set()
        for gid in set(os.getgroups()+[os.getgid()]):
            try:groups.add(grp.getgrgid(gid).gr_name)
            except KeyError:pass
    return any(isinstance(config.get(key),str) and config[key] in groups
               for key in ('teacher_group','it_group'))
