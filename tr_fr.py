# Builds the French edition (les-alizes.html) from trade-winds.html by exact text replacement.
# Each pair must match at least once; the build stops if the English source has changed under it.
import sys
src=open('trade-winds.html').read()
s=src
miss=[]
def R(a,b):
    global s
    if a not in s: miss.append(a[:90]); return
    s=s.replace(a,b)

# ---------- page markup ----------
R('<html lang="en">','<html lang="fr">')
R('<title>Trade Winds</title>','<title>Les Alizés</title>')
R('<h1>Trade Winds</h1>','<h1>Les Alizés</h1>')
R('<h2>Trade Winds</h2>','<h2>Les Alizés</h2>')
R('aria-label="Time speed"','aria-label="Vitesse du temps"')
R('<button id="saveBtn" aria-label="Save or load a voyage">Save</button><button id="helpBtn" aria-label="How to play">?</button>','<button id="saveBtn" aria-label="Enregistrer ou charger un voyage">Journal</button><button id="helpBtn" aria-label="Comment jouer">?</button>')
R('aria-label="Sea chart. Click or tap to set a course."','aria-label="Carte marine. Cliquez ou touchez pour fixer un cap."')
R('<b id="wLine">Wind</b>','<b id="wLine">Vent</b>')
R('aria-label="Minimap. Click to set a course."','aria-label="Mini-carte. Cliquez pour fixer un cap."')
R('aria-label="Zoom in"','aria-label="Zoom avant"')
R('aria-label="Zoom out"','aria-label="Zoom arrière"')
R('<button id="dockBtn" hidden>Enter port</button>','<button id="dockBtn" hidden>Entrer au port</button>')
R('<button id="followBtn" hidden>Follow the dolphins</button>','<button id="followBtn" hidden>Suivre les dauphins</button>')
R('aria-label="Turn to port"','aria-label="Virer à bâbord"')
R('<button id="sailDown">Reef</button>','<button id="sailDown">Réduire</button>')
R('<span>Sails</span><b id="sailName">Half</b>','<span>Voiles</span><b id="sailName">Mi-voile</b>')
R('<button id="sailUp">Hoist</button>','<button id="sailUp">Hisser</button>')
R('aria-label="Turn to starboard"','aria-label="Virer à tribord"')
R('<h2>Your chart</h2>','<h2>Votre carte</h2>')
R('<button class="pbtn" id="chartClose">Close</button>','<button class="pbtn" id="chartClose">Fermer</button>')
R('<p>Sail a small merchant ship across a wide, uncharted sea of islands, atolls and a long western mainland. Buy goods where they are made and sell them where they are wanted. If a cabin is free, take on a passenger for a little extra coin.</p>',
  '<p>Menez un petit navire marchand sur une vaste mer inconnue, semée d’îles et d’atolls et bordée à l’ouest par un long continent. Achetez les marchandises là où on les produit, revendez-les là où on les réclame, et si une cabine est libre, prenez un passager pour arrondir vos gains.</p>')
R('<span>Home culture</span><div class="seg" id="cultSeg" role="group" aria-label="Home culture"><button data-c="norse">Norse</button><button data-c="euro">European</button><button data-c="china">Chinese</button><button data-c="arab">Arab</button><button data-c="poly">Polynesian</button></div>',
  '<span>Culture d’origine</span><div class="seg" id="cultSeg" role="group" aria-label="Culture d’origine"><button data-c="norse">Nordique</button><button data-c="euro">Européenne</button><button data-c="china">Chinoise</button><button data-c="arab">Arabe</button><button data-c="poly">Polynésienne</button></div>')
R('<span>Map size</span><div class="seg" id="sizeSeg" role="group" aria-label="Map size"><button data-size="standard">Standard</button><button data-size="large">Large</button><button data-size="huge">Huge</button></div>',
  '<span>Taille de la carte</span><div class="seg" id="sizeSeg" role="group" aria-label="Taille de la carte"><button data-size="standard">Standard</button><button data-size="large">Grande</button><button data-size="huge">Immense</button></div>')
HELP=[
('<li><b>The wind decides your speed.</b> You cannot sail into the red wedge, within about 40° of where the wind comes from. Beam and broad reaches (wind on your side or behind your shoulder) are fastest.</li>',
 '<li><b>Le vent décide de votre vitesse.</b> Impossible de remonter dans le secteur rouge, à moins de 40° environ de la direction d’où vient le vent. Le vent de travers et le grand largue (vent sur le côté ou par l’arrière de l’épaule) sont les allures les plus rapides.</li>'),
('<li><b>Click or tap the sea</b> to set a course. The autopilot tacks upwind for you. Click a harbour to sail in and dock automatically.</li>',
 '<li><b>Cliquez ou touchez la mer</b> pour fixer un cap. Le pilote automatique tire des bords pour remonter au vent. Cliquez sur un port pour y entrer et accoster automatiquement.</li>'),
('<li><b>Steer by hand</b> with <kbd>←</kbd> <kbd>→</kbd> or <kbd>A</kbd> <kbd>D</kbd>. Hoist or reef sails with <kbd>↑</kbd> <kbd>↓</kbd>. Dock with <kbd>E</kbd>. Zoom with the mouse wheel or <kbd>+</kbd> <kbd>−</kbd>, and set time speed with <kbd>1</kbd>–<kbd>4</kbd>.</li>',
 '<li><b>Barrez à la main</b> avec <kbd>←</kbd> <kbd>→</kbd> ou <kbd>A</kbd> <kbd>D</kbd>. Hissez ou réduisez la voilure avec <kbd>↑</kbd> <kbd>↓</kbd>. Accostez avec <kbd>E</kbd>. Zoomez avec la molette ou <kbd>+</kbd> <kbd>−</kbd>, et réglez la vitesse du temps avec <kbd>1</kbd> à <kbd>5</kbd>.</li>'),
('<li><b>Storms:</b> tropical cyclones roam the tropics and snowstorms sweep the north. Both batter the hull, more with every sail you carry, so reef or furl to ride them out. The calm eye of a cyclone does no harm.</li>',
 '<li><b>Tempêtes :</b> les cyclones tropicaux rôdent sous les tropiques et les tempêtes de neige balaient le Nord. Les deux malmènent la coque, d’autant plus que vous portez de toile : réduisez ou ferlez pour les essuyer. L’œil calme d’un cyclone est sans danger.</li>'),
('<li><b>In port</b> you can visit four businesses: the <b>market</b> for goods and supplies, the <b>cartographer</b> to sell or buy charts, the <b>pub</b> for contracts (freight, passengers, surveys and expeditions to find landmarks), and the <b>shipyard</b> for repairs, upgrades and new ships. A rainwater catcher saves water, and fishing gear lets you restock provisions by sailing through schools of fish.</li>',
 '<li><b>Au port</b>, quatre adresses vous attendent : le <b>marché</b> pour les marchandises et l’avitaillement, la <b>cartographe</b> pour vendre ou acheter des cartes, l’<b>auberge</b> pour les contrats (fret, passagers, relevés et expéditions à la recherche de sites remarquables) et le <b>chantier naval</b> pour les réparations, les améliorations et les navires neufs. Un récupérateur d’eau de pluie économise l’eau, et un équipement de pêche permet de refaire des vivres en traversant les bancs de poissons.</li>'),
('<li><b>Feed the crew.</b> Your crew of 4 and any passengers eat provisions and drink water every day. A full larder lasts weeks, but supplies share the hold with cargo, and passengers eat too. Run dry for two days and the crew mutinies.</li>',
 '<li><b>Nourrissez l’équipage.</b> Vos marins et vos passagers mangent des vivres et boivent de l’eau chaque jour. Un garde-manger plein tient des semaines, mais les provisions partagent la cale avec la cargaison, et les passagers mangent aussi. Deux jours à sec, et l’équipage se mutine.</li>'),
('<li><b>The sea is uncharted.</b> Grey fog covers everything you haven\'t seen. Sail out to reveal coasts, harbours and landmarks. Lighthouses light up a wide stretch of sea once you find them, and a cartographer in any port buys charts of new landmarks and soundings of open sea.</li>',
 '<li><b>La mer est inconnue.</b> Un brouillard gris recouvre tout ce que vous n’avez pas vu. Naviguez pour révéler côtes, ports et sites remarquables. Une fois découverts, les phares éclairent une large étendue de mer, et la cartographe de chaque port achète les cartes des nouveaux sites et les sondages du large.</li>'),
('<li><b>Hazards:</b> coral reefs (turquoise, dotted with coral) tear at the hull. Sandbanks (pale sand) slow you to a crawl. Rocks and northern icebergs stop you dead. The autopilot only avoids hazards you have already charted.</li>',
 '<li><b>Dangers :</b> les récifs coralliens (turquoise, parsemés de corail) déchirent la coque. Les bancs de sable (sable pâle) vous ralentissent à l’extrême. Les rochers et les icebergs du Nord vous arrêtent net. Le pilote automatique n’évite que les dangers déjà portés sur votre carte.</li>'),
('<li><b>Each culture has its own goods:</b> Norse furs, amber and whale oil; European cloth and wine; Chinese tea, silk and porcelain; Arab spices, coffee, incense and sugar; Polynesian pearls, copra and rum. Grain, timber and tools are staples that every harbour buys and sells, at slim margins. Small harbours sell their specialties but buy only staples, market towns also buy a few wanted goods, and great ports buy everything. A full hold and a damaged hull slow you down.</li>',
 '<li><b>Chaque culture a ses marchandises :</b> fourrures, ambre et huile de baleine nordiques ; étoffes et vin européens ; thé, soie et porcelaine chinois ; épices, café, encens et sucre arabes ; perles, coprah et rhum polynésiens. Céréales, bois et outils sont des denrées de base que tous les ports achètent et vendent, avec de faibles marges. Les petits ports vendent leurs spécialités mais n’achètent que les denrées de base, les bourgs marchands achètent aussi quelques marchandises recherchées, et les grands ports achètent de tout. Une cale pleine et une coque abîmée vous ralentissent.</li>'),
('<li><b>Science:</b> pubs in great ports offer science contracts. Naturalists ask you to sail close to and tag whales, turtles, manta rays, sharks, seals or orcas. Oceanographers need you to linger at three marked stations while they sample the water. Both bring people and equipment aboard and pay only when you bring them back.</li>',
 '<li><b>Science :</b> les auberges des grands ports proposent des contrats scientifiques. Des naturalistes vous demandent d’approcher baleines, tortues, raies mantas, requins, phoques ou orques pour les baguer. Des océanographes ont besoin que vous vous attardiez à trois stations marquées pendant qu’ils prélèvent l’eau. Tous embarquent avec leur matériel et ne paient qu’à votre retour au port.</li>'),
('<li><b>Diplomacy:</b> you start with your home culture\'s trust. Foreign harbours sell you only staples until you carry an envoy on a diplomatic mission from a pub. A trade mission then opens their full range, and their smaller harbours will buy any goods.</li>',
 '<li><b>Diplomatie :</b> vous partez avec la confiance de votre culture d’origine. Les ports étrangers ne vous vendent que des denrées de base tant que vous n’avez pas conduit un émissaire lors d’une mission diplomatique proposée dans une auberge. Une mission commerciale ouvre ensuite toute leur gamme, et leurs plus petits ports achètent alors n’importe quelle marchandise.</li>'),
('<li><b>Shipyards differ by region.</b> Tropical yards build Polynesian double canoes, outrigger proas and dhows. Temperate yards build junks, dhows and brigantines, and northern yards build knarrs and whalers. Major harbours also build clippers and East Indiamen. Every yard has one European design too. Each ship has its own strengths and weaknesses.</li>',
 '<li><b>Chaque culture a ses chantiers navals.</b> Les Polynésiens construisent des pirogues doubles et des praos, les Arabes des boutres et des baghlas, les Chinois des jonques et des lorchas, les Nordiques des knarrs et des baleiniers, et les Européens des sloops, cotres, goélettes et brigantins. Les grands ports européens construisent aussi des clippers et des navires des Indes. Chaque navire a ses forces et ses faiblesses.</li>'),
('<li><b>Pirates</b> prowl the open sea. They only chase ships with a hold at least half full of trade goods and at least 250 gold aboard. They take some of your goods and gold, never your water or provisions, and they leave the crew unhurt, though the boarding damages your hull. Outsail them, run for a harbour, or fit swivel guns and hidden compartments.</li>',
 '<li><b>Des pirates</b> rôdent au large. Ils ne prennent en chasse que les navires dont la cale est au moins à moitié pleine de marchandises et qui ont au moins 250 pièces d’or à bord. Ils emportent une partie de vos marchandises et de votre or, jamais votre eau ni vos vivres, et ne blessent pas l’équipage, mais l’abordage abîme la coque. Distancez-les, filez vers un port, ou équipez-vous de pierriers et de compartiments secrets.</li>'),
('<li><b>Dolphins are rare.</b> Sail close to a pod and it will escort you for about a day, leading toward the harbour that suits you best: your passengers\' destination, a buyer for your cargo, or fresh supplies. While they swim with you, you gain speed and the autopilot steers around shoals and whales.</li>',
 '<li><b>Les dauphins sont rares.</b> Approchez-vous d’un groupe et il vous escortera environ une journée vers le port qui vous convient le mieux : la destination de vos passagers, un acheteur pour votre cargaison ou de quoi vous ravitailler. Tant qu’ils nagent avec vous, vous gagnez de la vitesse et le pilote automatique contourne hauts-fonds et baleines.</li>'),
('<li>Watch for wildlife: gulls, sea turtles on tropical reefs, manta rays, penguins, seals and orca pods in the cold north, and schools of sardines, salmon and tuna that scatter from your hull and from hunting sharks.</li>',
 '<li>Guettez la faune : mouettes, tortues de mer sur les récifs tropicaux, raies mantas, manchots, phoques et groupes d’orques dans le froid du Nord, et bancs de sardines, de saumons et de thons qui s’égaillent devant votre coque et devant les requins en chasse.</li>'),
('<li><b>Whales</b> cruise slowly and dive from time to time. They won\'t chase you, but hitting a surfaced whale damages your hull.</li>',
 '<li><b>Les baleines</b> croisent lentement et plongent de temps à autre. Elles ne vous poursuivront pas, mais heurter une baleine en surface endommage la coque.</li>'),
('<p class="note">Every voyage starts on a newly generated map. The wind follows the great belts: light, fickle airs at the equator, steady trade winds blowing toward the equator across the subtropics, a calmer band of horse latitudes, and strong westerlies toward the poles. On standard and large maps the equator is the southern edge; a huge map spans both hemispheres, with the tropics in the middle and cold seas at the top and bottom. Speed and direction wander a little. Watch the wind card for veering or backing.</p>',
 '<p class="note">Chaque voyage commence sur une carte nouvellement générée. Le vent suit les grandes ceintures : airs légers et capricieux à l’équateur, alizés réguliers soufflant vers l’équateur sous les subtropiques, une bande plus calme aux latitudes des chevaux, et de forts vents d’ouest vers les pôles. Sur les cartes standard et grande, l’équateur borde le sud ; une carte immense couvre les deux hémisphères, avec les tropiques au centre et les mers froides en haut et en bas. Force et direction varient un peu : surveillez l’encart du vent pour voir s’il refuse ou adonne.</p>'),
(' Show day and night at sea (one cycle every four days)</label>',' Afficher le jour et la nuit en mer (un cycle tous les quatre jours)</label>'),
('<button class="sail" id="startBtn">Go ashore</button>','<button class="sail" id="startBtn">Descendre à terre</button>'),
('min-height:44px">Abandon this voyage and start on a new map</button>','min-height:44px">Abandonner ce voyage et partir sur une nouvelle carte</button>'),
("<h2>Captain's log</h2>",'<h2>Journal de bord</h2>'),
('<h3 class="bh">Backups</h3>','<h3 class="bh">Sauvegardes</h3>'),
('<button class="pbtn" id="exportBtn">Download save file</button><button class="pbtn" id="copyBtn">Copy save code</button><label class="pbtn filebtn">Load from file<input',
 '<button class="pbtn" id="exportBtn">Télécharger la sauvegarde</button><button class="pbtn" id="copyBtn">Copier le code</button><label class="pbtn filebtn">Charger un fichier<input'),
('<summary>Paste a save code</summary><textarea id="pasteCode" rows="3" aria-label="Save code"></textarea><button class="pbtn" id="pasteLoad">Load this code</button>',
 '<summary>Coller un code de sauvegarde</summary><textarea id="pasteCode" rows="3" aria-label="Code de sauvegarde"></textarea><button class="pbtn" id="pasteLoad">Charger ce code</button>'),
('<p class="note">Your voyage is saved automatically each time you dock and every three days at sea.</p>','<p class="note">Votre voyage est enregistré automatiquement à chaque escale et tous les trois jours en mer.</p>'),
('<button class="sail" id="savesClose">Back to the voyage</button>','<button class="sail" id="savesClose">Retour au voyage</button>'),
]
for a,b in HELP:R(a,b)

