import csv,glob,json
d=glob.glob('sr/FoodData*')[0]
# [fdc_id, Name, Portion, Portionsgröße, Einheit, Overrides(k,p,c,f) optional]
SPEC=[
# Getreide & Brot
(173904,'Haferflocken','Portion',50,'g'),(172688,'Vollkornbrot','Scheibe',50,'g'),(172684,'Roggenbrot','Scheibe',50,'g'),
(174918,'Pumpernickel','Scheibe',40,'g'),(168013,'Mehrkornbrot','Scheibe',50,'g'),(174924,'Toastbrot','Scheibe',25,'g'),
(175031,'Brötchen (Weizen)','Stück',55,'g'),(174987,'Croissant','Stück',60,'g'),(169064,'Laugenbrezel','Stück',90,'g'),
(171646,'Granola / Knuspermüsli','Portion',50,'g'),(169757,'Reis, weiß, gekocht','Portion',180,'g'),(169704,'Vollkornreis, gekocht','Portion',180,'g'),
(168928,'Nudeln, gekocht','Portion',220,'g'),(168910,'Vollkornnudeln, gekocht','Portion',220,'g'),(169700,'Couscous, gekocht','Portion',180,'g'),
(168917,'Quinoa, gekocht','Portion',180,'g'),(170287,'Bulgur, gekocht','Portion',180,'g'),(169761,'Weizenmehl Type 405','EL',10,'g'),
(168893,'Vollkornmehl','EL',10,'g'),(170440,'Kartoffeln, gekocht','Stück',80,'g'),(168483,'Süßkartoffel, gebacken','Stück',150,'g'),
(170698,'Pommes frites','Portion',150,'g'),(175050,'Bagel','Stück',90,'g'),
# Milch & Eier
(172217,'Vollmilch 3,5 %','Glas',200,'ml'),(172205,'Milch fettarm 1,5 %','Glas',200,'ml',(47,3.4,4.9,1.5)),
(171284,'Naturjoghurt 3,5 %','Becher',150,'g'),(171304,'Griechischer Joghurt 10 %','Becher',150,'g',(122,5,4,10)),
(170894,'Skyr','Becher',150,'g'),(172182,'Hüttenkäse','Becher',200,'g'),(171241,'Gouda','Scheibe',25,'g'),
(171251,'Emmentaler','Scheibe',25,'g'),(170845,'Mozzarella','Kugel',125,'g'),(170848,'Parmesan','EL',10,'g'),
(173420,'Feta','Portion',50,'g'),(172178,'Camembert','Portion',30,'g'),(173418,'Frischkäse','EL',20,'g'),
(170859,'Schlagsahne','EL',15,'ml'),(173410,'Butter','TL',5,'g'),(172350,'Margarine','TL',5,'g'),
(171287,'Ei','Stück',58,'g'),(173424,'Ei, hart gekocht','Stück',50,'g'),(173423,'Spiegelei','Stück',46,'g'),(172187,'Rührei','Portion',120,'g'),
(174832,'Mandeldrink ungesüßt','Glas',200,'ml'),(172446,'Sojadrink','Glas',200,'ml'),(171942,'Reisdrink','Glas',200,'ml'),
# Fleisch, Wurst, Fisch
(171077,'Hähnchenbrust','Stück',150,'g'),(171477,'Hähnchenbrust, gebraten','Stück',120,'g'),(173627,'Hähnchenschenkel ohne Haut','Stück',100,'g'),
(171098,'Putenbrust','Stück',150,'g'),(171796,'Rinderhackfleisch','Portion',125,'g'),(174036,'Hackfleisch gemischt','Portion',125,'g'),
(174763,'Rindersteak','Stück',200,'g'),(168249,'Schweinefilet','Portion',150,'g'),(168263,'Schweinekotelett, mager','Stück',150,'g'),
(167902,'Schweinehack','Portion',125,'g'),(168277,'Bacon / Speck','Scheibe',10,'g'),(168295,'Kochschinken','Scheibe',25,'g'),
(174582,'Salami','Scheibe',10,'g'),(172968,'Wiener Würstchen','Stück',50,'g'),(171620,'Bratwurst','Stück',120,'g'),
(172013,'Fleischwurst / Lyoner','Scheibe',20,'g'),(174370,'Lammhack','Portion',125,'g'),
(175167,'Lachs','Filet',125,'g'),(173709,'Thunfisch naturell (Dose)','Dose',150,'g'),(171955,'Kabeljau','Filet',150,'g'),
(173725,'Seelachs','Filet',150,'g'),(175118,'Hering, eingelegt','Portion',60,'g'),(175119,'Makrele','Filet',100,'g'),
(173717,'Forelle','Filet',120,'g'),(175179,'Garnelen','Portion',100,'g'),(172475,'Tofu natur','Portion',100,'g'),
# Gemüse
(170379,'Brokkoli','Portion',150,'g'),(170393,'Karotte','Stück',80,'g'),(170457,'Tomate','Stück',80,'g'),(168409,'Gurke','Portion',100,'g'),
(170108,'Paprika rot','Stück',150,'g'),(170427,'Paprika grün','Stück',150,'g'),(169248,'Eisbergsalat','Portion',80,'g'),(169247,'Römersalat','Portion',80,'g'),
(168462,'Spinat, roh','Portion',50,'g'),(168463,'Spinat, gekocht','Portion',150,'g'),(170000,'Zwiebel','Stück',100,'g'),(169230,'Knoblauch','Zehe',4,'g'),
(169291,'Zucchini','Stück',200,'g'),(169986,'Blumenkohl','Portion',150,'g'),(169975,'Weißkohl','Portion',150,'g'),(169977,'Rotkohl','Portion',150,'g'),
(168421,'Grünkohl','Portion',100,'g'),(169251,'Champignons','Portion',100,'g'),(169214,'Mais (Dose)','Portion',80,'g'),(170017,'Erbsen','Portion',80,'g'),
(169961,'Grüne Bohnen','Portion',150,'g'),(168389,'Spargel','Portion',200,'g'),(170383,'Rosenkohl','Portion',150,'g'),(169228,'Aubergine','Stück',250,'g'),
(169276,'Radieschen','Bund',100,'g'),(169988,'Staudensellerie','Stange',40,'g'),(169246,'Lauch','Stange',150,'g'),(168424,'Kohlrabi','Stück',250,'g'),
(169279,'Sauerkraut','Portion',150,'g'),(168558,'Gewürzgurke','Stück',40,'g'),(169145,'Rote Bete','Stück',100,'g'),(171705,'Avocado','halbe',70,'g'),
(168448,'Kürbis','Portion',200,'g'),(169387,'Rucola','Portion',30,'g'),(169295,'Butternut-Kürbis','Portion',200,'g'),
# Obst
(171688,'Apfel','Stück',150,'g'),(173944,'Banane','Stück',120,'g'),(169097,'Orange','Stück',150,'g'),(169105,'Mandarine','Stück',70,'g'),
(167762,'Erdbeeren','Portion',150,'g'),(171711,'Heidelbeeren','Portion',125,'g'),(167755,'Himbeeren','Portion',125,'g'),(174683,'Weintrauben','Portion',125,'g'),
(169118,'Birne','Stück',160,'g'),(169928,'Pfirsich','Stück',150,'g'),(169949,'Pflaume','Stück',35,'g'),(171719,'Kirschen','Portion',125,'g'),
(168153,'Kiwi','Stück',75,'g'),(169124,'Ananas','Portion',150,'g'),(169910,'Mango','Stück',200,'g'),(167765,'Wassermelone','Portion',250,'g'),
(169911,'Honigmelone','Portion',200,'g'),(171697,'Aprikose','Stück',35,'g'),(168165,'Rosinen','EL',15,'g'),(168191,'Datteln','Stück',24,'g'),
(174665,'Feigen, getrocknet','Stück',20,'g'),(173941,'Aprikosen, getrocknet','Stück',8,'g'),(171695,'Apfelmus ungesüßt','Portion',100,'g'),
(169134,'Granatapfel','Portion',100,'g'),(174673,'Grapefruit','halbe',150,'g'),(167747,'Zitronensaft','EL',15,'ml'),
# Hülsenfrüchte, Nüsse, Samen, Öle
(172421,'Linsen, gekocht','Portion',150,'g'),(173800,'Kichererbsen (Dose)','Portion',120,'g'),(174285,'Kidneybohnen (Dose)','Portion',120,'g'),
(173735,'Schwarze Bohnen, gekocht','Portion',120,'g'),(175204,'Weiße Bohnen (Dose)','Portion',120,'g'),(174289,'Hummus','EL',20,'g'),(168411,'Edamame','Portion',100,'g'),
(170567,'Mandeln','Handvoll',25,'g'),(170187,'Walnüsse','Handvoll',25,'g'),(170162,'Cashewkerne','Handvoll',25,'g'),(170581,'Haselnüsse','Handvoll',25,'g'),
(174262,'Erdnüsse, geröstet, gesalzen','Handvoll',25,'g'),(174266,'Erdnussbutter','EL',15,'g'),(170562,'Sonnenblumenkerne','EL',10,'g'),
(170556,'Kürbiskerne','EL',10,'g'),(170554,'Chiasamen','EL',10,'g'),(169414,'Leinsamen','EL',10,'g'),(170150,'Sesam','EL',10,'g'),
(170184,'Pistazien','Handvoll',25,'g'),(170178,'Macadamia','Handvoll',25,'g'),(170569,'Paranüsse','Stück',5,'g'),(170170,'Kokosraspel','EL',8,'g'),
(171413,'Olivenöl','EL',10,'ml'),(172336,'Rapsöl','EL',10,'ml'),(171017,'Sonnenblumenöl','EL',10,'ml'),(171412,'Kokosöl','EL',10,'g'),(171009,'Mayonnaise','EL',15,'g'),
# Süßes, Snacks
(169655,'Zucker','TL',5,'g'),(169640,'Honig','TL',10,'g'),(169641,'Marmelade / Konfitüre','TL',10,'g'),(167587,'Vollmilchschokolade','Riegel',25,'g'),
(170273,'Zartbitterschokolade 70–85 %','Riegel',20,'g'),(167989,'Fruchtgummi','Portion',25,'g'),(167575,'Vanilleeis','Kugel',60,'g'),
(172819,'Butterkekse','Stück',8,'g'),(172704,'Rührkuchen','Stück',70,'g'),(174934,'Schokoladenkuchen','Stück',80,'g'),(175062,'Donut, glasiert','Stück',60,'g'),
(169677,'Kartoffelchips','Portion',30,'g'),(167555,'Salzbrezeln','Portion',30,'g'),(167959,'Popcorn (ungezuckert)','Portion',20,'g'),
(168000,'Nuss-Nougat-Creme','Portion',15,'g'),(169593,'Kakaopulver','TL',5,'g'),(169661,'Ahornsirup','EL',20,'ml'),
# Getränke
(171890,'Kaffee schwarz','Tasse',200,'ml'),(173227,'Schwarzer Tee','Tasse',200,'ml'),(174852,'Cola','Dose',330,'ml'),
(169098,'Orangensaft','Glas',200,'ml'),(173933,'Apfelsaft','Glas',200,'ml'),(168746,'Bier','Flasche',500,'ml'),
(173190,'Rotwein','Glas',200,'ml'),(174837,'Weißwein','Glas',200,'ml'),(173180,'Proteinpulver (Whey)','Messlöffel',30,'g'),
# Fertiges & Saucen
(170317,'Pizza Margherita (TK)','Pizza',350,'g'),(170693,'Hamburger','Stück',110,'g'),(170691,'Cheeseburger','Stück',120,'g'),
(171192,'Tomatensauce (Fertig)','Portion',125,'g'),(168556,'Ketchup','EL',15,'g'),(172234,'Senf','TL',5,'g'),(174064,'Hühnersuppe mit Nudeln','Teller',250,'ml'),
]
NID={'k':1008,'p':1003,'c':1005,'f':1004,'fi':1079,'su':2000,'na':1093,'vc':1162,'vd':1114,'b12':1178,'fol':1177,'ca':1087,'fe':1089,'mg':1090,'ka':1092,'zn':1095}
ids={str(s[0]) for s in SPEC}; want={str(v) for v in NID.values()}
names={r['fdc_id']:r['description'] for r in csv.DictReader(open(d+'/food.csv')) if r['fdc_id'] in ids}
val={}
for r in csv.DictReader(open(d+'/food_nutrient.csv')):
    if r['fdc_id'] in ids and r['nutrient_id'] in want: val[(r['fdc_id'],r['nutrient_id'])]=float(r['amount'])
