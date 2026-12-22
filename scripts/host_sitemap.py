"""Build the domain-wide urlset after build.py. Pass the GitHub Pages root checkout."""
import sys
from pathlib import Path
import xml.etree.ElementTree as ET


def write(host):
    site = Path(__file__).resolve().parents[1]
    ns = 'http://www.sitemaps.org/schemas/sitemap/0.9'
    ET.register_namespace('', ns)
    tree = ET.parse(host / 'sitemap-home.xml')
    urls = tree.getroot()
    for element in ET.parse(site / 'sitemap.xml').getroot():
        urls.append(element)
    locations = [u.findtext('{*}loc') for u in urls]
    if len(locations) != len(set(locations)) or not all(
            address.startswith('https://burakkyy.github.io/') for address in locations):
        raise ValueError('Expected unique URLs for burakkyy.github.io')
    ET.indent(tree)
    header = b'<?xml version="1.0" encoding="UTF-8"?>\n'
    (host / 'sitemap.xml').write_bytes(header + ET.tostring(urls, encoding='utf-8') + b'\n')
    print('Host sitemap:', len(locations), 'unique URLs')


if __name__ == '__main__':
    write(Path(sys.argv[1]))
