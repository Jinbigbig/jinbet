#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""赛前天气（Open-Meteo，免费无需 Key）→ weather.json

用途：逐场显示比赛当地比赛时段的天气，判断雨战/大风对进球数的影响。

数据链路：
  主队中文简称 → 主场城市（TEAM_CITY）→ 经纬度（stadium_geo.json 缓存，
  缺失时调 Open-Meteo Geocoding 现查并写回）→ 比赛日当地 18:00~23:00 逐时
  气温/降雨概率/降水量/风速 → 汇总成一行结论。

口径说明：
  · 中国竞彩不含开球时刻，故取当地晚间 18:00-23:00 作为比赛时段窗口
    （欧洲联赛主流开球区间；跨零点场次取 18:00-23:00 仍覆盖绝大部分）。
  · 只有 1 个免费源（Open-Meteo）可用；World Weather Online 需付费 Key，
    Transfermarkt/PL 官方等伤停源详见 _fetch_injuries.py 的说明。
"""
import json
import os
import sys
import time
import urllib.parse
import urllib.request

GEO_CACHE = 'stadium_geo.json'
OUT = 'weather.json'

# 球队中文简称（竞彩官方简称）→ 主场所在城市（英文，供 Geocoding 使用）
TEAM_CITY = {
    # 2026-12-19 补充：水户蜀葵=水户；墨尔本城=墨尔本
    '水户蜀葵': 'Mito', '墨尔本城': 'Melbourne',
    # 2026-12-06 补充：海伦芬=Heerenveen（荷甲）；阿马多拉=Amadora（葡超）
    '海伦芬': 'Heerenveen', '阿马多拉': 'Amadora',
    # 2026-12-02 补充：亚冠精英全北现代=全州世界杯竞技场
    '全北现代': 'Jeonju',
    # 2026-12-12 补充：清水鼓动=静冈；墨胜利=墨尔本；吉维森特=巴塞卢什
    '清水鼓动': 'Shizuoka', '墨胜利': 'Melbourne', '吉维森特': 'Barcelos',
    # 2026-11-28 补充：日职/澳超/英冠/葡超/荷甲缺失映射（中央海岸=戈斯福德；布莱克本；
    # 女王巡游=伦敦；摩雷伦斯=吉马良斯近郊；坎布尔=吕伐登）
    '中央海岸': 'Gosford', '布莱克本': 'Blackburn',
    '女王巡游': 'London', '摩雷伦斯': 'Guimaraes', '坎布尔': 'Leeuwarden',
    # 2026-11-13 补充：欧国联/国际赛国家队主场（苏格兰=格拉斯哥汉普顿；塞尔维亚=贝尔格莱德；哥伦比亚=巴兰基亚大都会）
    '新加坡': 'Singapore', '摩尔多瓦': 'Chisinau', '保加利亚': 'Sofia',
    '苏格兰': 'Glasgow', '塞尔维亚': 'Belgrade', '卢森堡': 'Luxembourg',
    '斯洛伐克': 'Bratislava', '斯洛文尼': 'Ljubljana', '荷兰': 'Amsterdam',
    '阿根廷': 'Buenos Aires', '哥伦比亚': 'Barranquilla',
    # 2026-11-16 补充：欧国联国家队主场（法罗群岛=托尔斯港；哈萨克=阿斯塔纳；爱沙尼亚=塔林；冰岛=雷克雅未克；
    # 瑞士=巴塞尔；德国=柏林；北马其顿=斯科普里；希腊=雅典）
    '法罗群岛': 'Torshavn', '哈萨克': 'Astana', '爱沙尼亚': 'Tallinn',
    '冰岛': 'Reykjavik', '瑞士': 'Basel', '德国': 'Berlin',
    '北马其顿': 'Skopje', '希腊': 'Athens',
    # 2026-11-12 补充：欧国联国家队主场（取常用主场/首都：土耳其=伊斯坦布尔；英格兰=伦敦温布利；其余首都）
    '土耳其': 'Istanbul', '亚美尼亚': 'Yerevan', '阿尔巴尼': 'Tirana',
    '黑山': 'Podgorica', '英格兰': 'London', '捷克': 'Prague',
    # 2026-11-11 补充：英锦标赛缺失映射（谢周三=谢菲尔德；巴恩斯利=南约克郡Barnsley）
    '谢周三': 'Sheffield', '巴恩斯利': 'Barnsley',
    # 2026-11-25 补充：亚冠精英萨巴赫=巴库（阿塞拜疆）；英冠斯托克城=特伦特河畔斯托克
    '萨巴赫': 'Baku', '斯托克城': 'Stoke-on-Trent',
    # 2026-11-21 补充：日乙磐田喜悦=磐田；英冠米尔沃尔=伦敦东南
    '磐田喜悦': 'Iwata', '米尔沃尔': 'London',
    '岩田喜悦': 'Iwata',
    # 2026-11-10 补充：英锦标赛缺失映射（伯顿=Burton upon Trent 斯塔福德郡；布罗姆利=伦敦东南Bromley）
    '伯顿': 'Burton upon Trent', '布罗姆利': 'Bromley',
    # 2026-11-05 补充：欧罗巴缺失映射（布斯巴达=布拉格Sparta，勿与斯拉维亚混；奈梅亨荷兰；特拉布宗土耳其）
    '布斯巴达': 'Prague', '奈梅亨': 'Nijmegen', '特拉布宗': 'Trabzon',
    # 2026-11-04 补充：亚冠精英/欧战缺失映射
    '浦项': 'Pohang', '布里兰': 'Buriram', '斯拉维亚': 'Prague', '布城': 'Bristol',
    # 2026-11-03 补充：亚冠精英澳/泰球队（Newcastle 特指澳洲 NSW，避免命中英国同名城）
    '纽喷气机': 'Newcastle NSW', '曼谷港务': 'Bangkok',
    # 2026-10-23 补充：欧战缺失映射
    '格风暴': 'Graz', '波兹南': 'Poznan', '萨迪纳摩': 'Zagreb', '尤文图斯': 'Turin',
    '克里特': 'Heraklion', '贝西克塔': 'Istanbul', '利勒斯特': 'Lillestrom',
    '尤文': 'Turin', '博德闪耀': 'Bodo', '布拉加': 'Braga', '费伦茨瓦': 'Budapest',
    # 日本
    '东京FC': 'Tokyo', '柏太阳神': 'Kashiwa', '川崎前锋': 'Kawasaki', '神户胜利': 'Kobe',
    '横滨水手': 'Yokohama', '浦和红钻': 'Saitama', '鹿岛鹿角': 'Kashima', '名古屋鲸': 'Nagoya',
    '大阪钢巴': 'Osaka', '大阪樱花': 'Osaka', '广岛三箭': 'Hiroshima', '福冈黄蜂': 'Fukuoka',
    '大宫松鼠': 'Saitama', '富山胜利': 'Toyama', '町田泽维': 'Machida', '京都': 'Kyoto',
    # 英格兰
    '曼联': 'Manchester', '曼城': 'Manchester', '阿森纳': 'London', '切尔西': 'London',
    '热刺': 'London', '西汉姆': 'London', '水晶宫': 'London', '富勒姆': 'London',
    '布伦特福德': 'London', '维拉': 'Birmingham', '利物浦': 'Liverpool', '埃弗顿': 'Liverpool',
    '纽卡斯尔': 'Newcastle upon Tyne', '布莱顿': 'Brighton', '狼队': 'Wolverhampton',
    '诺丁汉森林': 'Nottingham', '伯恩茅斯': 'Bournemouth', '伯恩利': 'Burnley',
    '利兹联': 'Leeds', '桑德兰': 'Sunderland', '莱切斯特': 'Leicester', '南安普敦': 'Southampton',
    # 西班牙
    '皇马': 'Madrid', '马竞': 'Madrid', '赫塔菲': 'Madrid', '巴列卡诺': 'Madrid',
    '巴萨': 'Barcelona', '西班牙人': 'Barcelona', '贝蒂斯': 'Seville', '塞维利亚': 'Seville',
    '莱万特': 'Valencia', '瓦伦西亚': 'Valencia', '毕尔巴鄂': 'Bilbao',
    '比利亚雷亚尔': 'Villarreal', '皇家社会': 'San Sebastian', '塞尔塔': 'Vigo',
    '奥萨苏纳': 'Pamplona', '马洛卡': 'Palma', '阿拉维斯': 'Vitoria-Gasteiz',
    '赫罗纳': 'Girona', '埃尔切': 'Elche', '奥维耶多': 'Oviedo',
    # 意大利
    '科莫': 'Como', '国米': 'Milan', 'AC米兰': 'Milan', '尤文': 'Turin', '都灵': 'Turin',
    '那不勒斯': 'Naples', '罗马': 'Rome', '拉齐奥': 'Rome', '亚特兰大': 'Bergamo',
    '佛罗伦萨': 'Florence', '博洛尼亚': 'Bologna', '热那亚': 'Genoa', '乌迪内斯': 'Udine',
    '莱切': 'Lecce', '卡利亚里': 'Cagliari', '萨索洛': 'Reggio Emilia', '比萨': 'Pisa',
    '维罗纳': 'Verona', '帕尔马': 'Parma', '克雷莫纳': 'Cremona',
    # 德国
    '拜仁': 'Munich', '多特': 'Dortmund', '多特蒙德': 'Dortmund', '莱红牛': 'Leipzig', '勒沃库森': 'Leverkusen',
    '斯图加特': 'Stuttgart', '法兰克福': 'Frankfurt', '云达不来梅': 'Bremen',
    '弗莱堡': 'Freiburg', '门兴': 'Monchengladbach', '沃夫斯堡': 'Wolfsburg',
    '霍芬海姆': 'Sinsheim', '美因茨': 'Mainz', '奥格斯堡': 'Augsburg',
    '柏林联合': 'Berlin', '汉堡': 'Hamburg', '科隆': 'Cologne', '海登海姆': 'Heidenheim',
    '圣保利': 'Hamburg',
    # 法国
    '里尔': 'Lille', '朗斯': 'Lens', '巴黎圣曼': 'Paris', '巴黎FC': 'Paris',
    '马赛': 'Marseille', '摩纳哥': 'Monaco', '里昂': 'Lyon', '尼斯': 'Nice',
    '雷恩': 'Rennes', '南特': 'Nantes', '斯特拉斯堡': 'Strasbourg', '图卢兹': 'Toulouse',
    '蒙彼利埃': 'Montpellier', '布雷斯特': 'Brest', '兰斯': 'Reims', '欧塞尔': 'Auxerre',
    '勒阿弗尔': 'Le Havre', '昂热': 'Angers', '梅斯': 'Metz', '洛里昂': 'Lorient',
    '罗德兹': 'Rodez',
    # 荷兰 / 葡萄牙 / 比利时
    '费耶诺德': 'Rotterdam', '阿贾克斯': 'Amsterdam', '埃因霍温': 'Eindhoven',
    '特温特': 'Enschede', '乌德勒支': 'Utrecht', '阿尔克马': 'Alkmaar',
    '里斯本': 'Lisbon', '本菲卡': 'Lisbon', '波尔图': 'Porto', '布拉加': 'Braga',
    '布鲁日': 'Bruges', '安德莱赫特': 'Brussels', '根特': 'Ghent',
    # 土耳其 / 奥地利 / 瑞士 / 苏格兰
    '加拉塔萨': 'Istanbul', '费内巴切': 'Istanbul', '贝西克塔斯': 'Istanbul',
    '雅典AEK': 'Athens', '奥林匹亚科斯': 'Athens', '帕纳辛纳科斯': 'Athens',
    'LASK林茨': 'Linz', '萨尔茨堡': 'Salzburg', '格拉茨': 'Graz', '维也纳快速': 'Vienna',
    '巴塞尔': 'Basel', '年轻人': 'Bern', '凯尔特人': 'Glasgow', '流浪者': 'Glasgow',
    # 北欧 / 东欧
    '维京': 'Stavanger', '博德闪耀': 'Bodo', '罗森博格': 'Trondheim', '莫尔德': 'Molde',
    '布兰': 'Bergen', '哥本哈根': 'Copenhagen', '中日德兰': 'Herning',
    '马尔默': 'Malmo', '赫尔辛基': 'Helsinki',
    # 巴西 / 南美
    '帕梅拉斯': 'Sao Paulo', '科林蒂安': 'Sao Paulo', '圣保罗': 'Sao Paulo',
    '弗鲁米嫩': 'Rio de Janeiro', '弗拉门戈': 'Rio de Janeiro', '博塔弗戈': 'Rio de Janeiro',
    '达伽马': 'Rio de Janeiro', '克鲁塞罗': 'Belo Horizonte', '米内罗竞技': 'Belo Horizonte',
    '格雷米奥': 'Porto Alegre', '国际': 'Porto Alegre', '巴伊亚': 'Salvador',
    '福塔雷萨': 'Fortaleza', '桑托斯': 'Santos', '布拉干蒂诺': 'Braganca Paulista',
    '科里蒂巴': 'Curitiba', '巴竞技': 'Curitiba', '巴拉纳竞技': 'Curitiba',
    # 2026-10-23 补充：今日竞彩主队缺失映射
    '布里斯班': 'Brisbane', '珀斯': 'Perth',
    '波鸿': 'Bochum',
    '埃夫斯堡': 'Boras',
    '前进之鹰': 'Deventer',
    '布雷达': 'Breda', '赫拉克勒': 'Almelo',
    '伊普斯': 'Ipswich', '诺丁汉': 'Nottingham',
    '博尔顿': 'Bolton', '米堡': 'Middlesbrough',
    '吉马良斯': 'Guimaraes', '马里迪莫': 'Funchal',
    # 2026-10-30 补充：德乙/荷乙/德甲/英冠/西甲/葡超缺失映射
    '科特布斯': 'Cottbus', '福伦丹': 'Volendam', '埃沃斯堡': 'Elversberg',
    '谢菲联': 'Sheffield', '比利亚雷': 'Villarreal', '卡萨皮亚': 'Lisbon',
    # 2026-10-31 补充：日乙/韩K/澳超/英冠/德甲/挪超缺失映射
    '冈山绿雉': 'Okayama', '仙台七夕': 'Sendai', '光州FC': 'Gwangju',
    '麦克阿瑟': 'Sydney', '林肯城': 'Lincoln', '沙尔克04': 'Gelsenkirchen',
    '不来梅': 'Bremen', '考文垂': 'Coventry', '赫尔城': 'Hull',
    '布伦特': 'London', '腓特烈': 'Fredrikstad',
    # 2026-11-01 补充：日乙/韩K/荷甲/西甲/意乙/葡超/美职缺失映射
    '长崎航海': 'Nagasaki', '蔚山现代': 'Ulsan', '首尔FC': 'Seoul',
    '兹沃勒': 'Zwolle', 'SBV精英': 'Rotterdam', '格罗宁根': 'Groningen',
    '斯达': 'Velsen', '特尔斯达': 'Velsen',
    '赫塔费': 'Getafe', '弗洛西诺': 'Frosinone', '维塞乌': 'Viseu',
    '新英格兰': 'Foxborough',
    # 2026-11-02 补充：芬超/瑞超/法乙/西甲/巴甲缺失映射
    '国际图': 'Turku', '盖斯': 'Gothenburg', '圣旺红星': 'Paris',
    '拉科': 'A Coruna', '布拉干RB': 'Braganca Paulista',
    # 2026-11-06 补充：澳超/德乙/瑞超/荷甲/荷乙/意甲/英冠/葡超/巴甲缺失映射
    '悉尼FC': 'Sydney', '不伦瑞克': 'Braunschweig', '哈马比': 'Stockholm',
    '威廉二世': 'Tilburg', '奥斯': 'Oss', '威尼斯': 'Venice', '德比郡': 'Derby',
    '法马利康': 'Famalicao', '维多利亚': 'Salvador',
    # 2026-11-07 补充：日职/韩K/英冠/西乙/德甲/挪超/荷甲/瑞超/葡超/巴甲/美职缺失映射
    '鸟栖沙岩': 'Tosu', '金泉尚武': 'Gimcheon', '朴次茅斯': 'Portsmouth',
    '马拉加': 'Malaga', '帕德博恩': 'Paderborn', '伯明翰': 'Birmingham',
    '克里斯蒂': 'Kristiansund', '福图纳': 'Sittard', '代格福什': 'Degerfors',
    '阿尔维卡': 'Alverca do Ribatejo', '米竞技': 'Belo Horizonte',
    '盐湖城': 'Salt Lake City',
    # 2026-11-08 补充：澳超/韩K/芬超/挪超/意甲/瑞超/法甲/德甲缺失映射
    '阿德莱德': 'Adelaide', '江原FC': 'Chuncheon', '库奥皮奥': 'Kuopio',
    '特罗姆瑟': 'Tromso', '蒙扎': 'Monza', '索尔纳': 'Solna',
    '勒芒': 'Le Mans', '弗赖堡': 'Freiburg', '国际米兰': 'Milan',
    # 2026-11-14 补充：日乙/荷乙/巴甲/国际赛+欧国联国家队主场（国家队取首都/常用主场）
    '湘南海洋': 'Hiratsuka', '罗达JC': 'Kerkrade', '瓦尔韦克': 'Waalwijk',
    '阿尔梅勒': 'Almere', '米拉索尔': 'Mirassol', '沙佩科恩斯': 'Chapeco',
    '日本': 'Tokyo', '中国': 'Beijing', '格鲁吉亚': 'Tbilisi', '挪威': 'Oslo',
    '奥地利': 'Vienna', '瑞典': 'Stockholm', '罗马尼亚': 'Bucharest', '葡萄牙': 'Lisbon',
    # 2026-11-15 补充：荷乙/欧国联其余国家队主场
    '马斯特里': 'Maastricht', '拉脱维亚': 'Riga', '塞浦路斯': 'Nicosia',
    '芬兰': 'Helsinki', '克罗地亚': 'Zagreb', '西班牙': 'Madrid', '比利时': 'Brussels',
    # 2026-11-17 补充：国际赛/欧国联国家队主场（取首都或常用主场城市）
    '波黑': 'Sarajevo', '波兰': 'Warsaw', '丹麦': 'Copenhagen', '威尔士': 'Cardiff',
    '匈牙利': 'Budapest', '爱尔兰': 'Dublin', '智利': 'Santiago',
    # 2026-11-19 补充：美职缺失映射（奥兰多=Exploria 球场；西雅图=Lumen Field）
    '奥兰多': 'Orlando', '西雅图': 'Seattle',
    # 2026-11-20 补充：澳超/德乙/荷乙/法甲缺失映射
    '西悉尼': 'Sydney', '比勒费': 'Bielefeld', '登博思': "'s-Hertogenbosch",
    '特鲁瓦': 'Troyes',
    # 2026-11-22 补充：荷甲/西甲/挪超缺失映射
    '鹿斯巴达': 'Rotterdam', '桑坦德': 'Santander', '萨尔普斯堡': 'Sarpsborg',
    # 2026-11-23 补充：瑞超/法乙/美职缺失映射
    '厄尔格里特': 'Gothenburg', '索肖': 'Montbeliard', '圣路易城': 'St. Louis',
    # 2026-11-24 补充：亚冠精英/欧冠缺失映射
    '大田市民': 'Daejeon', '上海海港': 'Shanghai', '布拉迪斯': 'Bratislava',
    # 2026-11-27 补充：荷乙/美职缺失映射（芬洛=De Koel；哥伦布=Lower.com Field）
    '芬洛': 'Venlo', '哥伦布': 'Columbus',
    # 2026-11-26 补充：亚冠乙/欧罗巴缺失映射（淡宾尼士主场在新加坡；奥林匹亚=卢布尔雅那；比尔森=比尔森）
    '淡宾尼士': 'Singapore', '奥林匹亚': 'Ljubljana', '比尔森': 'Plzen',
    # 2026-11-29 补充：韩职/荷甲/西甲/瑞超缺失映射（仁川=仁川文鹤；海牙=海牙；巴伦西亚=梅斯塔利亚）
    '仁川联': 'Incheon', '海牙': 'Den Haag', '巴伦西亚': 'Valencia',
    '佐加顿斯': 'Stockholm',
    # 2026-12-01 补充：亚冠精英/德国杯缺失映射（柔佛=新山 Sultan Ibrahim 球场；基尔=基尔）
    '柔佛': 'Johor Bahru', '北京国安': 'Beijing', '基尔': 'Kiel',
    # 2026-12-05 补充：日乙/挪超/葡超/法甲缺失映射（札幌冈萨=札幌巨蛋；奥勒松=Color Line Stadion；圣克拉拉=亚速尔群岛蓬塔德尔加达；斯特拉斯=斯特拉斯堡）
    '札幌冈萨': 'Sapporo', '奥勒松': 'Alesund', '圣克拉拉': 'Ponta Delgada',
    '斯特拉斯': 'Strasbourg',
    # 2026-12-10 补充：欧罗巴/欧协联缺失映射（比亚韦=比亚韦斯托克；安德莱=布鲁塞尔；圣图尔登=圣特雷登）
    '比亚韦': 'Bialystok', '安德莱': 'Brussels', '圣图尔登': 'Sint-Truiden',
    # 2026-12-11 补充：德乙缺失映射（马格德堡=马格德堡）
    '马格德堡': 'Magdeburg',
    # 2026-12-17 补充：欧协联缺失映射（贝红星=贝尔格莱德；北西兰=法鲁姆）
    '贝红星': 'Belgrade', '北西兰': 'Farum',
    # 2026-12-18 补充：澳超/德乙/荷乙/英冠/美职缺失映射
    '纽伦堡': 'Nuremberg', '格拉夫': 'Doetinchem', '西布罗姆': 'West Bromwich',
    '温哥华': 'Vancouver',
}

# 英文城市 → 中文（缺失则保留英文，不影响出报告）
CITY_ZH = {
    'Mito': '水户',
    'Baku': '巴库', 'Stoke-on-Trent': '斯托克', 'Jeonju': '全州',
    'Heerenveen': '海伦芬', 'Amadora': '阿马多拉',
    'Gosford': '戈斯福德', 'Blackburn': '布莱克本', 'Leeuwarden': '吕伐登',
    'Tokyo': '东京', 'Kashiwa': '柏市', 'Kawasaki': '川崎', 'Kobe': '神户',
    'Yokohama': '横滨', 'Saitama': '埼玉', 'Kashima': '鹿岛', 'Nagoya': '名古屋',
    'Osaka': '大阪', 'Hiroshima': '广岛', 'Fukuoka': '福冈', 'Toyama': '富山',
    'Machida': '町田', 'Kyoto': '京都', 'Velsen': '费尔森',
    'Manchester': '曼彻斯特', 'London': '伦敦', 'Birmingham': '伯明翰',
    'Liverpool': '利物浦', 'Newcastle upon Tyne': '纽卡斯尔', 'Brighton': '布莱顿',
    'Newcastle NSW': '纽卡斯尔(澳)', 'Bangkok': '曼谷',
    'Wolverhampton': '伍尔弗汉普顿', 'Nottingham': '诺丁汉', 'Bournemouth': '伯恩茅斯',
    'Burnley': '伯恩利', 'Leeds': '利兹', 'Sunderland': '桑德兰',
    'Leicester': '莱斯特', 'Southampton': '南安普敦',
    'Madrid': '马德里', 'Barcelona': '巴塞罗那', 'Seville': '塞维利亚',
    'Maastricht': '马斯特里赫特', 'Riga': '里加', 'Nicosia': '尼科西亚',
    'Helsinki': '赫尔辛基', 'Zagreb': '萨格勒布', 'Brussels': '布鲁塞尔',
    'Valencia': '瓦伦西亚', 'Bilbao': '毕尔巴鄂', 'Villarreal': '比利亚雷亚尔',
    'San Sebastian': '圣塞瓦斯蒂安', 'Vigo': '维戈', 'Pamplona': '潘普洛纳',
    'Palma': '帕尔马', 'Vitoria-Gasteiz': '维多利亚', 'Girona': '赫罗纳',
    'Elche': '埃尔切', 'Oviedo': '奥维耶多',
    'Como': '科莫', 'Milan': '米兰', 'Turin': '都灵', 'Naples': '那不勒斯',
    'Rome': '罗马', 'Bergamo': '贝加莫', 'Florence': '佛罗伦萨', 'Bologna': '博洛尼亚',
    'Genoa': '热那亚', 'Udine': '乌迪内', 'Lecce': '莱切', 'Cagliari': '卡利亚里',
    'Reggio Emilia': '雷焦艾米利亚', 'Pisa': '比萨', 'Verona': '维罗纳',
    'Parma': '帕尔马', 'Cremona': '克雷莫纳',
    'Munich': '慕尼黑', 'Dortmund': '多特蒙德', 'Leipzig': '莱比锡', 'Magdeburg': '马格德堡',
    'Nuremberg': '纽伦堡', 'Doetinchem': '杜廷赫姆', 'West Bromwich': '西布罗姆维奇',
    'Vancouver': '温哥华',
    'Leverkusen': '勒沃库森', 'Stuttgart': '斯图加特', 'Frankfurt': '法兰克福',
    'Bremen': '不来梅', 'Freiburg': '弗莱堡', 'Monchengladbach': '门兴格拉德巴赫',
    'Wolfsburg': '沃尔夫斯堡', 'Sinsheim': '辛斯海姆', 'Mainz': '美因茨',
    'Augsburg': '奥格斯堡', 'Berlin': '柏林', 'Hamburg': '汉堡', 'Cologne': '科隆',
    'Okayama': '冈山', 'Sendai': '仙台', 'Gwangju': '光州', 'Sydney': '悉尼',
    'Lincoln': '林肯', 'Gelsenkirchen': '盖尔森基兴', 'Coventry': '考文垂',
    'Hull': '赫尔', 'Fredrikstad': '腓特烈斯塔',
    'Heidenheim': '海登海姆',
    'Bielefeld': '比勒费尔德', "'s-Hertogenbosch": '登博思', 'Troyes': '特鲁瓦',
    'Lille': '里尔', 'Lens': '朗斯', 'Paris': '巴黎', 'Marseille': '马赛',
    'Turku': '图尔库', 'Gothenburg': '哥德堡', 'A Coruna': '拉科鲁尼亚',
    'Monaco': '摩纳哥', 'Lyon': '里昂', 'Nice': '尼斯', 'Rennes': '雷恩',
    'Nantes': '南特', 'Strasbourg': '斯特拉斯堡', 'Toulouse': '图卢兹',
    'Montpellier': '蒙彼利埃', 'Brest': '布雷斯特', 'Reims': '兰斯',
    'Auxerre': '欧塞尔', 'Le Havre': '勒阿弗尔', 'Angers': '昂热',
    'Rodez': '罗德兹',
    'Metz': '梅斯', 'Lorient': '洛里昂',
    'Sapporo': '札幌', 'Alesund': '奥勒松', 'Ponta Delgada': '圣克拉拉',
    'Santander': '桑坦德', 'Sarpsborg': '萨尔普斯堡',
    'Rotterdam': '鹿特丹', 'Amsterdam': '阿姆斯特丹', 'Eindhoven': '埃因霍温',
    'Enschede': '恩斯赫德', 'Utrecht': '乌得勒支', 'Alkmaar': '阿尔克马尔',
    'Lisbon': '里斯本', 'Porto': '波尔图', 'Braga': '布拉加',
    'Bruges': '布鲁日', 'Brussels': '布鲁塞尔', 'Ghent': '根特',
    'Istanbul': '伊斯坦布尔', 'Linz': '林茨', 'Salzburg': '萨尔茨堡',
    'Graz': '格拉茨', 'Vienna': '维也纳', 'Basel': '巴塞尔', 'Bern': '伯尔尼',
    'Glasgow': '格拉斯哥', 'Stavanger': '斯塔万格', 'Bodo': '博德',
    'Trondheim': '特隆赫姆', 'Molde': '莫尔德', 'Bergen': '卑尔根',
    'Copenhagen': '哥本哈根', 'Herning': '海宁', 'Malmo': '马尔默', 'Helsinki': '赫尔辛基',
    'Sao Paulo': '圣保罗', 'Rio de Janeiro': '里约热内卢',
    'Belo Horizonte': '贝洛奥里藏特', 'Porto Alegre': '阿雷格里港',
    'Salvador': '萨尔瓦多', 'Fortaleza': '福塔莱萨', 'Santos': '桑托斯',
    'Braganca Paulista': '布拉干萨保利斯塔',
    # 2026-11-06 补充
    'Braunschweig': '不伦瑞克', 'Stockholm': '斯德哥尔摩', 'Tilburg': '蒂尔堡',
    'Oss': '奥斯', 'Venice': '威尼斯', 'Derby': '德比', 'Famalicao': '法马利康',
    # 2026-11-07 补充
    'Tosu': '鸟栖', 'Gimcheon': '金泉', 'Portsmouth': '朴次茅斯', 'Malaga': '马拉加',
    'Paderborn': '帕德博恩', 'Kristiansund': '克里斯蒂安松', 'Sittard': '锡塔德',
    'Degerfors': '代格福什', 'Alverca do Ribatejo': '阿尔韦卡', 'Salt Lake City': '盐湖城',
    'Montbeliard': '蒙贝利亚尔', 'St. Louis': '圣路易斯',
    'Orlando': '奥兰多', 'Seattle': '西雅图',
    'Venlo': '芬洛', 'Columbus': '哥伦布',
    'Daejeon': '大田', 'Shanghai': '上海', 'Bratislava': '布拉迪斯拉发',
    # 2026-11-01 补充
    'Nagasaki': '长崎', 'Ulsan': '蔚山', 'Seoul': '首尔', 'Zwolle': '兹沃勒',
    'Groningen': '格罗宁根', 'Getafe': '赫塔费', 'Frosinone': '弗洛西诺内',
    'Viseu': '维塞乌', 'Foxborough': '福克斯堡',
    'Brisbane': '布里斯班', 'Perth': '珀斯', 'Bochum': '波鸿',
    'Boras': '布罗斯', 'Deventer': '代芬特尔', 'Breda': '布雷达',
    'Almelo': '阿尔梅洛', 'Ipswich': '伊普斯威奇', 'Bolton': '博尔顿',
    'Middlesbrough': '米德尔斯堡', 'Guimaraes': '吉马良斯', 'Funchal': '丰沙尔',
    'Cottbus': '科特布斯', 'Volendam': '福伦丹', 'Elversberg': '埃弗斯堡',
    'Sheffield': '谢菲尔德',
    # 2026-11-29 补充
    'Incheon': '仁川', 'Den Haag': '海牙', 'Valencia': '瓦伦西亚', 'Athens': '雅典',
    # 2026-12-12 补充
    'Shizuoka': '静冈', 'Melbourne': '墨尔本', 'Barcelos': '巴塞卢什',
    # 2026-12-01 补充
    'Beijing': '北京', 'Kiel': '基尔', 'Johor Bahru': '新山',
    # 2026-12-10 补充
    'Bialystok': '比亚韦斯托克', 'Sint-Truiden': '圣特雷登',
    # 2026-12-17 补充
    'Belgrade': '贝尔格莱德', 'Farum': '法鲁姆',
}

GRADE_TXT = {
    'bad': '恶劣',
    'warn': '需留意',
    'ok': '正常',
}


def _get(url, timeout=20):
    req = urllib.request.Request(url, headers={
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
                      '(KHTML, like Gecko) Chrome/131.0 Safari/537.36',
        'Accept': 'application/json',
    })
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode('utf-8'))


def load_geo():
    try:
        return json.load(open(GEO_CACHE, encoding='utf-8'))
    except Exception:
        return {}


def geocode(city, cache):
    """按城市名查经纬度，命中缓存直接返回。"""
    key = city.strip().lower()
    for k, v in cache.items():
        if k.strip().lower() == key:
            return v
    url = ('https://geocoding-api.open-meteo.com/v1/search?name=%s&count=1&language=en&format=json'
           % urllib.parse.quote(city))
    try:
        js = _get(url)
        res = (js.get('results') or [None])[0]
        if not res:
            return None
        v = {'lat': res['latitude'], 'lon': res['longitude'],
             'name': res.get('name'), 'country': res.get('country')}
        cache[city] = v
        return v
    except Exception as e:
        print(f'  [geo] {city} 查询失败: {e}')
        return None


def fetch_one(lat, lon, date):
    url = ('https://api.open-meteo.com/v1/forecast?latitude=%.4f&longitude=%.4f'
           '&hourly=temperature_2m,precipitation_probability,precipitation,wind_speed_10m'
           '&wind_speed_unit=kmh'
           '&start_date=%s&end_date=%s&timezone=auto' % (lat, lon, date, date))
    js = _get(url)
    h = js.get('hourly') or {}
    times = h.get('time') or []
    pick = [i for i, t in enumerate(times) if 18 <= int(t[11:13]) <= 23]
    if not pick:
        return None

    def col(name):
        arr = h.get(name) or []
        return [arr[i] for i in pick if i < len(arr) and arr[i] is not None]

    temps, pops, rains, winds = col('temperature_2m'), col('precipitation_probability'), \
        col('precipitation'), col('wind_speed_10m')
    if not temps:
        return None
    d = {
        't_min': round(min(temps), 1), 't_max': round(max(temps), 1),
        'pop': int(max(pops) if pops else 0),
        'rain': round(max(rains) if rains else 0.0, 1),
        'wind': round(max(winds) if winds else 0.0, 1),
    }
    # 风速单位 km/h：35 km/h ≈ 5 级风（明显影响长传与射门），25 km/h ≈ 4 级
    if d['pop'] >= 70 or d['rain'] >= 5 or d['wind'] >= 35:
        d['grade'] = 'bad'
    elif d['pop'] >= 40 or d['rain'] >= 1 or d['wind'] >= 25:
        d['grade'] = 'warn'
    else:
        d['grade'] = 'ok'
    return d


def main():
    calc = json.load(open('_calc_result.json', encoding='utf-8'))
    today = calc['today']
    matches = calc.get('matches') or []
    cache = load_geo()
    out = {'date': today, 'updated': time.strftime('%Y-%m-%d %H:%M'), 'matches': {}}
    miss = []
    for m in matches:
        home = m.get('home') or ''
        city = TEAM_CITY.get(home)
        if not city:
            miss.append(home)
            continue
        geo = geocode(city, cache)
        if not geo:
            miss.append(home)
            continue
        try:
            w = fetch_one(geo['lat'], geo['lon'], today)
        except Exception as e:
            print(f'  [weather] {m.get("matchNumStr")} {home} 失败: {e}')
            continue
        if not w:
            continue
        w['city'] = CITY_ZH.get(city) or CITY_ZH.get(geo.get('name') or '') or (geo.get('name') or city)
        w['country'] = geo.get('country') or ''
        out['matches'][m.get('matchNumStr') or f'{home}vs{m.get("away")}'] = w
        time.sleep(0.35)  # 免费 API 限流友好
    json.dump(cache, open(GEO_CACHE, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    json.dump(out, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f'[天气] {today}：{len(out["matches"])}/{len(matches)} 场已取到')
    if miss:
        print(f'[天气] 缺城市映射 {len(miss)} 队：' + '、'.join(dict.fromkeys(miss)))
    bad = [k for k, v in out['matches'].items() if v['grade'] != 'ok']
    if bad:
        print('[天气] 需留意场次：' + '、'.join(
            f'{k}({GRADE_TXT[out["matches"][k]["grade"]]})' for k in bad))
    return 0


if __name__ == '__main__':
    sys.exit(main())
