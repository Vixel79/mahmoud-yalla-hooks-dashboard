"""Generate fictional, intentionally messy raw client delivery files."""
from pathlib import Path
import csv

ROOT = Path(__file__).resolve().parents[1] / "client_drops"

def write_csv(path, headers, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(headers)
        w.writerows(rows)

def build():
    menna = ROOT / "menna"
    write_csv(menna / "meta_ads_export_v2.csv",
        ["campaign_name","date","creative_angle","impressions","clicks","saves","shares","spend_egp"], [
        ["Arts_Fall_Stories","2025-09-01","Heritage",18200,710,142,81,"1,250.50"],
        ["Arts_Fall_Stories","09/02/2025"," lifestyle ",19400,825,188,102,"1,310.00"],
        ["Arts_Fall_Stories","2025-09-03","HUMOR",20100,910,161,135,"1,405.75"],
        ["Arts_Fall_Stories","09/04/2025","Social Proof",21500,1120,240,189,"1,520.00"],
        ["Arts_Fall_Stories","2025-09-05","heritage ",22100,980,198,116,""],
        ["Arts_Fall_Stories","09/06/2025","Lifestyle",23000,1010,205,121,"1,660.25"],
        ["Arts_Fall_Stories","2025-09-07"," social proof ",24600,1370,296,215,"1,790.00"],
        ["Arts_Fall_Stories","09/08/2025","Humor ",25100,1080,182,170,"1,825.50"],
        ["Arts_Fall_Stories","2025-09-09","HERITAGE",26400,940,177,108,"1,940.00"],
        ["Arts_Fall_Stories","09/10/2025","Lifestyle ",27200,930,168,99,"2,010.00"],
        ["Arts_Fall_Stories","2025-09-11","Social Proof",28100,1480,322,245,"2,100.00"],
        ["Arts_Fall_Stories","09/12/2025","humor",28900,870,151,134,"2,180.75"],
        ["Arts_Fall_Stories","2025-09-13","Heritage",30200,820,146,91,"2,260.00"],
        ["Arts_Fall_Stories","09/14/2025"," Lifestyle",31500,795,139,88,"2,350.50"],
        ["Arts_Fall_Stories","2025-09-15","Social Proof ",32600,1590,351,270,"2,440.00"],
        ["Arts_Fall_Stories","09/16/2025","HUMOR",33100,760,130,121,"2,510.00"],
        ["Arts_Fall_Stories","2025-09-17","heritage",34200,710,124,73,"2,590.00"],
        ["Arts_Fall_Stories","09/18/2025","lifestyle",35000,690,118,70,"2,680.00"],
        ["Arts_Fall_Stories","2025-09-19","Social proof",36300,1490,334,261,"2,760.00"],
        ["Arts_Fall_Stories","09/20/2025","humor",36900,650,112,104,"2,840.00"],
        ["Arts_Fall_Stories","09/21/2025","Heritage",37600,610,106,65,"2,910.00"],
        ["Arts_Fall_Stories","09/22/2025","Lifestyle",38200,590,99,61,"2,980.00"],
        ["Arts_Fall_Stories","09/23/2025","Social Proof",39500,1520,345,278,"3,090.00"],
        ["Arts_Fall_Stories","09/24/2025","Humor",40100,570,93,89,"3,150.00"],
        ])
    write_csv(menna / "social_comments_sample.csv", ["post_id","platform","comment_text","flight_date","sentiment_label"], [
        ["P-101","Instagram","This reminds me of my teta's stories ❤️","2025-09-01","positive"],
        ["P-102","TikTok","gamila awi, the colors are everything","09/02/2025","positive"],
        ["P-103","Instagram","Where can I find the full exhibition details?","2025-09-03","neutral"],
        ["P-104","TikTok","ana fakrtaha ad7ak bas el ending was sweet","09/04/2025","mixed"],
        ["P-105","Instagram","Love seeing our history told like this","2025-09-05","positive"],
        ["P-106","TikTok","The audio is too loud for me","09/06/2025","negative"],
        ["P-107","Instagram","mashallah, my mom sent this to the whole family","2025-09-07","positive"],
        ["P-108","TikTok","Is this at the downtown campus?","09/08/2025",""],
        ["P-109","Instagram","This made me laugh and then cry shwaya","2025-09-09","mixed"],
        ["P-110","TikTok","so proud of this project","09/10/2025","positive"],
        ["P-111","Instagram","Not sure the caption explains the idea","2025-09-11","negative"],
        ["P-112","TikTok","ya salam on the old photos","09/12/2025","positive"],
        ["P-113","Instagram","Nice edit","2025-09-13",""],
        ["P-114","TikTok","The creator feels very real here","09/14/2025","positive"],
        ["P-115","Instagram","Could use subtitles please","2025-09-15","neutral"],
        ["P-116","TikTok","habebt el message","09/16/2025","positive"],
        ["P-117","Instagram","This is confusing","2025-09-17","negative"],
        ["P-118","TikTok","share this with your khalto","09/18/2025","positive"],
        ["P-119","Instagram","Wonderful work","2025-09-19","positive"],
        ["P-120","TikTok","","09/20/2025",""],
        ])
    (menna / "README_from_client.txt").write_text("Hi team,\nMeta export and a small comments sample attached.\nDates are from the flight; spend is copied from the platform view.\nWe swapped in the social proof cut around the middle of the campaign.\nSome labels may be missing, sorry, this was a quick pull.\n", encoding="utf-8")

    mah = ROOT / "mahmoud"
    hooks = [
        ["YH-01","Mahmoud","Unboxing","AR","curious",42000,12800,8.1,22,0.58,810,290,124],
        ["YH-02","Mahmoud","Testimonial","Mixed","warm",38500,11500,10.4,28,0.61,740,240,180],
        ["YH-03","Mahmoud","Demo","EN","confident",51000,14900,7.2,19,0.49,920,315,96],
        ["YH-04","Mahmoud","POV","AR","playful",62000,20100,9.6,24,0.67,1320,520,245],
        ["YH-05","Mahmoud","Unboxing","Mixed","surprised",33000,8900,6.4,21,0.42,505,171,88],
        ["YH-06","Mahmoud","Testimonial","EN","sincere",47000,14200,11.8,30,0.64,960,302,201],
        ["YH-07","Mahmoud","Demo","AR","energetic",58000,18400,8.8,20,0.59,1150,480,192],
        ["YH-08","Mahmoud","POV","Mixed","casual",29500,7600,5.9,23,0.38,390,140,71],
        ["YH-09","Mahmoud","Unboxing","EN","curious",40500,12100,7.9,25,0.53,700,225,109],
        ["YH-10","Mahmoud","Testimonial","AR","warm",69000,22000,12.2,29,0.70,1480,610,310],
        ["YH-11","Mahmoud","Demo","Mixed","direct",36000,10200,6.8,18,0.47,570,205,92],
        ["YH-12","Mahmoud","POV","EN","playful",54000,17000,9.1,24,0.63,1090,440,221],
        ["YH-13","Mahmoud","Unboxing","AR","excited",44000,13300,8.5,22,0.57,890,350,151],
        ["YH-14","Mahmoud","Demo","EN","confident",31000,8200,6.1,20,0.40,420,166,63],
        ["YH-15","Mahmoud","Testimonial","Mixed","sincere",73000,23800,12.9,31,0.72,1620,690,345],
        ["YH-16","Mahmoud","POV","AR","casual",49500,15400,8.7,23,0.62,970,391,188],
    ]
    write_csv(mah / "tiktok_reels_hooks_raw.csv", ["asset_id","creator_name","format","language","tone","views_3s","views","avg_watch_sec","video_len_sec","completion_rate","saves","shares","comments"], hooks)
    write_csv(mah / "paid_whitelisting_sheet.csv", ["asset_id","spend","conversions","revenue","cpa","roas"], [
        ["YH-01","5200",128,"18400",40.63,3.54],["YH-02","4800",96,"15300",50,3.19],
        ["YH-03","6100",154,"23800",39.61,3.90],["YH-04","7500",231,"38200",32.47,5.09],
        ["YH-06","5800",141,"21900",41.13,3.78],["YH-07","6900",203,"34100",33.99,4.94],
        ["YH-09","4900",112,"17100",43.75,3.49],["YH-10","8200",276,"46800",29.71,5.71],
        ["YH-12","6300",189,"30200",33.33,4.79],["YH-15","9100",310,"54800",29.35,6.02],
        ["YH-16","5700",155,"24900",36.77,4.37],
    ])
    write_csv(mah / "approval_tracker.csv", ["asset_id","brief_sent_date","shoot_date","agency_review_date","revision_rounds","status"], [
        ["YH-01","2025-10-01","2025-10-03","2025-10-04",1,"Approved"],
        ["YH-02","2025-10-02","2025-10-05","2025-10-07",2,"Approved"],
        ["YH-03","2025-10-03","2025-10-06","2025-10-07",1,"Approved"],
        ["YH-04","2025-10-04","2025-10-06","2025-10-08",0,"Approved"],
        ["YH-05","2025-10-05","2025-10-08","2025-10-10",1,"In Review"],
        ["YH-06","2025-10-06","2025-10-09","2025-10-10",1,"Approved"],
        ["YH-07","2025-10-07","2025-10-10","2025-10-13",2,"Approved"],
        ["YH-08","2025-10-08","2025-10-12","2025-10-13",0,"In Review"],
        ["YH-09","2025-10-09","2025-10-11","2025-10-13",1,"Approved"],
        ["YH-10","2025-10-10","2025-10-13","2025-10-14",1,"Approved"],
        ["YH-11","2025-10-11","2025-10-15","2025-10-16",3,"Stuck in Client Revision"],
        ["YH-12","2025-10-12","2025-10-14","2025-10-16",1,"Approved"],
        ["YH-13","2025-10-13","2025-10-17","2025-10-18",0,"In Review"],
        ["YH-14","2025-10-14","2025-10-18","2025-10-20",2,"Approved"],
        ["YH-15","2025-10-15","2025-10-18","2025-10-19",1,"Approved"],
        ["YH-16","2025-10-16","2025-10-20","2025-10-21",1,"Approved"],
    ])
    print(f"Built client drops in {ROOT}")

if __name__ == "__main__":
    build()
