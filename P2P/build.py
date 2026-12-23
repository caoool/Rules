"""Build platform-specific rule sets from reviewed public inputs."""
from pathlib import Path
import re

here = Path(__file__).resolve().parent
root = here.parent
bootstrap = {
    'router.bittorrent.com', 'router.utorrent.com', 'dht.transmissionbt.com',
    'dht.libtorrent.org', 'router.bt.ouinet.work', 'dht.aelitis.com',
}
hosts = set((here / 'trackers.txt').read_text().splitlines()) | bootstrap
assert len(hosts) > 20 and all(re.fullmatch(r'[a-z0-9.-]+\.[a-z]+', h) for h in hosts)

# Avoid matching ordinary traffic by source port, HTTP port or a generic keyword.
for client, port, transport in [('Mihomo', 'DST-PORT', 'NETWORK'), ('Surge', 'DEST-PORT', 'PROTOCOL')]:
    lines = ['# BitTorrent trackers and DHT bootstrap nodes']
    lines += ['DOMAIN,' + h for h in sorted(hosts)]
    lines += ['# Common BitTorrent, tracker, Syncthing and eDonkey destination ports']
    lines += [f'{port},{n}' for n in ('6881-6889', '6969', '51413', '22000')]
    lines += [f'AND,(({transport},{proto}),({port},{n}))' for proto, n in [('TCP', 4662), ('UDP', 4672)]]
    (here / f'{client}.list').write_text('\n'.join(lines) + '\n')

# Preserve upstream service exceptions. Remove download-client shortcuts only.
for original, output in [('Clash/Provider/Special.yaml', 'Special.yaml'),
                         ('Surge/Surge 3/Provider/Special.list', 'Special.list')]:
    lines = []
    skip = False
    for line in (root / original).read_text().splitlines():
        if line.lstrip().startswith('# > '):
            skip = line.strip() in {'# > Download', '# > Special'}
        if skip and line.strip() and not ('PROCESS-NAME,' in line or line.lstrip().startswith('#')):
            raise ValueError('Upstream section changed. Review ' + original)
        if not skip and not re.search(r'USER-AGENT,%E8%BF%85%E9%9B%B7', line, re.I):
            lines.append(line)
    assert len(lines) > 80
    (here / output).write_text('\n'.join(lines) + '\n')
