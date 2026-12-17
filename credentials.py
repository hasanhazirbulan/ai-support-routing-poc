"""Private macOS prompts. Never pass a credential as a command argument."""
import subprocess
from keyring.backends.macOS import Keyring

def credentials(setup=False):
    vault = Keyring()
    keys = {}
    for provider in ('OpenAI','Claude'):
        service = 'AlderLane.' + provider
        value = vault.get_password(service, 'benchmark')
        if setup and not value:
            script = f'''display dialog "Alder Lane • Paste your {provider} API key to save it in macOS Keychain. Cancel to stop." default answer "" with hidden answer with title "Private benchmark setup"
return text returned of result'''
            result = subprocess.run(['osascript','-e',script],capture_output=True,text=True)
            value = result.stdout.strip()
            if result.returncode or not value:
                raise SystemExit('Setup cancelled.')
            if not value.startswith('sk-') or any(c.isspace() for c in value):
                raise SystemExit('Unexpected key format. Please retry.')
            vault.set_password(service,'benchmark',value)
        if not value:
            raise SystemExit(f'{provider} key missing. Run credentials.py first.')
        keys[provider.upper()+'_API_KEY'] = value
    return keys

if __name__ == '__main__':
    credentials(True)
    print('Both keys are stored in macOS Keychain.')