# ---------- small helpers and units ----------
R("const fmtWk=d=>d>=14?(d/7).toFixed(1)+' wk':d.toFixed(1)+' d',wkLong=d=>d>=14?(d/7).toFixed(1)+' weeks':d.toFixed(1)+' days';",
  "const fmtWk=d=>d>=14?(d/7).toFixed(1)+' sem':d.toFixed(1)+' j',wkLong=d=>d>=14?(d/7).toFixed(1)+' semaines':d.toFixed(1)+' jours';\nconst deF=n=>/^[aeiouyhéèêàâîôû]/i.test(n)?'d’'+n:'de '+n;")
R("return['N','NE','E','SE','S','SW','W','NW'][Math.round(d/45)%8]","return['N','NE','E','SE','S','SO','O','NO'][Math.round(d/45)%8]")
R("const SIZES={standard:{w:12000,h:8000,ports:16,n:'Standard'},large:{w:24000,h:16000,ports:30,n:'Large'},huge:{w:36000,h:24000,ports:42,n:'Huge'}};",
  "const SIZES={standard:{w:12000,h:8000,ports:16,n:'Standard'},large:{w:24000,h:16000,ports:30,n:'Grande'},huge:{w:36000,h:24000,ports:42,n:'Immense'}};")
R("const andList=a=>a.length<2?a.join(''):a.slice(0,-1).join(', ')+' and '+a[a.length-1];","const andList=a=>a.length<2?a.join(''):a.slice(0,-1).join(', ')+' et '+a[a.length-1];")
R("function posName(a){return a<40?'In irons, sails luffing':a<60?'Close-hauled':a<80?'Close reach':a<100?'Beam reach':a<150?'Broad reach':'Running downwind'}",
  "function posName(a){return a<40?'Vent debout, voiles en ralingue':a<60?'Au près':a<80?'Bon plein':a<100?'Vent de travers':a<150?'Grand largue':'Vent arrière'}")
R("const BELTS=[{n:'Doldrums'},{n:'Trade winds'},{n:'Horse latitudes'},{n:'Westerlies'}];","const BELTS=[{n:'Pot-au-noir'},{n:'Alizés'},{n:'Latitudes des chevaux'},{n:'Vents d’ouest'}];")
R("const STORMN={cyclone:'tropical cyclone',snow:'snowstorm'};","const STORMN={cyclone:'cyclone tropical',snow:'tempête de neige'};")
R("SLOTN={auto:'Autosave',slot1:'Slot 1',slot2:'Slot 2',slot3:'Slot 3'};","SLOTN={auto:'Sauvegarde auto',slot1:'Emplacement 1',slot2:'Emplacement 2',slot3:'Emplacement 3'};")

# ---------- goods ----------
for a,b in [("n:'Provisions'","n:'Vivres'"),("n:'Fresh water'","n:'Eau douce'"),("n:'Grain'","n:'Céréales'"),("n:'Timber'","n:'Bois'"),("n:'Tools'","n:'Outils'"),("n:'Cloth'","n:'Étoffes'"),("n:'Wine'","n:'Vin'"),
            ("n:'Furs'","n:'Fourrures'"),("n:'Amber'","n:'Ambre'"),("n:'Whale oil'","n:'Huile de baleine'"),("n:'Tea'","n:'Thé'"),("n:'Silk'","n:'Soie'"),("n:'Porcelain'","n:'Porcelaine'"),
            ("n:'Spices'","n:'Épices'"),("n:'Coffee'","n:'Café'"),("n:'Incense'","n:'Encens'"),("n:'Sugar'","n:'Sucre'"),("n:'Pearls'","n:'Perles'"),("n:'Copra'","n:'Coprah'"),("n:'Rum'","n:'Rhum'")]:R(a,b)
R("const TIERN={small:'small harbour',medium:'market town',large:'great port'};","const TIERN={small:'petit port',medium:'bourg marchand',large:'grand port'};")

# ---------- landmarks and old name tables ----------
for a,b in [("'Cape Lantern'","'Cap Lanterne'"),("'Northlight'","'Feu du Nord'"),("'Gull Point Light'","'Phare de la Pointe aux Mouettes'"),("\"Saint Elsa's Light\"","'Phare Sainte-Elsa'"),
            ("'Greywatch Light'","'Phare de Guet-Gris'"),("'Cape Sorrow Light'","'Phare du Cap Chagrin'"),("'Beacon Rock'","'Roche du Fanal'"),("'Lamplighter Point'","'Pointe de l’Allumeur'"),("'Southstar Light'","'Phare de l’Étoile du Sud'"),
            ("'Marrow Head Light'","'Phare de la Tête de Marrow'"),("'Widow Point Light'","'Phare de la Pointe de la Veuve'"),("'Storm Hook Light'","'Phare du Croc des Tempêtes'"),("'Ember Peak'","'Pic de Braise'"),
            ("\"The Needle's Eye\"","'Le Chas de l’Aiguille'"),("'The Drowned Gate'","'La Porte Noyée'"),("'The Broken Bridge'","'Le Pont Brisé'"),("'The Whale Gate'","'La Porte des Baleines'"),("'The Keyhole'","'Le Trou de Serrure'"),
            ("'wreck of the Lark'","'épave de l’Alouette'"),("'wreck of the Patience'","'épave de la Patience'"),("'wreck of the Aurora'","'épave de l’Aurore'"),("'wreck of the Gray Gull'","'épave de la Mouette Grise'"),
            ("'wreck of the Constant'","'épave du Constant'"),("'wreck of the Merrybell'","'épave de la Gaie Cloche'"),("'wreck of the Tern'","'épave de la Sterne'"),("'wreck of the Hope of Oldwick'","'épave de l’Espoir d’Oldwick'"),
            ("'wreck of the Salt Rose'","'épave de la Rose de Sel'"),("'wreck of the Kittiwake'","'épave de la Mouette Tridactyle'"),("'wreck of the Fair Winifred'","'épave de la Belle Winifred'"),("'wreck of the Lodestar'","'épave de l’Étoile Polaire'"),
            ("'Old Sun Temple'","'Vieux Temple du Soleil'"),("'Broken Watchtower'","'Tour de Guet en Ruine'"),("'Cairn of Kings'","'Cairn des Rois'"),("'Moon Stair'","'Escalier de la Lune'"),("'Hall of Tides'","'Salle des Marées'"),
            ("'Sunken Abbey'","'Abbaye Engloutie'"),("'Giants Causeway Ruins'","'Ruines de la Chaussée des Géants'"),("'Fallen Lighthouse'","'Phare Effondré'"),("'Lost Observatory'","'Observatoire Perdu'"),
            ("'The Standing Stones'","'Les Pierres Levées'"),("'The Frozen Spire'","'La Flèche Gelée'")]:R(a,b)
R("const KINDS=[['Merchant',1],['Pilgrim',.85],['Botanist',1],['Sailor on leave',.9],['Cartographer',1],['Courier',1.45]];",
  "const KINDS=[['Merchant',1],['Pilgrim',.85],['Botanist',1],['Sailor on leave',.9],['Cartographer',1],['Courier',1.45]];\nconst KFR={Merchant:'Un marchand',Pilgrim:'Un pèlerin',Botanist:'Une botaniste','Sailor on leave':'Un marin en permission',Cartographer:'Une cartographe',Courier:'Un messager'};")
