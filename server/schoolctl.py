#!/usr/bin/env python3
"""Small administrative wrapper around the upstream IPA CLI; uses current Kerberos ticket."""
import argparse,re,subprocess
def name(s):
    if not re.fullmatch(r'[a-z][a-z0-9-]{0,20}',s):
        raise argparse.ArgumentTypeError('Nur Kleinbuchstaben, Zahlen, Bindestrich; max. 21 Zeichen')
    return s
def ipa(*args):
    subprocess.run(['ipa',*args],check=True)
def ensure(kind,n,*args):
    check=subprocess.run(['ipa',kind+'-show',n],capture_output=True,text=True)
    if check.returncode==0:return
    # Do not silently treat an API/auth failure as success: add must return success.
    ipa(kind+'-add',n,*args)
def groups(s):
    return [f'gs-{s}-{x}' for x in ('students','teachers','it')]
def bootstrap(s):
    for group in groups(s):ensure('group',group,'--desc=GrundSchule-2AB '+group)
    ensure('hostgroup',f'gs-{s}-clients','--desc=GrundSchule-2AB Clients')
    # Deliberately do not modify global allow_all HBAC or existing sudo rules.
    rule=f'gs-{s}-teacher-printer'
    cmd='/usr/sbin/grundschule-2ab-teacherctl printer-restart'
    ensure('sudocmd',cmd,'--desc=GrundSchule-2AB Druckerdienst neu starten')
    ensure('sudorule',rule,'--desc=GrundSchule-2AB Lehrerrechte')
    ipa('sudorule-add-user',rule,'--groups='+groups(s)[1])
    ipa('sudorule-add-host',rule,'--hostgroups=gs-'+s+'-clients')
    ipa('sudorule-add-allow-command',rule,'--sudocmds='+cmd)
def main():
    parser=argparse.ArgumentParser()
    sub=parser.add_subparsers(dest='command',required=True)
    b=sub.add_parser('bootstrap');b.add_argument('school',type=name)
    c=sub.add_parser('class-add');c.add_argument('school',type=name);c.add_argument('class_id',type=name)
    u=sub.add_parser('member-add');u.add_argument('school',type=name);u.add_argument('role',choices=['students','teachers','it']);u.add_argument('username',type=name)
    h=sub.add_parser('host-add');h.add_argument('school',type=name);h.add_argument('fqdn')
    a=parser.parse_args()
    subprocess.run(['klist','-s'],check=True)
    if a.command=='bootstrap':bootstrap(a.school)
    elif a.command=='class-add':ensure('group',f'gs-{a.school}-class-{a.class_id}','--desc=Klasse')
    elif a.command=='member-add':ipa('group-add-member',f'gs-{a.school}-{a.role}','--users='+a.username)
    else:
        if not re.fullmatch(r'[a-zA-Z0-9][a-zA-Z0-9.-]+\.[a-zA-Z]{2,}',a.fqdn):raise SystemExit('Ungültiger FQDN')
        ipa('hostgroup-add-member',f'gs-{a.school}-clients','--hosts='+a.fqdn)
if __name__=='__main__':main()
