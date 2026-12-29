"""Build public rule-only fragments. No secrets or device profiles are inputs."""
import argparse
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
SURGE = 'Surge/Surge 3/Provider/'
CLASH = 'Clash/Provider/'
GITHUB = 'https://raw.githubusercontent.com/'
OWN = GITHUB + 'caoool/Rules/main/'
SUKKA = GITHUB + 'SukkaLab/ruleset.skk.moe/master/'
ASN = GITHUB + 'VirgilClyne/GetSomeFries/main/ruleset/ASN.China'
NSFW = GITHUB + 'tanmoumou252/NSFWruleset/main/NSFW'
UPSTREAM = GITHUB + 'dler-io/Rules/main/'
INTERVAL = 86400
GROUPED = ('YouTube', 'Asian TV', 'Global TV', 'CN Mainland TV', 'Apple TV')
MEDIA = ('Netflix', 'Disney Plus', 'Spotify', 'Max')
PAIRS = ('Direct Priority', 'Proxy Priority', 'Siri', 'Domestic Geo')
# id, policy, inspect HTTP Host/TLS SNI in Surge
ORDER = [
    ('Direct Priority', 'DIRECT', False),
    ('P2P', 'DIRECT', True),
    ('Proxy Priority', 'Proxy', False),
    ('Siri', 'Siri', True),
    ('Custom Direct', 'Custom Direct', True),
    ('Custom Proxy', 'Custom Proxy', True),
    ('Custom Alt', 'Custom Alt', True),
    ('Source', 'Source', True),
    ('Domestic Allow', 'Domestic', True),
    ('AdBlock', 'AdBlock', True),
    ('Special', 'DIRECT', True),
    ('Domestic Priority', 'Domestic', True),
    ('AI Suite', 'AI Suite', True),
    *[(k, k, True) for k in ('Netflix','Disney Plus','YouTube','Max','Spotify')],
    ('NSFW', 'NSFW', False),
    *[(k, k, True) for k in ('Asian TV','Global TV','CN Mainland TV',
        'Telegram','Crypto','Discord','Google FCM','Microsoft','PayPal','Scholar',
        'Speedtest','Steam','TikTok','Apple TV','Apple Push')],
    ('Apple', 'Apple Services', True),
    ('miHoYo', 'miHoYo', True),
    ('PROXY', 'Proxy', True),
    ('Domestic', 'Domestic', True),
    ('Domestic Supplement', 'Domestic', True),
    ('Domestic IPs', 'Domestic', False),
    ('ASN.China', 'Domestic', False),
    ('LAN', 'DIRECT', False),
    ('Domestic Geo', 'Domestic', False),
    ('IP Direct', 'DIRECT', False),
]
assert len(set(n for n, _, _ in ORDER)) == len(ORDER)
def url(name, surge):
    suffix = '.list' if surge else '.yaml'
    if name == 'NSFW':
        return NSFW + suffix
    if name == 'ASN.China':
        return ASN + suffix
    if name == 'Domestic Supplement':
        return SUKKA + ('List/non_ip/domestic.conf' if surge else 'Clash/non_ip/domestic.txt')
    path = {
        'P2P': 'P2P/' + ('Surge.list' if surge else 'Mihomo.list'),
        'Special': 'P2P/Special' + suffix,
        'Source': 'Source/Source.list',
        'Custom Direct': 'Custom/Custom Direct.list',
        'Custom Proxy': 'Custom/Custom Proxy.list',
        'Custom Alt': 'Custom/Custom Alt.list',
        'Domestic Allow': 'Domestic/Allow.list',
        'Domestic Priority': 'Domestic/Priority.list',
    }.get(name)
    if path is None:
        sub = 'Grouped/' if name in GROUPED else 'Media/' if name in MEDIA else ''
        stem = 'Proxy' if name == 'PROXY' else name
        path = (SURGE if surge else CLASH) + sub + stem + suffix
    # The fork's AdBlock additionally blocks eight PCDN hosts. Keep the live list.
    if name == 'AdBlock':
        return UPSTREAM + quote(path)
    if not (ROOT / path).is_file():
        raise FileNotFoundError(path)
    return OWN + quote(path)

def generate(check=False):
    def emit(path, body):
        dest = ROOT / path
        if check:
            if not dest.is_file() or dest.read_text() != body:
                raise SystemExit('Rebuild ' + path)
        else:
            dest.parent.mkdir(exist_ok=True, parents=True)
            dest.write_text(body)
    for name in PAIRS:
        lines = (ROOT / (SURGE + name + '.list')).read_text().splitlines()
        rules = [s.strip() for s in lines if s.strip() and not s.strip().startswith('#')]
        assert len(rules) == len(set(rules)) and rules
        assert all(s.split(',')[0] in ('DOMAIN', 'DOMAIN-SUFFIX', 'GEOIP') and s.count(',')==1 for s in rules)
        emit(CLASH + name + '.yaml', 'payload:\n' + ''.join('  - ' + s + '\n' for s in rules))
    surge_lines, clash_rules, providers = [], [], ['rule-providers:']
    for name, policy, extended in ORDER:
        target = '"'+policy+'"' if ' ' in policy else policy
        line = f'RULE-SET,{url(name,True)},{target}'
        if extended:
            line += ',extended-matching'
        surge_lines.append(line + f',update-interval={INTERVAL}')
        raw = url(name,False)
        fmt = 'yaml' if raw.endswith('.yaml') else 'text'
        key = name.replace(' ','_')
        ext = 'yaml' if fmt=='yaml' else 'list'
        providers.extend([f'  {name}:','    type: http','    behavior: classical',
                          f'    format: {fmt}', f'    url: {raw}',
                          f'    path: ./rule_provider/gh_{key}.{ext}',f'    interval: {INTERVAL}'])
        clash_rules.append(f'  - RULE-SET,{name},{policy}')
    emit('Routing/Surge.conf','[Rule]\n'+'\n'.join(surge_lines+['FINAL,Others,dns-failed'])+'\n')
    emit('Routing/Clash.yaml','\n'.join(providers+['','rules:']+clash_rules+['  - MATCH,Others'])+'\n')
    print(f'{len(ORDER)} paired providers validated')
if __name__ == '__main__':
    cli=argparse.ArgumentParser()
    cli.add_argument('--check',action='store_true')
    generate(cli.parse_args().check)
