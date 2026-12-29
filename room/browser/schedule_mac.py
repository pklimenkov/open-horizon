"""Install or remove the opt-in user job, using a dedicated Firefox installation."""
import os
from pathlib import Path
import plistlib
import subprocess
import sys

LABEL='com.indigo-dev.open-horizon-web'
ROOT=Path(__file__).resolve().parent
TARGET=Path.home()/'Library'/'LaunchAgents'/(LABEL+'.plist')
DOMAIN='gui/'+str(os.getuid())

def plist():
    executable=Path(sys.executable).absolute()
    browsers=Path(os.environ['PLAYWRIGHT_BROWSERS_PATH']).resolve()
    if not browsers.is_dir() or str(browsers).startswith(('/tmp/','/private/tmp/')):
        raise ValueError('Use a persistent private installation')
    from playwright.sync_api import sync_playwright
    with sync_playwright() as runtime:
        if not Path(runtime.firefox.executable_path).is_file():
            raise ValueError('Missing Firefox')
    return dict(Label=LABEL,ProgramArguments=[str(executable),'-B',str(ROOT/'bridge.py'),'Alice','GigaChat'],
                WorkingDirectory=str(ROOT),ProcessType='Background',StartInterval=3600,
                EnvironmentVariables=dict(OH_LOCAL='1',OH_ROOM_HOST=os.environ.get('OH_ROOM_HOST','oh-room'),
                 PLAYWRIGHT_BROWSERS_PATH=str(browsers),PATH='/usr/bin:/bin:/usr/sbin:/sbin'),
                StandardOutPath='/dev/null',StandardErrorPath='/dev/null')

if __name__=='__main__':
    os.umask(0o077)
    if sys.argv[1:]==['install']:
        data=plist()
        TARGET.parent.mkdir(exist_ok=True,parents=True)
        with TARGET.open('xb') as f:
            plistlib.dump(data,f)
        subprocess.run(['launchctl','bootstrap',DOMAIN,str(TARGET)],check=True)
    elif sys.argv[1:]==['remove']:
        subprocess.run(['launchctl','bootout',DOMAIN+'/'+LABEL],check=True)
        TARGET.unlink()
    else:
        sys.exit('install | remove')