R("return`${p.name} (uncharted, ${d>5000?'very far ':d>2500?'far ':''}${compass(Math.atan2(p.y-from.y,p.x-from.x))})`",
  "return`${p.name} (inexploré, ${d>5000?'très loin au ':d>2500?'loin au ':'au '}${compass(Math.atan2(p.y-from.y,p.x-from.x))})`")
R("const PUBS=['The Salty Gull','The Drowned Lantern','The Copper Kettle',\"The Mermaid's Purse\",'The Wandering Albatross','The Three Anchors','The Leaky Barrel','The Gilded Compass','The Tarred Rope','The Lame Parrot','The Lucky Kraken','The Fogbound','The Brass Bell','The Gull and Anchor','The Rusty Hook','The Last Lantern'];",
  "const PUBS=['La Mouette Salée','La Lanterne Noyée','La Bouilloire de Cuivre','La Bourse de la Sirène','L’Albatros Vagabond','Les Trois Ancres','Le Tonneau Percé','La Boussole Dorée','Le Cordage Goudronné','Le Perroquet Boiteux','Le Kraken Chanceux','La Brume','La Cloche de Laiton','La Mouette et l’Ancre','Le Croc Rouillé','La Dernière Lanterne'];")

# ---------- cultures ----------
R("land:'in the cold north',pub:'Mead hall'","land:'dans le grand Nord',pub:'Salle à hydromel'")
R("pubs:['The Longhouse','The Horn and Hearth',\"The Raven's Rest\",'The Whale Road','The Iron Kettle','The Frost Hall','The Silver Herring','The Antler'],",
  "pubs:['La Longue Maison','La Corne et l’Âtre','Le Repos du Corbeau','La Route des Baleines','Le Chaudron de Fer','La Halle du Givre','Le Hareng d’Argent','Le Bois de Cerf'],")
R("pubLine:'Skalds sing of far shores while captains trade rumours over horns of mead, and agents carve contracts on the posts.'",
  "pubLine:'Les scaldes chantent les rivages lointains, les capitaines échangent des rumeurs autour de cornes d’hydromel, et les agents gravent les contrats sur les poteaux.'")
R("land:'on the temperate seas',pub:'Tavern'","land:'sur les mers tempérées',pub:'Taverne'")
R("pubs:['The Salty Gull','The Drowned Lantern','The Copper Kettle',\"The Mermaid's Purse\",'The Wandering Albatross','The Three Anchors','The Leaky Barrel','The Gilded Compass','The Tarred Rope','The Lucky Kraken'],",
  "pubs:['La Mouette Salée','La Lanterne Noyée','La Bouilloire de Cuivre','La Bourse de la Sirène','L’Albatros Vagabond','Les Trois Ancres','Le Tonneau Percé','La Boussole Dorée','Le Cordage Goudronné','Le Kraken Chanceux'],")
R("pubLine:'Captains swap rumours over rum, and agents pin contracts to the wall.'","pubLine:'Les capitaines échangent des rumeurs autour d’un verre de rhum, et les agents épinglent les contrats au mur.'")
R("land:'on the eastern seas',pub:'Teahouse'","land:'sur les mers de l’Est',pub:'Maison de thé'")
R("pubs:['The Jade Teahouse','The Floating Lotus','The Golden Carp','The Moon Gate','The Bamboo Pavilion','The Hall of Fair Winds','The Willow Courtyard','The Kingfisher House'],",
  "pubs:['La Maison de Thé de Jade','Le Lotus Flottant','La Carpe Dorée','La Porte de Lune','Le Pavillon de Bambou','La Salle des Bons Vents','La Cour des Saules','La Maison du Martin-Pêcheur'],")
R("pubLine:'Merchants bargain over porcelain cups of tea, and the guild clerk keeps the contract ledger.'","pubLine:'Les marchands négocient autour de tasses de thé en porcelaine, et le commis de la guilde tient le registre des contrats.'")
R("land:'on the monsoon coast',pub:'Coffee house'","land:'sur la côte de la mousson',pub:'Maison du café'")
R("pubs:['The Twin Palms Coffee House','The Spice Courtyard','The Lantern Caravanserai','The Date Palm','The Incense Court',\"The Captains' Majlis\",'The Blue Door','The Pearl Divers'],",
  "pubs:['Le Café des Palmiers Jumeaux','La Cour des Épices','Le Caravansérail des Lanternes','Le Dattier','La Cour de l’Encens','Le Majlis des Capitaines','La Porte Bleue','Les Pêcheurs de Perles'],")
R("pubLine:'Captains sip cardamom coffee on carpets in the shade, and a broker reads out the contracts.'","pubLine:'Les capitaines sirotent un café à la cardamome sur des tapis à l’ombre, et un courtier lit les contrats à voix haute.'")
R("land:'among the tropical islands',pub:'Kava house'","land:'parmi les îles tropicales',pub:'Maison du kava'")
R("pubs:['The Kava Circle','The Great Canoe House','The Starlit Fale',\"The Navigator's Hut\",'The Reef Fire','The Shell Lodge','The Breadfruit Tree','The Frigatebird'],",
  "pubs:['Le Cercle du Kava','La Grande Maison des Pirogues','Le Fale sous les Étoiles','La Case du Navigateur','Le Feu du Récif','La Loge aux Coquillages','L’Arbre à Pain','La Frégate'],")
R("pubLine:'Navigators chant star paths around the kava bowl, and the chief’s herald calls out who needs a passage.'","pubLine:'Les navigateurs psalmodient les chemins d’étoiles autour du bol de kava, et le héraut du chef annonce qui cherche un passage.'")
R("const harbourOf=p=>p.tier==='small'?`a small ${adjOf(p.c||'euro')} harbour`:p.tier==='large'?`a great ${adjOf(p.c||'euro')} port`:`${CULT[p.c||'euro'].a} market town`;",
  "const harbourOf=p=>p.tier==='small'?`un petit port ${adjOf(p.c||'euro')}`:p.tier==='large'?`un grand port ${adjOf(p.c||'euro')}`:`un bourg marchand ${adjOf(p.c||'euro')}`;")
R("const adjOf=c=>CULT[c].a.replace(/^an? /,'');","const ADJM={norse:'nordique',euro:'européen',china:'chinois',arab:'arabe',poly:'polynésien'},ADJP={norse:'nordiques',euro:'européens',china:'chinois',arab:'arabes',poly:'polynésiens'};\nconst adjOf=c=>ADJM[c];")
R("const CULTN={norse:'Norse',euro:'European',china:'Chinese',arab:'Arab',poly:'Polynesian'};","const CULTN={norse:'Nordiques',euro:'Européens',china:'Chinois',arab:'Arabes',poly:'Polynésiens'};")

# ---------- ships ----------
SH=[("n:'Sloop',","n:'Sloop',"),("tags:[['Cheap to run'],['Forgiving']],d:'Nimble, forgiving and cheap to run.'","tags:[['Économique'],['Indulgent']],d:'Agile, indulgent et peu coûteux à entretenir.'"),
("n:'Cutter',","n:'Cotre',"),("tags:[['Fast'],['Very close-winded'],['Small hold',1]],d:'Fast, and sails closer to the wind than any European rig, but carries little.'","tags:[['Rapide'],['Remonte très bien au vent'],['Petite cale',1]],d:'Rapide, il remonte au vent mieux que tout gréement européen, mais emporte peu.'"),
("n:'Schooner',","n:'Goélette',"),("tags:[['All-rounder'],['Room for passengers']],d:'A handy all-round trader with room for passengers.'","tags:[['Polyvalente'],['Place pour des passagers']],d:'Une marchande polyvalente et maniable, avec de la place pour des passagers.'"),
("n:'Brigantine',","n:'Brigantin',"),("tags:[['Large hold'],['Strong hull'],['Poor upwind',1]],d:'A deep-bellied merchantman. Slow to turn and poor upwind, but it carries a fortune.'","tags:[['Grande cale'],['Coque solide'],['Médiocre au près',1]],d:'Un marchand ventru. Lent à virer et médiocre au près, mais il transporte une fortune.'"),
("n:'Double canoe',","n:'Pirogue double',"),
("tags:[['Fast'],['Very close-winded'],['Shallow draft: skims shoals and reefs'],['Light hull: storms hit hard',1],['Suffers in ice and snow',1]],d:'A Polynesian voyaging canoe: two slender hulls joined by a deck, under crab-claw sails. Fast, weatherly and at home among the atolls.'",
 "tags:[['Rapide'],['Remonte très bien au vent'],['Faible tirant d’eau : survole hauts-fonds et récifs'],['Coque légère : les tempêtes frappent fort',1],['Souffre de la glace et de la neige',1]],d:'Une pirogue de voyage polynésienne : deux coques fines reliées par un pont, sous des voiles en pince de crabe. Rapide, ardente et chez elle parmi les atolls.'"),
("n:'Flying proa',","n:'Prao volant',"),
("tags:[['Fastest hull afloat'],['Shunts instead of tacking'],['Shallow draft'],['Tiny hold',1],['Light hull: storms hit hard',1]],d:'A Micronesian outrigger. To change tack she simply reverses, bow becoming stern, so she loses no time beating upwind.'",
 "tags:[['La coque la plus rapide'],['Change d’amure en inversant sa marche'],['Faible tirant d’eau'],['Cale minuscule',1],['Coque légère : les tempêtes frappent fort',1]],d:'Un balancier micronésien. Pour changer d’amure, il inverse simplement sa marche, la proue devenant la poupe : il ne perd pas de temps à remonter au vent.'"),
("n:'Dhow',","n:'Boutre',"),
("tags:[['+15% speed in the trade winds'],['Big hold for the price'],['Poor upwind',1],['Suffers in ice and snow',1]],d:'An Arab trader with one great lateen sail. Cheap, roomy and quick on a reach, built for the steady trade winds.'",
 "tags:[['+15 % de vitesse dans les alizés'],['Grande cale pour le prix'],['Médiocre au près',1],['Souffre de la glace et de la neige',1]],d:'Un marchand arabe à grande voile latine. Bon marché, spacieux et vif au largue, conçu pour les alizés réguliers.'"),
("n:'Junk',","n:'Jonque',"),
("tags:[['Watertight bulkheads: a third less damage'],['Large hold'],['Slow to turn',1]],d:'A Chinese junk with battened sails and a hull divided by watertight bulkheads. Sturdy and forgiving.'",
 "tags:[['Cloisons étanches : un tiers de dégâts en moins'],['Grande cale'],['Lente à virer',1]],d:'Une jonque chinoise aux voiles lattées, dont la coque est divisée par des cloisons étanches. Robuste et indulgente.'"),
("n:'Lorcha',","n:'Lorcha',"),
("tags:[['Battened sails: small crew'],['Quick and handy'],['Weatherly']],d:'A sleek hull under two battened junk sails. Easy to handle with a small crew, and quicker than a full junk.'",
 "tags:[['Voiles lattées : petit équipage'],['Vive et maniable'],['Bonne au près']],d:'Une coque fine sous deux voiles lattées de jonque. Facile à manœuvrer avec un petit équipage, et plus vive qu’une vraie jonque.'"),
("n:'Baghlah',","n:'Baghla',"),
("tags:[['+15% speed in the trade winds'],['Huge hold'],['Poor upwind',1],['Suffers in ice and snow',1]],d:'A great two-masted ocean dhow with a carved stern, the heavy trader of the monsoon routes.'",
 "tags:[['+15 % de vitesse dans les alizés'],['Cale immense'],['Médiocre au près',1],['Souffre de la glace et de la neige',1]],d:'Un grand boutre de haute mer à deux mâts et à la poupe sculptée, le lourd marchand des routes de la mousson.'"),
("n:'Knarr',","n:'Knarr',"),
("tags:[['Rows through calms and headwinds'],['Ice-strengthened'],['Very poor upwind',1],['Rowing eats provisions',1]],d:'A Norse trading ship with one square sail and a set of oars. When the wind dies or heads her, the crew rows on.'",
 "tags:[['Avance à la rame par calme et vent debout'],['Renforcé contre la glace'],['Très médiocre au près',1],['Ramer consomme des vivres',1]],d:'Un navire marchand nordique à voile carrée unique et avec des avirons. Quand le vent tombe ou refuse, l’équipage rame.'"),
("n:'Whaler',","n:'Baleinier',"),
("tags:[['Ice-strengthened'],['Comes with fishing gear'],['Sees farther in snow'],['Slow',1]],d:'A stout, ice-strengthened whaling ship, built to stay out for years in the coldest seas.'",
 "tags:[['Renforcé contre la glace'],['Livré avec équipement de pêche'],['Voit plus loin dans la neige'],['Lent',1]],d:'Un baleinier trapu, renforcé contre la glace, construit pour tenir la mer des années dans les eaux les plus froides.'"),
("n:'Clipper',","n:'Clipper',"),
("tags:[['Fastest large ship'],['Large hold'],['Double storm damage under full sail',1],['Big crew',1]],d:'A sleek racing merchantman under a cloud of canvas. Nothing big is faster, but she must be nursed through storms.'",
 "tags:[['Le plus rapide des grands navires'],['Grande cale'],['Dégâts doublés en tempête toutes voiles dehors',1],['Gros équipage',1]],d:'Un marchand de course effilé sous un nuage de toile. Aucun grand navire n’est plus rapide, mais il faut le ménager dans la tempête.'"),
("n:'East Indiaman',","n:'Navire des Indes',"),
("tags:[['Huge hold, many cabins'],['Armed: counts as one level of guns'],['Freight contracts pay 40% more'],['Very poor upwind',1]],d:'A great armed company merchantman. Ponderous, but pirates think twice and merchants pay well to ship with her.'",
 "tags:[['Cale immense, nombreuses cabines'],['Armé : vaut un niveau de pierriers'],['Contrats de fret payés 40 % de plus'],['Très médiocre au près',1]],d:'Un grand marchand armé de compagnie. Pesant, mais les pirates y réfléchissent à deux fois et les négociants paient bien pour y charger.'"),
]
for a,b in SH:R(a,b)

