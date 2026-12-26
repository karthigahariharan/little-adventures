"""Refresh the standalone page with date-stamped links from regional calendars."""
from html.parser import HTMLParser
from urllib.parse import urljoin,urlparse
from urllib.request import urlopen
from pathlib import Path
from datetime import datetime
import re,json
path=Path(__file__).with_name('index.html')
calendars=json.loads(path.read_text().split('const calendars=',1)[1].splitlines()[0])
sources={url:city for city,url in calendars.items()}

def structured(source,html):
    def walk(node):
        if isinstance(node,list):
            for child in node: yield from walk(child)
        if isinstance(node,dict):
            if str(node.get('@type')).endswith('Event'):yield node
            for child in node.values():yield from walk(child)
    for block in re.findall(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>',html,re.S|re.I):
        try:data=json.loads(block)
        except ValueError:continue
        for item in walk(data):
            if 'Cancelled' in str(item.get('eventStatus')):continue
            try:
                day=datetime.fromisoformat(item['startDate'][:10]).date()
                end=datetime.fromisoformat((item.get('endDate') or item['startDate'])[:10]).date()
                url=urljoin(source,item['url'])
                name=item['name'].strip()
            except (KeyError,TypeError,ValueError,AttributeError):continue
            if not name or not url.startswith('https://') or urlparse(url).netloc!=urlparse(source).netloc:continue
            location=item.get('location')
            address=location.get('address') if isinstance(location,dict) else None
            city=address.get('addressLocality') if isinstance(address,dict) else None
            if not isinstance(city,str) or not city:city=sources[source]
            yield ['Events',name[:100],sources[source],'Confirm time and availability with the organizer.',url,str(day),'','Little',city,str(end) if end>day else '']

class Links(HTMLParser):
    href=None
    def handle_starttag(self,tag,attrs):
        if tag=='a':
            self.href=dict(attrs).get('href')
            self.parts=[]
    def handle_data(self,data):
        if self.href:self.parts.append(data)
    def handle_endtag(self,tag):
        if tag=='a' and self.href:
            self.rows.append((self.href,' '.join(' '.join(self.parts).split())))
            self.href=None
def parse(source,html):
    yield from structured(source,html)
    parser=Links()
    parser.rows=[]
    parser.feed(html)
    for href,title in parser.rows:
        url=urljoin(source,href)
        if urlparse(url).netloc!=urlparse(source).netloc or not url.startswith('https://'): continue
        if re.search('meeting|closure|hearing examiner',title,re.I): continue
        match=re.search(r'\b(\d{1,2} [A-Za-z]{3,9} 20\d\d|[A-Za-z]{3,9} \d{1,2},? 20\d\d)\b',title)
        if not match:continue
        for fmt in ['%d %b %Y','%d %B %Y','%B %d %Y','%b %d %Y']:
            try:day=datetime.strptime(match[0].replace(',',''),fmt).date();break
            except ValueError:pass
        else:continue
        name=(title[:match.start()].strip() or title[match.end():].strip())[:95]
        if name: yield ['Events',name,urlparse(source).hostname,'Confirm time and registration on the organizer page.',url,str(day),'','Little',sources[source]]
if __name__=='__main__':

    page=path.read_text()
    count=0
    for source in sources:
        try:
            with urlopen(source,timeout=12) as res:
                rows=list(parse(source,res.read().decode('utf8','replace')))
            if not rows: print('No dated links found. Check manually:',source)
            for row in rows:
                if any(row[4] in line and row[5] in line for line in page.splitlines()):continue
                page=page.replace('const ideas=[','const ideas=[\n'+json.dumps(row).replace('<',r'\u003c')+',',1)
                count+=1
        except OSError as exc:print(source,exc)
    if count:path.write_text(page)
    print('New listings:',count)
