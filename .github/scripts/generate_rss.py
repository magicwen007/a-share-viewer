import json, os
from datetime import datetime
from zoneinfo import ZoneInfo

with open('data/a-share/manifest.json') as f:
    data = json.load(f)

rss = '''<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
<channel>
  <title>观澜 · 市场简报</title>
  <link>https://magicwen007.github.io/a-share-viewer/</link>
  <description>观澜市场简报：美股晨间复盘、A股午评与收盘点评</description>
  <language>zh-cn</language>
  <lastBuildDate>{date}</lastBuildDate>
  <atom:link href="https://magicwen007.github.io/a-share-viewer/rss.xml" rel="self" type="application/rss+xml"/>
'''.format(date=datetime.now(ZoneInfo('Asia/Shanghai')).strftime('%a, %d %b %Y %H:%M:%S +0800'))

for item in data.get('dates', []):
    date = item['date']
    times = item.get('times', [])
    slot = max(times) if times else None
    slot_meta = {'1500': ('收盘点评', 'close'), '1200': ('午盘点评', 'noon'),
                 '1000': ('早盘点评', 'morning'), '0700': ('盘前 · 美股复盘', 'premarket')}
    label, segment = slot_meta.get(slot, ('点评', 'close'))
    title = f'{date} {label}'
    hhmm = f'{slot[:2]}:{slot[2:]}' if slot else '15:00'
    pub = datetime.strptime(date, '%Y-%m-%d').strftime(f'%a, %d %b %Y {hhmm}:00 +0800')
    base = f'data/a-share/{date}'
    if os.path.exists(f'{base}/weixin.md'):
        fname = 'weixin.md'
    elif times:
        fname = f'{max(times)}-weixin.md'
    else:
        continue
    # link 指向渲染后的站点页；guid 保持原 raw 地址，避免订阅者重复收到
    link = f'https://magicwen007.github.io/a-share-viewer/#/{date}/{segment}'
    guid = f'https://raw.githubusercontent.com/magicwen007/a-share-viewer/main/{base}/{fname}'
    rss += f'''  <item>
      <title><![CDATA[{title}]]></title>
      <link>{link}</link>
      <guid>{guid}</guid>
      <pubDate>{pub}</pubDate>
    </item>
'''

rss += '''</channel>
</rss>'''

with open('rss.xml', 'w') as f:
    f.write(rss)
print("RSS generated!")