# ---------- upgrades ----------
UP=[("n:'Extra hold space',d:'+15% hold capacity'","n:'Cale agrandie',d:'+15 % de capacité de cale'"),("n:'Extra cabin',d:'+1 passenger cabin'","n:'Cabine supplémentaire',d:'+1 cabine passager'"),
("n:'Fine canvas sails',d:'+5% speed'","n:'Voiles de toile fine',d:'+5 % de vitesse'"),
("n:'Copper sheathing',d:'Halves damage from reefs, rocks, ice and groundings, and adds 3% speed'","n:'Doublage de cuivre',d:'Divise par deux les dégâts des récifs, rochers, glaces et échouages, et ajoute 3 % de vitesse'"),
("n:'Reinforced hull',d:'+20% hull strength'","n:'Coque renforcée',d:'+20 % de solidité de coque'"),
("n:\"Crow's nest and spyglass\",d:'See 25% farther at sea'","n:'Nid-de-pie et longue-vue',d:'Voir 25 % plus loin en mer'"),
("n:'Rainwater catcher',d:'Canvas awnings and barrels that collect rain. The crew drinks 25% less from your water stores'","n:'Récupérateur d’eau de pluie',d:'Des tauds de toile et des barriques qui recueillent la pluie. L’équipage puise 25 % de moins dans vos réserves d’eau'"),
("n:'Fishing gear',d:'Nets and lines trailed astern. Sail through a school of fish long enough and the catch restocks your provisions. The second level brings in bigger catches'","n:'Équipement de pêche',d:'Filets et lignes traînés à la poupe. Restez assez longtemps dans un banc de poissons et la prise regarnit vos vivres. Le second niveau ramène de plus belles prises'"),
("n:'Swivel guns',d:'A few small guns on the rails. Each level gives a better chance of driving off pirates who come alongside'","n:'Pierriers',d:'Quelques petits canons sur le plat-bord. Chaque niveau augmente vos chances de repousser les pirates qui viennent à l’abordage'"),
("n:'Hidden compartments',d:'False bulkheads and a secret strongbox. Pirates who board you find only about half of your goods and gold'","n:'Compartiments secrets',d:'De fausses cloisons et un coffre caché. Les pirates qui vous abordent ne trouvent qu’environ la moitié de vos marchandises et de votre or'"),
]
for a,b in UP:R(a,b)

# ---------- contracts ----------
R("title:persons>1?`Passage for ${persons} ${kind==='Merchant'?'merchants':kind==='Pilgrim'?'pilgrims':'travellers'}`:`Passage for ${pick(CULT[p.c||'euro'].people)}`,",
  "title:persons>1?`Passage pour ${persons} ${kind==='Merchant'?'marchands':kind==='Pilgrim'?'pèlerins':'voyageurs'}`:`Passage pour ${pick(CULT[p.c||'euro'].people)}`,")
R("desc:persons>1?'They want passage to %TO%.':`A ${kind.toLowerCase()} wants passage to %TO%.`","desc:persons>1?'Ils souhaitent rejoindre %TO%.':`${KFR[kind]} souhaite rejoindre %TO%.`")
R("title:`Ship ${qty} ${GB[g].n.toLowerCase()} to %TO%`,desc:'A merchant here supplies the cargo. You only need to deliver it.'","title:`Livrer ${qty} unités ${deF(GB[g].n.toLowerCase())} à %TO%`,desc:'Un négociant d’ici fournit la cargaison. Vous n’avez qu’à la livrer.'")
R("title:`Survey the waters ${pt.d>4500?'far ':''}${compass(Math.atan2(pt.y-p.y,pt.x-p.x))}`,desc:'The Admiralty wants soundings of an uncharted stretch of sea, marked on your chart in teal. Chart most of the circle.'",
  "title:`Relevé des eaux ${pt.d>4500?'loin au ':'au '}${compass(Math.atan2(pt.y-p.y,pt.x-p.x))}`,desc:'L’Amirauté veut des sondages d’une étendue de mer inexplorée, cerclée de bleu-vert sur votre carte. Cartographiez l’essentiel du cercle.'")
R("title:`Find ${m.name}`,desc:`${pick(['An old sailor swears','A tattered logbook says','Rumour in the taproom says','A dying smuggler whispered that'])} ${m.name} lies somewhere ${d>5000?'very far ':d>2500?'far ':''}${compass(Math.atan2(m.y-p.y,m.x-p.x))}, inside the gold circle on your chart.`",
  "title:`Trouver : ${m.name}`,desc:`${pick(['Un vieux marin jure que','D’après un journal de bord en lambeaux,','À la taverne, la rumeur dit que','Un contrebandier mourant a murmuré que'])} ${m.name} se trouve quelque part ${d>5000?'très loin au ':d>2500?'loin au ':'au '}${compass(Math.atan2(m.y-p.y,m.x-p.x))}, dans le cercle doré de votre carte.`")
R("title:`Diplomatic mission to %TO%`,","title:`Mission diplomatique à %TO%`,")
R("desc:`Carry an envoy to the ${adj} council at %TO%. Once relations are open, every ${adj} harbour will sell you its specialties, not just grain, timber and tools.`",
  "desc:`Conduisez un émissaire auprès du conseil ${ADJM[c]} de %TO%. Une fois les relations établies, tous les ports ${ADJP[c]} vous vendront leurs spécialités, et pas seulement céréales, bois et outils.`")
R("title:`Trade mission to %TO%`,","title:`Mission commerciale à %TO%`,")
R("desc:`Carry a trade delegation and a gift of 8 ${GB[g].n.toLowerCase()} from your homeland to %TO%. Once the agreement is signed, ${adj} harbours of every size will sell you their full range and buy any goods you bring.`",
  "desc:`Conduisez une délégation commerciale à %TO%, avec en présent 8 unités ${deF(GB[g].n.toLowerCase())} de votre patrie. Une fois l’accord signé, les ports ${ADJP[c]} de toute taille vous vendront toute leur gamme et achèteront toutes vos marchandises.`")
R("toast(`${p.name} is ${harbourOf(p)}. Without relations, ${CULTN[p.c]} merchants sell you only grain, timber and tools. Look for a diplomatic mission in a pub.`)",
  "toast(`${p.name} est ${harbourOf(p)}. Sans relations, les marchands ${ADJP[p.c]} ne vous vendent que céréales, bois et outils. Cherchez une mission diplomatique dans une auberge.`)")
R("const TYPEN={pax:'Passage',cargo:'Freight',explore:'Survey',find:'Expedition',dip:'Diplomacy',sci:'Science'};","const TYPEN={pax:'Passage',cargo:'Fret',explore:'Relevé',find:'Expédition',dip:'Diplomatie',sci:'Science'};")

# ---------- science ----------
R("const SPEC={whale:{one:'whale',many:'whales',arr:()=>whales,where:'Whales roam every ocean'},","const SPEC={whale:{one:'une baleine',many:'baleines',arr:()=>whales,where:'Les baleines sillonnent tous les océans'},")
R("turtle:{one:'sea turtle',many:'sea turtles',arr:()=>turtles,where:'Sea turtles graze on tropical reefs'},","turtle:{one:'une tortue de mer',many:'tortues de mer',arr:()=>turtles,where:'Les tortues de mer broutent sur les récifs tropicaux'},")
R("manta:{one:'manta ray',many:'manta rays',arr:()=>mantas,where:'Manta rays glide through warm open water'},","manta:{one:'une raie manta',many:'raies mantas',arr:()=>mantas,where:'Les raies mantas planent dans les eaux chaudes du large'},")
R("orca:{one:'orca pod',many:'orca pods',arr:()=>orcas,where:'Orcas hunt in the cold seas'},","orca:{one:'un groupe d’orques',many:'groupes d’orques',arr:()=>orcas,where:'Les orques chassent dans les mers froides'},")
R("shark:{one:'shark',many:'sharks',arr:()=>sharks,where:'Sharks follow the schools of fish'},","shark:{one:'un requin',many:'requins',arr:()=>sharks,where:'Les requins suivent les bancs de poissons'},")
R("seal:{one:'seal',many:'seals',arr:()=>seals,where:'Seals haul out on cold rocky shores'}};","seal:{one:'un phoque',many:'phoques',arr:()=>seals,where:'Les phoques se hissent sur les rivages rocheux et froids'}};")
R("title:`Tag ${n} ${S0.many} for the academy`,","title:`Baguer ${n} ${S0.many} pour l’Académie`,")
R("desc:`Two naturalists and 6 crates of tagging gear come aboard. Sail close to ${n} different ${S0.many} so they can tag them (${S0.where.toLowerCase()}), then bring everyone back to ${home} to be paid.`",
  "desc:`Deux naturalistes et 6 caisses de matériel de baguage embarquent. Approchez ${n} ${S0.many} différents pour qu’ils puissent les baguer (${S0.where.toLowerCase()}), puis ramenez tout le monde à ${home} pour être payé.`")
R("title:`Sample the waters ${compass(Math.atan2(c.y-p.y,c.x-p.x))} of ${home}`,","title:`Prélèvements au ${compass(Math.atan2(c.y-p.y,c.x-p.x))} de ${home}`,")
R("desc:`Two oceanographers and 6 crates of bottles, nets and sounding lines come aboard. Linger at the three stations marked in violet on your chart while they take samples, then bring them back to ${home} to be paid.`",
  "desc:`Deux océanographes embarquent avec 6 caisses de flacons, de filets et de lignes de sonde. Attardez-vous aux trois stations marquées en violet sur votre carte pendant leurs prélèvements, puis ramenez-les à ${home} pour être payé.`")
