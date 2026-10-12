import datetime
date="Monday, October 12, 2026"
F="font-family:Helvetica,Arial,sans-serif;"
def card(title,price,color,details,link,label="View deal"):
    return f'''<tr><td style="padding:0 0 14px 0;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:#FFFFFF;border-radius:16px;border:1px solid #E3EEF4;"><tr>
<td style="padding:20px 20px 6px 20px;{F}font-size:18px;font-weight:bold;color:#1B2B38;" valign="middle">{title}</td>
<td style="padding:20px 20px 6px 0;" align="right" valign="middle"><span style="display:inline-block;background:{color};color:#FFFFFF;{F}font-size:22px;font-weight:bold;padding:8px 16px;border-radius:999px;white-space:nowrap;">{price}</span></td></tr>
<tr><td colspan="2" style="padding:0 20px 16px 20px;{F}font-size:13px;line-height:20px;color:#7A8A96;">{details}</td></tr>
<tr><td colspan="2" style="padding:0 20px 20px 20px;"><a href="{link}" style="display:inline-block;background:{color};color:#FFFFFF;{F}font-size:14px;font-weight:bold;text-decoration:none;padding:10px 24px;border-radius:999px;">{label} &rarr;</a></td></tr></table></td></tr>'''
def sec(t): return f'<tr><td style="padding:22px 4px 12px 4px;{F}font-size:20px;font-weight:bold;color:#1B2B38;">{t}</td></tr>'
T="#00A3C4";C="#FF7A59"
fl=[("Bogot&aacute;","from $343",T,"American Airlines &middot; Oct &amp; Nov dates &middot; round trip from Miami","https://www.aa.com/en-us/flights-from-miami-to-bogota"),
("Bogot&aacute;","$355",T,"LATAM nonstop &middot; Nov 9&ndash;15 &middot; round trip from Miami","https://us.trip.com/flights/city-mia-airport-bog/"),
("Cartagena","$342",T,"United &middot; recent low found Oct 9 &middot; round trip from Miami","https://www.momondo.com/flights/miami/cartagena-de-indias"),
("Medell&iacute;n","from $382",T,"Copa via Panama City &middot; Nov dates &middot; round trip from Miami","https://www.copaair.com/en/flights-from-miami-to-medellin")]
def cruise(title,price,line,nights,dep,ports,link):
    d=f'<span style="font-size:15px;font-weight:bold;color:#FF7A59;">&#128205; {ports}</span><br><span style="color:#1B2B38;font-weight:bold;">&#127769; {nights} nights &nbsp;&middot;&nbsp; &#128197; Departs {dep}</span><br>{line}'
    return (title,price,C,d,link)
cr=[cruise("Carnival Conquest","$183 pp","Carnival Cruise Line &middot; Inside cabin, taxes &amp; fees included","3","Mon, Oct 26","Celebration Key (Bahamas)","https://stoplookingstartbooking.com/cruises/1584482"),
cruise("Norwegian Getaway","$219 pp","Norwegian Cruise Line &middot; Inside cabin, taxes &amp; fees included","4","Mon, Oct 19","Great Stirrup Cay &middot; Nassau","https://cruisesheet.com/norwegian-getaway-4-night-miami-roundtrip-october-19-2026"),
cruise("Carnival Conquest","$259 pp","Carnival Cruise Line &middot; Inside cabin","4","Mon, Oct 19","Half Moon Cay &middot; Celebration Key","https://cruisecaptain.ai/cruise/bahamas-4night-2026-10-19-carnival-cruise-line-8-2320549")]
body="".join([sec("&#9992;&#65039; Colombia Flights")]+[card(*x) for x in fl]+[sec("&#128674; Miami Cruises")]+[card(*x) for x in cr])
html=f'''<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Today's Travel Deals</title></head>
<body style="margin:0;padding:0;background:#F4F9FC;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#F4F9FC" style="background:#F4F9FC;"><tr><td align="center" style="padding:24px 12px;">
<table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0" style="width:100%;max-width:600px;">
<tr><td bgcolor="#00B4D8" align="center" style="background:#00B4D8;background-image:linear-gradient(135deg,#00B4D8 0%,#FF7A59 100%);border-radius:20px;padding:36px 24px;{F}">
<div style="font-size:34px;line-height:40px;font-weight:bold;color:#FFFFFF;">&#9728;&#65039; Today's Travel Deals</div>
<div style="font-size:15px;color:#FFFFFF;padding-top:8px;">{date}</div></td></tr>
<tr><td style="padding:22px 8px 0 8px;{F}font-size:16px;line-height:24px;color:#3A4B57;" align="center">Good morning! Fresh fares and sailings from Miami, hand-picked to brighten your day. &#127796;</td></tr>
{body}
<tr><td align="center" style="padding:18px 12px 8px 12px;{F}font-size:12px;line-height:18px;color:#9AA8B2;">Prices are round trip from Miami (flights) and per person (cruises), and can change fast. Please confirm on the booking site.<br>Sent with &hearts; by your travel deals bot</td></tr>
</table></td></tr></table></body></html>'''
open("/workspace/deals-email-template.html","w").write(html)