out=[];miss=[]
assert len(ids)==len(SPEC),'dup ids'
for s in SPEC:
    fid,n,pn,pg,u=s[:5];fid=str(fid)
    if fid not in names: miss.append(fid);continue
    g=lambda k:val.get((fid,str(NID[k])))
    r=lambda x,d=1:None if x is None else round(x,d)
    fi=g('fi') or 0
    k,p,c,f=g('k'),g('p'),g('c'),g('f')
    c=max(0,(c or 0)-fi)  # deutsche Kennzeichnung: KH ohne Ballaststoffe
    o=dict(n=n,k=round(k or 0),p=r(p or 0),c=r(c),f=r(f or 0),u=u,pn=pn,pg=pg,src='USDA '+fid)
    if len(s)>5: o['k'],o['p'],o['c'],o['f']=s[5]
    x={}
    for kk in ['fi','su','vc','vd','b12','fol','ca','fe','mg','ka','zn']:
        v=g(kk)
        if v is not None: x[kk]=r(v,2 if kk in('vd','b12','fe','zn') else 1)
    if g('na') is not None: x['sa']=round(g('na')*2.5/1000,2)
    o['x']=x;out.append(o)
print('foods',len(out),'missing',miss)
json.dump(out,open('/home/user/kalorien-app/lebensmittel.json','w'),ensure_ascii=False,separators=(',',':'))
import os;print(os.path.getsize('/home/user/kalorien-app/lebensmittel.json'),'bytes')
for o in out:
    if o['n'] in('Haferflocken','Brokkoli','Lachs','Vollmilch 3,5 %','Ei','Banane','Rinderhackfleisch','Kaffee schwarz'):print(o['n'],o['k'],o['p'],o['c'],o['f'],o['x'])
# US-Anreicherung (Folsäure/Eisen/Calcium im Mehl) auf deutsches Niveau zurücksetzen
FIX={'Toastbrot':dict(fol=30,fe=1.2,ca=40),'Brötchen (Weizen)':dict(fol=30,fe=1.2,ca=30),'Croissant':dict(fol=30,fe=1.0),
'Roggenbrot':dict(fol=35,fe=1.8),'Mehrkornbrot':dict(fol=40,fe=2.0,ca=50),'Vollkornbrot':dict(ca=50),'Laugenbrezel':dict(fe=1.2),'Hamburger':dict(fol=25,fe=2.5)}
for o in out:
    if o['n'] in FIX: o['x'].update(FIX[o['n']]); o['src']+=' (ohne US-Anreicherung)'
json.dump(out,open('/home/user/kalorien-app/lebensmittel.json','w'),ensure_ascii=False,separators=(',',':'))
print('fixed',sum(o['n'] in FIX for o in out))