R("toast(`The naturalists have tagged all ${m.need} ${SPEC[m.sp].many}. Sail back to ${ports[m.from].name} to be paid.`,'good')","toast(`Les naturalistes ont bagué les ${m.need} ${SPEC[m.sp].many}. Retournez à ${ports[m.from].name} pour être payé.`,'good')")
R("else toast(`Tagged a ${SPEC[m.sp].one}: ${m.cnt} of ${m.need}.`,'good')","else toast(`Bague posée sur ${SPEC[m.sp].one} : ${m.cnt} sur ${m.need}.`,'good')")
R("toast(`Samples taken at station ${k+1}.`,'good')","toast(`Prélèvements effectués à la station ${k+1}.`,'good')")
R("toast(`All samples taken. Sail back to ${ports[m.from].name} to be paid.`,'good')","toast(`Tous les prélèvements sont faits. Retournez à ${ports[m.from].name} pour être payé.`,'good')")
R("if(m.done)return`<span class=\"up\">Work done. Return to ${home} to be paid.</span>`;","if(m.done)return`<span class=\"up\">Travail terminé. Retournez à ${home} pour être payé.</span>`;")
R("return m.sub==='track'?`${m.cnt} of ${m.need} ${SPEC[m.sp].many} tagged · paid at ${home}`:`${m.st.filter(s=>s.t>=STATNEED).length} of 3 stations sampled · linger inside each violet circle · paid at ${home}`",
  "return m.sub==='track'?`${m.cnt} ${SPEC[m.sp].many} bagués sur ${m.need} · payé à ${home}`:`${m.st.filter(s=>s.t>=STATNEED).length} stations sur 3 échantillonnées · attardez-vous dans chaque cercle violet · payé à ${home}`")

# ---------- pirates ----------
R("toast(`The pirates come alongside, but your guns drive them off!${dmg?` Hull −${dmg}.`:''}`,'good')","toast(`Les pirates viennent à l’abordage, mais vos pierriers les repoussent !${dmg?` Coque −${dmg}.`:''}`,'good')")
R("took.push(`${n} ${GB[k].n.toLowerCase()}`)","took.push(`${n} unités ${deF(GB[k].n.toLowerCase())}`)")
R("toast(`Pirates board you and carry off ${andList(took.concat(gold?[gold+' gold']:[]))||'nothing of value'}${sh.up.hidden?', missing your hidden compartments':''}. Nobody is hurt, but grapnels and axes cost the hull ${dmg}.`,'bad')",
  "toast(`Les pirates vous abordent et emportent ${andList(took.concat(gold?[gold+' pièces d’or']:[]))||'rien de valeur'}${sh.up.hidden?', sans trouver vos compartiments secrets':''}. Personne n’est blessé, mais grappins et haches coûtent ${dmg} points à la coque.`,'bad')")
R("toast(`Pirates! A black-sailed schooner to the ${compass(Math.atan2(p.y-sh.y,p.x-sh.x))} is giving chase. Outsail them or run for a harbour.`,'bad')",
  "toast(`Pirates ! Une goélette aux voiles noires vous prend en chasse depuis le ${compass(Math.atan2(p.y-sh.y,p.x-sh.x))}. Distancez-la ou filez vers un port.`,'bad')")
R("toast('A black-sailed schooner shadows you for a while, then sheers off. Your hold is too light to be worth their trouble.')","toast('Une goélette aux voiles noires vous suit un moment, puis s’éloigne. Votre cale est trop légère pour valoir la peine.')")
R("const why=!pirateBait()?'The pirates lose interest and sheer off.':portDist(sh.x,sh.y)<800?'The pirates turn away. They will not follow you under the harbour guns.':d>1900?'You have outsailed the pirates!':p.t>5*DAY?'The pirates give up the chase.':'';",
  "const why=!pirateBait()?'Les pirates se désintéressent de vous et s’éloignent.':portDist(sh.x,sh.y)<800?'Les pirates font demi-tour : ils ne vous suivront pas sous les canons du port.':d>1900?'Vous avez distancé les pirates !':p.t>5*DAY?'Les pirates abandonnent la poursuite.':'';")

# ---------- discovery, sailing, hazards ----------
R("Go ashore at ${p0.name}","Descendre à terre à ${p0.name}")
R("toast(`Discovered ${p.name}, ${harbourOf(p)}.`,'good')","toast(`Découverte : ${p.name}, ${harbourOf(p)}.`,'good')")
R("Charted ${m.name}. A cartographer will buy the chart.","${cap(m.name)} est porté sur votre carte. Une cartographe vous en achètera le relevé.")
R("Expedition complete! Claim ${j.reward} gold at any harbour.","Expédition réussie ! Réclamez ${j.reward} pièces d’or dans n’importe quel port.")
R("The lamp of ${m.name} lights the sea for miles around.","La lanterne du ${m.name} éclaire la mer à des milles à la ronde.")
R("'a contract of yours ends there'","'l’un de vos contrats s’y termine'")
R("`it pays well for your ${GB[top].n.toLowerCase()}`","`on y paie bien votre cargaison ${deF(GB[top].n.toLowerCase())}`")
R("'you need fresh supplies'","'vous avez besoin de vous ravitailler'")
R("'a friendly harbour'","'un port ami'")
R("'a harbour you have never seen'","'un port que vous n’avez jamais vu'")
R("dolName=i=>ports[i].found?ports[i].name:'an uncharted harbour';","dolName=i=>ports[i].found?ports[i].name:'un port inexploré';")
R("'Arrived at waypoint'","'Point de passage atteint'")
R("'Gliding over the coral. Your shallow hulls barely scrape it.'","'Vous glissez au-dessus du corail. Vos coques peu profondes l’effleurent à peine.'")
R("'Scraping over coral! The hull is taking damage.'","'Vous raclez le corail ! La coque est endommagée.'")
R("'Your shallow hulls skim over the sandbank.'","'Vos coques peu profondes survolent le banc de sable.'")
R("'Into the shallows. The keel drags through sand.'","'Hauts-fonds ! La quille traîne dans le sable.'")
R("Struck an iceberg! Hull −${dmg}.","Collision avec un iceberg ! Coque −${dmg}.")
R("Struck rocks! Hull −${dmg}.","Vous heurtez des rochers ! Coque −${dmg}.")
R("Ran aground! Hull −${dmg}.","Échoué ! Coque −${dmg}.")
R("You salvage the ${m.name}: +${m.gold} gold.","Vous récupérez la cargaison de l’${m.name} : +${m.gold} pièces d’or.")
R("You struck a whale! Hull −${dmg}.","Vous avez heurté une baleine ! Coque −${dmg}.")
R("'Dolphins spotted off the bow! Sail close to meet them.'","'Des dauphins par l’avant ! Approchez-vous pour les rejoindre.'")
R("The dolphins join you and lead toward ${dolName(c.i)}: ${c.why}.","Les dauphins vous rejoignent et vous guident vers ${dolName(c.i)} : ${c.why}.")
R("'The dolphins slip away into the deep.'","'Les dauphins disparaissent dans les profondeurs.'")
R("Your ${SHIPS[sh.type].n.toLowerCase()} broke apart and sank.","Votre navire s’est disloqué et a sombré.")
R("Only three days of ${k==='food'?'provisions':'water'} left.","Plus que trois jours ${k==='food'?'de vivres':'d’eau'}.")
R("'The crew is going hungry and thirsty. Find a port!'","'L’équipage a faim et soif. Trouvez un port !'")
R("'After two days without food or water, the crew mutinied.'","'Après deux jours sans vivres ni eau, l’équipage s’est mutiné.'")

# ---------- fishing ----------
R("fishName=t=>t==='sardine'?'sardines':t;","fishName=t=>t==='sardine'?'sardines':t==='salmon'?'saumons':t==='tuna'?'thons':t;")
for a,b in [("'a silver flood of sardines'","'un flot argenté de sardines'"),("'a writhing mass of sardines'","'une masse grouillante de sardines'"),("'baskets of glittering sardines'","'des paniers de sardines scintillantes'"),
            ("'a run of fat salmon'","'une remontée de saumons bien gras'"),("'silver-pink salmon, still thrashing'","'des saumons rose argenté, encore frétillants'"),("'a fine haul of salmon'","'une belle prise de saumons'"),
            ("'a great bluefin tuna after a long fight'","'un grand thon rouge après un long combat'"),("'a pair of heavy tuna'","'une paire de thons bien lourds'"),("'yellowfin tuna, hauled in by hand'","'des thons albacores, hissés à la main'")]:R(a,b)
R("A school of ${fishName(near.type)} under your keel! Fishing gear from a shipyard would let you catch them.","Un banc de ${fishName(near.type)} sous votre quille ! Un équipement de pêche acheté au chantier naval vous permettrait de les prendre.")
R("Your nets fill with ${fishName(near.type)}, but there is no room in the hold. The crew lets them go.","Vos filets se remplissent de ${fishName(near.type)}, mais la cale est pleine. L’équipage les relâche.")
R("Your nets haul in ${C.say[Math.floor(Math.random()*C.say.length)]}: +${n} provisions.","Vos filets remontent ${C.say[Math.floor(Math.random()*C.say.length)]} : +${n} vivres.")

# ---------- chart ----------
R('aria-label="Marker name"><small>${dist(m.x,m.y)} leagues away</small>','aria-label="Nom du repère"><small>à ${dist(m.x,m.y)} lieues</small>')
R("${docked?'Set sail for it':'Set course'}</button><button class=\"pbtn\" data-c=\"del\">Remove</button>","${docked?'Appareiller pour ce repère':'Mettre le cap dessus'}</button><button class=\"pbtn\" data-c=\"del\">Supprimer</button>")
R("<small>${cap(harbourOf(p))} · ${dist(p.x,p.y)} leagues away</small>","<small>${cap(harbourOf(p))} · à ${dist(p.x,p.y)} lieues</small>")
R("${docked?'Set sail for it':'Set course'}</button>`:''}<button class=\"pbtn\" data-c=\"pinport\">Mark it</button>","${docked?'Appareiller pour ce port':'Mettre le cap dessus'}</button>`:''}<button class=\"pbtn\" data-c=\"pinport\">Marquer ce port</button>")
R("<p class=\"note\">Click the sea to drop a marker. Click a marker or harbour to select it. Drag to pan; scroll or use + and − to zoom. Markers show on your map, and an arrow points to each one while you sail.</p>",
  "<p class=\"note\">Cliquez sur la mer pour poser un repère. Cliquez sur un repère ou un port pour le sélectionner. Faites glisser pour vous déplacer ; utilisez la molette ou + et − pour zoomer. Les repères apparaissent sur votre carte, et une flèche indique chacun d’eux pendant que vous naviguez.</p>")
R("toast(`Course set for ${port!=null?ports[port].name:'your marker'}.`,'good')","toast(`Cap mis sur ${port!=null?ports[port].name:'votre repère'}.`,'good')")
R("while(S.pins.some(m=>m.n==='Marker '+n))n++;S.pins.push({x,y,n:'Marker '+n,","while(S.pins.some(m=>m.n==='Repère '+n))n++;S.pins.push({x,y,n:'Repère '+n,")
R("S.pins[CH.sel.pin].n=e.target.value||'Marker';","S.pins[CH.sel.pin].n=e.target.value||'Repère';")
R("const lab=`${m.n} · ${(Math.hypot(m.x-sh.x,m.y-sh.y)/100).toFixed(1)} lg`","const lab=`${m.n} · ${(Math.hypot(m.x-sh.x,m.y-sh.y)/100).toFixed(1)} lieues`")
R("g.fillText(`${n} league${n>1?'s':''}`,16,H-34)","g.fillText(`${n} lieue${n>1?'s':''}`,16,H-34)")

# ---------- end of voyage, docking ----------
R("<h2>Voyage over</h2><p>${why}</p><p class=\"note\">You sailed ${S.day.toFixed(1)} days, charted ${(seenN/(FW*FH)*100).toFixed(0)}% of the sea and finished with ${S.gold} gold.</p><button class=\"sail\" id=\"againBtn\">New voyage</button>",
  "<h2>Fin du voyage</h2><p>${why}</p><p class=\"note\">Vous avez navigué ${S.day.toFixed(1)} jours, cartographié ${(seenN/(FW*FH)*100).toFixed(0)} % de la mer et terminé avec ${S.gold} pièces d’or.</p><button class=\"sail\" id=\"againBtn\">Nouveau voyage</button>")
