import importlib.machinery,importlib.util, tempfile
from pathlib import Path
from unittest.mock import patch
import subprocess
here=Path(__file__).resolve().parent.parent
loader=importlib.machinery.SourceFileLoader('branding',str(here/'package/usr/sbin/grundschule-2ab-branding'))
spec=importlib.util.spec_from_loader(loader.name,loader);m=importlib.util.module_from_spec(spec);loader.exec_module(m)
with tempfile.TemporaryDirectory() as d:
    p=Path(d);m.ROOT=p/'state';m.GREETER=p/'greeter.conf';m.GRUB=p/'grub.cfg.d/91-test.cfg';m.GRUB_CONFIG=p/'grub.cfg';m.THEME=p/'custom';m.STOCK=p/'spinner';m.ASSETS=here/'package/usr/share/grundschule-2ab-branding';m.LOGIN_IMAGE=str(here/'package/usr/share/backgrounds/grundschule-2ab-login.jpg')
    m.GREETER.write_text('# preserve exactly\n[greeter]\nbackground=old\n[monitor: eDP-1]\nuser-background=true\n');old=m.GREETER.read_bytes()
    m.login_apply();assert 'font-name=DejaVu Sans 14' in m.GREETER.read_text();assert '[monitor: eDP-1]' in m.GREETER.read_text()
    try:m.login_apply();raise AssertionError('duplicate apply')
    except SystemExit:pass
    m.login_restore();assert m.GREETER.read_bytes()==old
    m.GREETER.unlink();m.login_apply();m.login_restore();assert not m.GREETER.exists()
    m.STOCK.mkdir();(m.STOCK/'spinner.plymouth').touch();(m.STOCK/'lock.png').touch();m.GRUB_CONFIG.touch()
    calls=[]
    def mock_run(*args,capture=False):
        calls.append(args)
        return 'spinner\n' if capture else ''
    with patch.object(m,'run',mock_run):
        m.boot_apply();assert (m.THEME/'lock.png').exists();assert (m.THEME/'watermark.png').exists();assert 'quiet splash' in m.GRUB.read_text();assert 'GRUB_TIMEOUT_STYLE=hidden' in m.GRUB.read_text()
        m.boot_refresh();assert 'GRUB_TIMEOUT=1' in m.GRUB.read_text()
        m.boot_restore();assert not m.THEME.exists() and not m.GRUB.exists()
        assert ('plymouth-set-default-theme','-R','grundschule-2ab') in calls
        assert ('plymouth-set-default-theme','-R','spinner') in calls
print('OK: Login backup/restore, boot staging/restore (mocked system commands)')