R("Survey complete! Claim ${m.reward} gold at any harbour.","Relevé terminé ! Réclamez ${m.reward} pièces d’or dans n’importe quel port.")
R("toast('The dolphins peel away at the harbour mouth.')","toast('Les dauphins vous quittent à l’entrée du port.')")
R("toast(m.lv===1?`The ${A} council receives your envoy. ${A} harbours will now sell you their specialties. +${pay} gold.`:`Trade agreement signed! ${A} harbours of every size now sell you their full range and buy any goods. +${pay} gold.`,'good')",
  "toast(m.lv===1?`Le conseil ${ADJM[m.cult]} reçoit votre émissaire. Les ports ${ADJP[m.cult]} vous vendront désormais leurs spécialités. +${pay} pièces d’or.`:`Accord commercial signé ! Les ports ${ADJP[m.cult]} de toute taille vous vendent désormais toute leur gamme et achètent toutes vos marchandises. +${pay} pièces d’or.`,'good')")
R("toast(`${m.type==='pax'?(m.persons>1?'Your passengers go ashore':'Your passenger goes ashore'):`Delivered ${m.qty} ${GB[m.good].n.toLowerCase()}`}${late?' (late, half pay)':''}: +${pay} gold.`,late?'':'good')",
  "toast(`${m.type==='pax'?(m.persons>1?'Vos passagers débarquent':'Votre passager débarque'):`${m.qty} unités ${deF(GB[m.good].n.toLowerCase())} livrées`}${late?' (en retard, demi-paie)':''} : +${pay} pièces d’or.`,late?'':'good')")
R("toast(`The ${m.sub==='track'?'naturalists':'oceanographers'} carry their findings ashore. Science contract complete: +${m.reward} gold.`,'good')",
  "toast(`Les ${m.sub==='track'?'naturalistes':'océanographes'} débarquent leurs découvertes. Contrat scientifique rempli : +${m.reward} pièces d’or.`,'good')")
R("toast(`Contract complete: ${m.title}. +${m.reward} gold.`,'good')","toast(`Contrat rempli : ${m.title}. +${m.reward} pièces d’or.`,'good')")

# ---------- market ----------
R("'<em class=\"cheap\">made here</em>':p.dem.includes(g.id)?'<em class=\"want\">wanted here</em>':p.imp.includes(g.id)?'<em>imported</em>':STAPLES.includes(g.id)?'<em>staple</em>':''",
  "'<em class=\"cheap\">produit ici</em>':p.dem.includes(g.id)?'<em class=\"want\">recherché ici</em>':p.imp.includes(g.id)?'<em>importé</em>':STAPLES.includes(g.id)?'<em>de base</em>':''")
R("const hold=have>=1||sup?`You hold ${have.toFixed(have%1?1:0)}${have>=1&&c&&!sup?` (paid ${Math.round(c)} each)`:''}`:'None aboard',",
  "const hold=have>=1||sup?`À bord : ${have.toFixed(have%1?1:0)}${have>=1&&c&&!sup?` (payé ${Math.round(c)} l’unité)`:''}`:'Rien à bord',")
R("<span class=\"lbl\">Buy for <b>${b}</b></span><button data-a=\"buy\" data-g=\"${g.id}\" data-n=\"1\" ${nb?'disabled':''}>Buy 1</button><button data-a=\"buy\" data-g=\"${g.id}\" data-n=\"5\" ${nb?'disabled':''}>Buy 5</button>",
  "<span class=\"lbl\">Achat <b>${b}</b></span><button data-a=\"buy\" data-g=\"${g.id}\" data-n=\"1\" ${nb?'disabled':''}>Acheter 1</button><button data-a=\"buy\" data-g=\"${g.id}\" data-n=\"5\" ${nb?'disabled':''}>Acheter 5</button>")
R("${sells?`Sold only to friends of the ${adj}`:'Not sold here'}","${sells?`Vendu seulement aux amis des ${adj}`:'Pas en vente ici'}")
R("<span class=\"lbl\">Sell for <b>${sl}</b></span><button data-a=\"sell\" data-g=\"${g.id}\" data-n=\"1\" ${ns?'disabled':''}>Sell 1</button><button data-a=\"sell\" data-g=\"${g.id}\" data-n=\"999\" ${ns?'disabled':''}>Sell all</button>",
  "<span class=\"lbl\">Vente <b>${sl}</b></span><button data-a=\"sell\" data-g=\"${g.id}\" data-n=\"1\" ${ns?'disabled':''}>Vendre 1</button><button data-a=\"sell\" data-g=\"${g.id}\" data-n=\"999\" ${ns?'disabled':''}>Tout vendre</button>")
R("<span class=\"lbl na\">Not bought here</span>","<span class=\"lbl na\">Pas acheté ici</span>")
R("${gain>=0?'+':''}${gain} each if sold here</span>","${gain>=0?'+':''}${gain} l’unité si vendu ici</span>")
R("${sells?`<small>Port stock ${Math.floor(m.stock)}</small>`:''}","${sells?`<small>Stock du port : ${Math.floor(m.stock)}</small>`:''}")
R("const what=p.tier==='small'?'A small harbour: it sells its own specialties and the staples, and buys only grain, timber and tools.':p.tier==='medium'?`A market town: besides the staples, it buys ${p.dem.map(g=>GB[g].n.toLowerCase()).join(', ')}.`:`A great port: it buys goods of every kind, and pays most for ${p.dem.map(g=>GB[g].n.toLowerCase()).join(', ')}.`;",
  "const what=p.tier==='small'?'Un petit port : il vend ses spécialités et les denrées de base, et n’achète que céréales, bois et outils.':p.tier==='medium'?`Un bourg marchand : en plus des denrées de base, il achète ${andList(p.dem.map(g=>GB[g].n.toLowerCase()))}.`:`Un grand port : il achète des marchandises de toute sorte, et paie le mieux ${andList(p.dem.map(g=>GB[g].n.toLowerCase()))}.`;")
R("const relLine=p.c===S.cult?`This is your home culture: its merchants trade freely with you.`:rl===0?`<span class=\"down\">You have no relations with the ${adj} yet, so they sell you only staples. A diplomatic mission from a pub opens them.</span>`:rl===1?`You have diplomatic relations with the ${adj}. A trade mission would open their full range${p.tier!=='large'?' and let this harbour buy any goods':''}.`:`You have a trade agreement with the ${adj}: full range, and they buy any goods.`;",
  "const relLine=p.c===S.cult?`C’est votre culture d’origine : ses marchands commercent librement avec vous.`:rl===0?`<span class=\"down\">Vous n’avez pas encore de relations avec les ${adj} : ils ne vous vendent que les denrées de base. Une mission diplomatique, proposée dans une auberge, les ouvrira.</span>`:rl===1?`Vous entretenez des relations diplomatiques avec les ${adj}. Une mission commerciale ouvrirait toute leur gamme${p.tier!=='large'?' et permettrait à ce port d’acheter toute marchandise':''}.`:`Vous avez un accord commercial avec les ${adj} : toute la gamme, et ils achètent toutes vos marchandises.`;")
R("<p class=\"note\">The quay of ${p.name}. ${what} ${relLine} Prices are per unit, in gold. Buying raises the price here, and selling lowers it.</p>",
  "<p class=\"note\">Le quai de ${p.name}. ${what} ${relLine} Les prix sont à l’unité, en pièces d’or. Acheter fait monter les prix ici, vendre les fait baisser.</p>")
R("${cargoAboard()?`<p class=\"note\">${cargoAboard()} units of your hold carry contract cargo.</p>`:''}","${cargoAboard()?`<p class=\"note\">${cargoAboard()} unités de votre cale sont occupées par des contrats.</p>`:''}")
R("${nope.length?`<p class=\"note\">Not traded here: your ${nope.map(g=>GB[g].n.toLowerCase()).join(', ')}.</p>`:''}","${nope.length?`<p class=\"note\">Non négocié ici : ${andList(nope.map(g=>GB[g].n.toLowerCase()))}.</p>`:''}")
R("<h3>Supplies</h3><p>${pp} people aboard eat ${(pp*FOOD).toFixed(2)} provisions and drink ${(pp*WATER).toFixed(2)} water a day. You carry ${wkLong(fd)} of provisions and ${wkLong(wd)} of water.</p>",
  "<h3>Avitaillement</h3><p>Les ${pp} personnes à bord consomment ${(pp*FOOD).toFixed(2)} vivres et ${(pp*WATER).toFixed(2)} d’eau par jour. Vous avez ${wkLong(fd)} de vivres et ${wkLong(wd)} d’eau.</p>")
R("data-d=\"7\">Stock for 1 week</button><button class=\"pbtn\" data-a=\"topup\" data-d=\"21\">Stock for 3 weeks</button>","data-d=\"7\">Avitailler pour 1 semaine</button><button class=\"pbtn\" data-a=\"topup\" data-d=\"21\">Avitailler pour 3 semaines</button>")

# ---------- cartographer ----------
R("<p class=\"note\">The cartographer's shop smells of ink and lamp oil. She buys what you have charted and sells what others have.</p>","<p class=\"note\">La boutique de la cartographe sent l’encre et l’huile de lampe. Elle achète ce que vous avez cartographié et vend ce que d’autres ont relevé.</p>")
R("<div class=\"card2\"><b>Your chart of the known sea</b><small>Spread your whole chart on her table to read harbour names, plan long voyages and place your own markers. Markers show on your map, and arrows point to them while you sail.</small><div class=\"row\">${btn('chart','Open the chart',false)}</div></div>",
  "<div class=\"card2\"><b>Votre carte de la mer connue</b><small>Déployez toute votre carte sur sa table pour lire le nom des ports, préparer de longues traversées et poser vos propres repères. Les repères apparaissent sur votre carte, et des flèches les indiquent pendant que vous naviguez.</small><div class=\"row\">${btn('chart','Ouvrir la carte',false)}</div></div>")
R("<h3>Sell your charts</h3>","<h3>Vendre vos cartes</h3>")
R("'<p>You have no landmark charts to sell. Charting a new landmark gives you one.</p>'","'<p>Vous n’avez aucune carte de site à vendre. Chaque nouveau site cartographié vous en donne une.</p>'")
R("`Sell ${own.length} landmark chart${own.length>1?'s':''} · +${val}g`","`Vendre ${own.length} carte${own.length>1?'s':''} de site${own.length>1?'s':''} · +${val} po`")
R("<div class=\"card2\"><b>Soundings of open water</b><small>You have charted ${pct.toFixed(1)}% of the sea. ${sea?`New soundings since your last sale are worth ${sea} gold.`:'Nothing new to sell yet.'}</small>",
  "<div class=\"card2\"><b>Sondages du large</b><small>Vous avez cartographié ${pct.toFixed(1)} % de la mer. ${sea?`Les nouveaux sondages depuis votre dernière vente valent ${sea} pièces d’or.`:'Rien de nouveau à vendre pour l’instant.'}</small>")
R("`Sell soundings · +${sea}g`","`Vendre les sondages · +${sea} po`")
R("<h3>Buy charts</h3><p class=\"note\">Bought charts reveal the map, but you cannot resell them.</p>","<h3>Acheter des cartes</h3><p class=\"note\">Les cartes achetées révèlent la carte, mais vous ne pouvez pas les revendre.</p>")
R("<div class=\"card2\"><b>Chart of the local waters</b><small>Reveals the sea for about 20 leagues around ${p.name}.${o.localSeen>.9?' You already know these waters.':''}</small><div class=\"row\">${btn('buylocal',`Buy · ${o.local}g`",
  "<div class=\"card2\"><b>Carte des eaux locales</b><small>Révèle la mer sur une vingtaine de lieues autour de ${p.name}.${o.localSeen>.9?' Vous connaissez déjà ces eaux.':''}</small><div class=\"row\">${btn('buylocal',`Acheter · ${o.local} po`")
R("<div class=\"card2\"><b>Approaches to ${q.name}</b>","<div class=\"card2\"><b>Approches de ${q.name}</b>")
R("${btn('buyport',`Buy · ${c}g`","${btn('buyport',`Acheter · ${c} po`")
R("<div class=\"card2\"><b>Chart of ${m.name}</b><small>Somewhere ${d>5000?'very far ':d>2500?'far ':''}${compass(Math.atan2(m.y-p.y,m.x-p.x))}.</small><div class=\"row\">${btn('buymark',`Buy · ${c}g`",
  "<div class=\"card2\"><b>Carte : ${m.name}</b><small>Quelque part ${d>5000?'très loin au ':d>2500?'loin au ':'au '}${compass(Math.atan2(m.y-p.y,m.x-p.x))}.</small><div class=\"row\">${btn('buymark',`Acheter · ${c} po`")
R("<h3>Your exploration</h3><p>${pct.toFixed(0)}% of the sea charted · ${fp} of ${ports.length} harbours · ${fm} of ${marks.length} landmarks · map no. ${mapNo}</p>",
  "<h3>Votre exploration</h3><p>${pct.toFixed(0)} % de la mer cartographiée · ${fp} ports sur ${ports.length} · ${fm} sites sur ${marks.length} · carte n° ${mapNo}</p>")

# ---------- pub ----------
R("return'You already hold the most contracts you can.';","return'Vous détenez déjà le maximum de contrats.';")
R("return`Needs ${j.persons} free cabin${j.persons>1?'s':''}.`","return`Il faut ${j.persons} cabine${j.persons>1?'s':''} libre${j.persons>1?'s':''}.`")
R("return`Needs ${j.qty} units of free hold space.`","return`Il faut ${j.qty} unités de cale libres.`")
R("return`Needs ${j.persons} free cabins.`","return`Il faut ${j.persons} cabines libres.`")
R("return'Already done.';","return'Déjà fait.';")
R("return`To ${portName(m.to,p)} · ${left<0?'<span class=\"down\">late, half pay</span>':left.toFixed(1)+' days left'}`","return`Pour ${portName(m.to,p)} · ${left<0?'<span class=\"down\">en retard, demi-paie</span>':'encore '+left.toFixed(1)+' jours'}`")
R("'<span class=\"up\">Survey complete. Claim at any harbour.</span>'","'<span class=\"up\">Relevé terminé. À réclamer dans n’importe quel port.</span>'")
R("`${Math.round(surveyFrac(m)*100)}% of the circle charted (70% needed)`","`${Math.round(surveyFrac(m)*100)} % du cercle cartographié (70 % requis)`")
R("'<span class=\"up\">Found. Claim at any harbour.</span>'","'<span class=\"up\">Trouvé. À réclamer dans n’importe quel port.</span>'")
R("'Not found yet. Search inside the gold circle.'","'Pas encore trouvé. Cherchez dans le cercle doré.'")
R("<b class=\"rw\">${j.reward}g</b>","<b class=\"rw\">${j.reward} po</b>")
R("${j.due?` Due in ${(j.due-S.day).toFixed(1)} days.`:''}","${j.due?` À livrer sous ${(j.due-S.day).toFixed(1)} jours.`:''}")
R("btn('accept','Accept',!!req,","btn('accept','Accepter',!!req,")
R("'<p>No contracts on the wall today. Check back in a day or two.</p>'","'<p>Aucun contrat au mur aujourd’hui. Repassez dans un jour ou deux.</p>'")
R("<b class=\"rw\">${m.reward}g</b>","<b class=\"rw\">${m.reward} po</b>")
R("btn('abandon','Confirm: abandon and lose the reward',false,","btn('abandon','Confirmer : abandonner et perdre la récompense',false,")
R("btn('abandon','Abandon',false,","btn('abandon','Abandonner',false,")
R("'<p>You have no contracts.</p>'","'<p>Vous n’avez aucun contrat.</p>'")
R("Freight and passengers are paid on arrival, or half if late. Surveys and expeditions pay at any harbour once done. Science contracts pay only back at the great port that hired you.</p>",
  "Fret et passagers sont payés à l’arrivée, à moitié en cas de retard. Relevés et expéditions se règlent dans n’importe quel port une fois accomplis. Les contrats scientifiques ne se règlent qu’au grand port qui vous a engagé.</p>")
R("<h3>Contracts on offer</h3>${jobs}<h3>Your contracts · ${S.missions.length} of ${MAXJOBS}</h3>","<h3>Contrats proposés</h3>${jobs}<h3>Vos contrats · ${S.missions.length} sur ${MAXJOBS}</h3>")

# ---------- shipyard ----------
R("return[['Hold',Math.round(t.hold*(1+.15*u.hold))],['Cabins',t.cabins+u.cabin],['Crew',t.crew],['Hull',Math.round(t.hull*(1+.2*u.hull))],['Speed',Math.round(t.spd*(1+.05*u.sails)*(u.copper?1.03:1)*100)+'%'],['Sails within',t.nogo+'° of the wind']]",
  "return[['Cale',Math.round(t.hold*(1+.15*u.hold))],['Cabines',t.cabins+u.cabin],['Équipage',t.crew],['Coque',Math.round(t.hull*(1+.2*u.hull))],['Vitesse',Math.round(t.spd*(1+.05*u.sails)*(u.copper?1.03:1)*100)+' %'],['Remonte à',t.nogo+'° du vent']]")
R("${u.max>1&&!u.noPer?' per level':''}.</small>","${u.max>1&&!u.noPer?' par niveau':''}.</small>")
R("'<small class=\"up\">Fully fitted</small>':btn('upg',`Fit · ${c}g`","'<small class=\"up\">Entièrement équipé</small>':btn('upg',`Installer · ${c} po`")
R("why=S.gold<net?'Not enough gold.':holdUsed()>nh?`Your cargo and supplies (${Math.round(holdUsed())}) will not fit its hold.`:paxAboard()>s.cabins?'Too few cabins for your passengers.':'';",
  "why=S.gold<net?'Pas assez d’or.':holdUsed()>nh?`Votre cargaison et vos provisions (${Math.round(holdUsed())}) ne tiendraient pas dans sa cale.`:paxAboard()>s.cabins?'Trop peu de cabines pour vos passagers.':'';")
R("<b class=\"rw\">${s.price}g</b>","<b class=\"rw\">${s.price} po</b>")
R("<small class=\"up\">Foreign-built: a ${adjOf(shipCult(k))} design, brought here by a merchant.</small>","<small class=\"up\">Construit à l’étranger : un modèle ${adjOf(shipCult(k))}, amené ici par un marchand.</small>")
R("<small>With ${ti}g for your ${t.n.toLowerCase()} and its fittings, you pay ${Math.max(0,net)}g${net<0?` and receive ${-net}g back`:''}.</small>",
  "<small>Votre ${t.n.toLowerCase()} et ses aménagements sont repris ${ti} po : vous payez ${Math.max(0,net)} po${net<0?` et recevez ${-net} po en retour`:''}.</small>")
R("btn('ship',`Buy the ${s.n.toLowerCase()}`,","btn('ship',`Acheter : ${s.n}`,")
R("<p class=\"note\">The shipwrights of ${p.name} repair hulls, fit upgrades and sell vessels. They build ${adjOf(p.c||'euro')} ships${majorPort(S.docked)?(CULT[p.c||'euro'].big?', and as a major harbour, great ocean-going ships too':'. This is a major harbour, so a foreign-built vessel is often for sale as well'):''}.</p>",
  "<p class=\"note\">Les charpentiers de marine de ${p.name} réparent les coques, installent des améliorations et vendent des navires. Ils construisent des navires ${ADJP[p.c||'euro']}${majorPort(S.docked)?(CULT[p.c||'euro'].big?', et, en grand port, aussi de grands navires de haute mer':'. C’est un grand port : un navire construit à l’étranger y est souvent aussi en vente'):''}.</p>")
R("<h3>Your ${t.n.toLowerCase()}</h3>","<h3>Votre navire : ${t.n}</h3>")
R("<div class=\"card2\"><b>Hull ${Math.round(sh.hull)} of ${MAXH}</b><small>${dmg>0?`Repairs cost 2 gold a plank, ${rep} gold in all.`:'Sound and watertight.'}</small>",
  "<div class=\"card2\"><b>Coque ${Math.round(sh.hull)} sur ${MAXH}</b><small>${dmg>0?`Les réparations coûtent 2 pièces d’or la planche, soit ${rep} en tout.`:'Saine et étanche.'}</small>")
R("${btn('repair',`Repair${S.gold<rep?' what you can afford':''} · ${Math.min(rep,Math.floor(S.gold/2)*2)}g`","${btn('repair',`Réparer${S.gold<rep?' selon vos moyens':''} · ${Math.min(rep,Math.floor(S.gold/2)*2)} po`")
R("<h3>Upgrades</h3>${ups}<p class=\"note\">Fittings belong to the ship. When you trade it in, the yard pays back 40% of what you spent on them.</p>","<h3>Améliorations</h3>${ups}<p class=\"note\">Les aménagements appartiennent au navire. Quand vous le revendez, le chantier vous rembourse 40 % de ce que vous y avez dépensé.</p>")
R("<h3>Ships for sale</h3>${sale||'<p>No other ships for sale here.</p>'}","<h3>Navires à vendre</h3>${sale||'<p>Aucun autre navire à vendre ici.</p>'}")

# ---------- port header ----------
R("const tabs=[['market','Market',''],['carto','Cartographer',badge(S.unsold.length)],","const tabs=[['market','Marché',''],['carto','Cartographe',badge(S.unsold.length)],")
R("['yard','Shipyard',sh.hull<MAXH*.7?badge('!'):'']];","['yard','Chantier naval',sh.hull<MAXH*.7?badge('!'):'']];")
R("${CULT[p.c||'euro'].land} · Gold <b style=\"color:var(--sand)\">${S.gold}</b> · Hold ${hu.toFixed(0)}/${HOLD} · Cabins ${paxAboard()}/${CABINS} · ${SHIPS[sh.type].n}</p>",
  "${CULT[p.c||'euro'].land} · Or <b style=\"color:var(--sand)\">${S.gold}</b> · Cale ${hu.toFixed(0)}/${HOLD} · Cabines ${paxAboard()}/${CABINS} · ${SHIPS[sh.type].n}</p>")
R("<div class=\"sailbar\"><button class=\"sail\" data-a=\"sail\">Set sail</button></div>","<div class=\"sailbar\"><button class=\"sail\" data-a=\"sail\">Appareiller</button></div>")

# ---------- port actions ----------
R("'Not enough gold, stock or hold space.'","'Pas assez d’or, de stock ou de place en cale.'")
R("Could only partly stock ${GB[g].n.toLowerCase()}.","Avitaillement partiel en ${GB[g].n.toLowerCase()}.")
R("The cartographer pays ${v} gold for your charts.","La cartographe vous paie ${v} pièces d’or pour vos cartes.")
R("Your soundings fetch ${v} gold.","Vos sondages vous rapportent ${v} pièces d’or.")
R("You unroll a chart of the waters around ${p.name}.","Vous déroulez une carte des eaux autour de ${p.name}.")
R("${q.name} is now on your chart.","${q.name} figure désormais sur votre carte.")
R("${m.name} is now on your chart.","${cap(m.name)} figure désormais sur votre carte.")
R("toast(j.type==='sci'?`The ${j.sub==='track'?'naturalists':'oceanographers'} come aboard with ${j.qty} crates of equipment.`:j.type==='dip'?(j.lv===1?'The envoy comes aboard with sealed letters.':`The delegation comes aboard, and ${j.qty} ${GB[j.good].n.toLowerCase()} are stowed as gifts.`)",
  "toast(j.type==='sci'?`Les ${j.sub==='track'?'naturalistes':'océanographes'} embarquent avec ${j.qty} caisses de matériel.`:j.type==='dip'?(j.lv===1?'L’émissaire embarque avec des lettres scellées.':`La délégation embarque, et ${j.qty} unités ${deF(GB[j.good].n.toLowerCase())} sont arrimées en guise de présents.`)")
R("`${j.qty} ${GB[j.good].n.toLowerCase()} loaded for ${ports[j.to].name}.`","`${j.qty} unités ${deF(GB[j.good].n.toLowerCase())} chargées pour ${ports[j.to].name}.`")
R("`Your passenger${j.persons>1?'s come':' comes'} aboard.`","`${j.persons>1?'Vos passagers embarquent':'Votre passager embarque'}.`")
R("'The survey area is marked on your chart.'","'La zone du relevé est marquée sur votre carte.'")
R("'The search area is circled in gold on your chart.'","'La zone de recherche est cerclée d’or sur votre carte.'")
R("'Contract abandoned.'","'Contrat abandonné.'")
R("She's yours: a ${s.n.toLowerCase()}! The crew moves your cargo aboard.","Marché conclu ! Votre nouveau navire (${s.n.toLowerCase()}) est à vous, et l’équipage y transfère votre cargaison.")
R("This browser has no WebGL 2, so the sea cannot be drawn. Please try a current version of Chrome, Edge, Firefox or Safari.","Ce navigateur ne gère pas WebGL 2 : la mer ne peut pas être affichée. Essayez une version récente de Chrome, Edge, Firefox ou Safari.")

# ---------- HUD ----------
R("chip('Day',S.day.toFixed(1))+chip('Gold',S.gold)+chip('Hull',","chip('Jour',S.day.toFixed(1))+chip('Or',S.gold)+chip('Coque',")
R("chip('Provisions',fmtWk(fd),fd<5)+chip('Water',fmtWk(wd),wd<5)+chip('Hold',","chip('Vivres',fmtWk(fd),fd<5)+chip('Eau',fmtWk(wd),wd<5)+chip('Cale',")
R("chip('Cabins',`${paxAboard()}/${CABINS}`)+chip('Charted',","chip('Cabines',`${paxAboard()}/${CABINS}`)+chip('Exploré',")
R("$('#wLine').textContent=`Wind ${wk.toFixed(0)} kn from ${compass(wind.dir+PI)}`;","$('#wLine').textContent=`Vent ${wk.toFixed(0)} nœuds du ${compass(wind.dir+PI)}`;")
R("(here.storm.eye?'In the eye of the '+STORMN[here.storm.s.type]:'Inside a '+STORMN[here.storm.s.type])","(here.storm.eye?'Dans l’œil du '+STORMN[here.storm.s.type]:'Pris dans '+(here.storm.s.type==='snow'?'une ':'un ')+STORMN[here.storm.s.type])")
R("(wk>28?' · gale':wk<6?' · light airs':'')","(wk>28?' · coup de vent':wk<6?' · petit temps':'')")
R("`Moored at ${ports[S.docked].name}`:`${posName(a)} · ${Math.round(eff*100)}% of wind`","`Amarré à ${ports[S.docked].name}`:`${posName(a)} · ${Math.round(eff*100)} % du vent`")
R("$('#spdLine')","$('#spdLine')")
R("Speed ${sh.spd.toFixed(1)} kn · heading ${compass(sh.h)}","Vitesse ${sh.spd.toFixed(1)} nœuds · cap au ${compass(sh.h)}")
R("'Cyclone! Hull taking damage':'Snowstorm! Hull taking damage'","'Cyclone ! La coque souffre':'Tempête de neige ! La coque souffre'")
R("'Crew starving!'","'L’équipage meurt de faim !'")
R("'Land or rocks ahead!'","'Terre ou rochers droit devant !'")
R("'Reef ahead!'","'Récif droit devant !'")
R("'Whale ahead!'","'Baleine droit devant !'")
R("'Shallows ahead'","'Hauts-fonds devant'")
R("`Fishing for ${fishName(S.fishOn.type)} · ${Math.min(99,Math.round((S.fishT||0)/(S.fishOn.type==='tuna'?4:3)*100))}%${sh.spd<.5?' (get under way)':''}`",
  "`Pêche aux ${fishName(S.fishOn.type)} · ${Math.min(99,Math.round((S.fishT||0)/(S.fishOn.type==='tuna'?4:3)*100))} %${sh.spd<.5?' (prenez de l’erre)':''}`")
R("`Dolphins leading to ${dolName(D.port)} · ${(D.life/DAY).toFixed(1)} d`:`Dolphins to the ${compass(Math.atan2(D.y-sh.y,D.x-sh.x))}`","`Dauphins vers ${dolName(D.port)} · ${(D.life/DAY).toFixed(1)} j`:`Dauphins au ${compass(Math.atan2(D.y-sh.y,D.x-sh.x))}`")
R("`Pirates in pursuit, ${PC.rate>0?'closing':'falling behind'}`","`Pirates à vos trousses, ${PC.rate>0?'ils gagnent du terrain':'ils perdent du terrain'}`")
R("+'Rowing'","+'À la rame'")
R("['Furled','Reefed','Half','Full']","['Ferlées','Réduites','Mi-voile','Pleines']")
R("`Enter ${np.name} (E)`","`Entrer à ${np.name} (E)`")
R("`Follow the dolphins to ${dolName(S.dol.port)}`","`Suivre les dauphins vers ${dolName(S.dol.port)}`")
R("\"That's dry land. Pick a spot on the water.\"","'C’est la terre ferme. Choisissez un point sur l’eau.'")
R("`${S.tport!=null?ports[S.tport].name:'Waypoint'} · ${(d/100).toFixed(1)} leagues${eta?` · about ${eta<.1?'<0.1':eta.toFixed(1)} days`:''}${S.tack?' · tacking':''}`",
  "`${S.tport!=null?ports[S.tport].name:'Point de passage'} · ${(d/100).toFixed(1)} lieues${eta?` · environ ${eta<.1?'<0,1':eta.toFixed(1)} jours`:''}${S.tack?' · louvoyage':''}`")
R("'Back to port'","'Retour au port'")
R("'Back to the helm'","'Retour à la barre'")

# ---------- new map, storms ----------
R("A new sea to chart: map no. ${mapNo}.","Une nouvelle mer à cartographier : carte n° ${mapNo}.")
R("`Abandon this voyage and start on a new ${SIZES[mapSize].n.toLowerCase()} map`","`Abandonner ce voyage et partir sur une nouvelle carte (${SIZES[mapSize].n.toLowerCase()})`")
R("'Charting a new sea…'","'Une nouvelle mer se dessine…'")
R("A ${SIZES[mapSize].n.toLowerCase()} sea: map no. ${mapNo}.","Mer de taille ${SIZES[mapSize].n.toLowerCase()} : carte n° ${mapNo}.")
R("Dark bands of cloud to the ${compass(Math.atan2(s.y-sh.y,s.x-sh.x))}: a tropical cyclone is coming!","Des bandes de nuages sombres au ${compass(Math.atan2(s.y-sh.y,s.x-sh.x))} : un cyclone tropical approche !")
R("The sky to the ${compass(Math.atan2(s.y-sh.y,s.x-sh.x))} turns white: a snowstorm is closing in.","Le ciel blanchit au ${compass(Math.atan2(s.y-sh.y,s.x-sh.x))} : une tempête de neige arrive.")
R("'You are inside the cyclone! Reef or furl your sails to limit the damage.'","'Vous êtes dans le cyclone ! Réduisez ou ferlez la voilure pour limiter les dégâts.'")
R("'Snow and gales batter the rigging. Reef your sails.'","'Neige et rafales malmènent le gréement. Réduisez la voilure.'")
R("'Something went wrong drawing the sea, but your voyage carries on.'","'Un incident a perturbé l’affichage de la mer, mais votre voyage continue.'")

# ---------- saves ----------
R("`At sea near ${b.name}`","`En mer près de ${b.name}`")
R("'At sea'","'En mer'")
R("'This is not a Trade Winds save, or it is from another version.'","'Ce n’est pas une sauvegarde des Alizés, ou elle provient d’une autre version.'")
R("'This save does not match its map.'","'Cette sauvegarde ne correspond pas à sa carte.'")
R("`Voyage saved to ${SLOTN[k].toLowerCase()}.`","`Voyage enregistré : ${SLOTN[k].toLowerCase()}.`")
R("'Could not save the voyage. Try again, or download a save file.'","'Impossible d’enregistrer le voyage. Réessayez, ou téléchargez une sauvegarde.'")
R("'just now'","'à l’instant'")
R("`${Math.round(s/60)} min ago`","`il y a ${Math.round(s/60)} min`")
R("'Saves are kept with your Claude account, so they follow you to other devices.'","'Les sauvegardes sont liées à votre compte Claude et vous suivent sur vos autres appareils.'")
R("'Saves are kept in this browser only. Download a save file to keep a backup.'","'Les sauvegardes restent dans ce navigateur. Téléchargez un fichier pour en garder une copie.'")
R("'Checking…'","'Vérification…'")
R("'Could not be read just now.'","'Lecture impossible pour l’instant.'")
R("`Day ${escH(m.day)} · ${escH(m.gold)} gold · ${escH(m.ship)} · ${escH(m.where)} · ${escH(m.charted)}% charted<br><small>Map no. ${escH(m.map)} · saved ${escH(ago(r.t))}</small>`",
  "`Jour ${escH(m.day)} · ${escH(m.gold)} po · ${escH(m.ship)} · ${escH(m.where)} · ${escH(m.charted)} % exploré<br><small>Carte n° ${escH(m.map)} · enregistré ${escH(ago(r.t))}</small>`")
R("'Empty'","'Vide'")
R("'Confirm: overwrite'","'Confirmer : écraser'")
R("'Save over this'","'Écraser'")
R("'Save here'","'Enregistrer ici'")
R("'Confirm: load and leave this voyage'","'Confirmer : charger et quitter ce voyage'")
R("'Load'","'Charger'")
R("'Confirm: delete'","'Confirmer : supprimer'")
R("'Delete'","'Supprimer'")
R("`Loaded ${SLOTN[k].toLowerCase()}: day ${rec.meta.day}.`","`${SLOTN[k]} chargé : jour ${rec.meta.day}.`")
R("'Could not load that save.'","'Impossible de charger cette sauvegarde.'")
R("'Could not delete that save.'","'Impossible de supprimer cette sauvegarde.'")
R("'That does not look like a save code or save file.'","'Ceci ne ressemble pas à un code ou à un fichier de sauvegarde.'")
R("`Loaded a saved voyage: day ${rec.meta?rec.meta.day:''}.`","`Voyage chargé : jour ${rec.meta?rec.meta.day:''}.`")
R("'Save file downloaded.'","'Sauvegarde téléchargée.'")
R("'Downloads are not available here, so the save code was copied instead. Keep it somewhere safe.'","'Le téléchargement n’est pas disponible ici : le code de sauvegarde a été copié à la place. Gardez-le en lieu sûr.'")
R("'Could not download or copy the save.'","'Impossible de télécharger ou de copier la sauvegarde.'")
R("'Save code copied. Paste it into a note to keep it.'","'Code copié. Collez-le dans une note pour le conserver.'")
R("'Copy the code from the box below.'","'Copiez le code dans le champ ci-dessous.'")

R("s<86400?`${Math.round(s/3600)} h ago`:new Date(t).toLocaleDateString()","s<86400?`il y a ${Math.round(s/3600)} h`:new Date(t).toLocaleDateString('fr-FR')")
R("[['N',-PI/2],['E',0],['S',PI/2],['W',PI]]","[['N',-PI/2],['E',0],['S',PI/2],['O',PI]]")
import re as _re
s=_re.sub(r'<meta name="claude:search" content="[^"]*">','<meta name="claude:search" content="Un jeu de navigation et de commerce vu du dessus, sur une carte d’archipel générée à chaque partie. Le joueur mène un petit voilier dont la vitesse dépend de l’angle au vent, fait escale dans des ports de cinq cultures pour acheter et vendre, s’avitaille en vivres et en eau, transporte passagers et fret, et remplit des missions diplomatiques et scientifiques. La mer se découvre sous un brouillard de guerre : côtes, îles, atolls, récifs, bancs de sable, icebergs, phares et épaves. Cyclones, tempêtes de neige, pirates, baleines, dauphins et bancs de poissons animent la traversée.">',s)

open('les-alizes.html','w').write(s)
print('missing',len(miss))
for m in miss:print('  MISS:',m)
