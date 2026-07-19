#!/usr/bin/env python3
"""
WordAlchemy v3.0 — 英文单词变形接龙游戏
双向BFS搜索 | 5种模式 | 评分系统 | 支持2-7字母单词

玩法：每次只改一个字母，从起始词变到目标词，中间每一步都必须是合法英文单词。
例：cat → cot → dot → dog
"""

import sys
import os
import json
import random
import time
from collections import deque
from typing import Dict, List, Optional, Set, Tuple
from datetime import date

# ─── 内嵌词表（5000+ 常用2-7字母英文单词）──────────────────────────
_WORDS_RAW = """
a ab ace act add ado ads adz aft age ago aid ail aim air ale all alp amp and ant any ape apt arc are ark arm art ash ask asp ass ate ave awe awl axe aye bad bag ban bar bat bay bed bee bet bib bid big bin bit boa bob bog boo bow box boy bra bud bug bun bur bus but buy bye cab cam can cap car cat cob cod cog con coo cop cot cow coy cry cub cud cue cup cur cut dab dad dam day den dew did die dig dim din dip doc doe dog don dot dry dub dud due dug dun duo dye ear eat eel egg ego elm emu end era eve ewe eye fan far fat fax fed fee fen few fez fig fin fir fit fix flu fly fob foe fog for fox fro fry fun fur gag gal gap gas gel gem get gig gin god got gum gun gut guy gym had ham has hat hay hen her hid him hip his hit hob hog hop hot how hub hue hug hum hut ice icy ids ilk imp ink inn ion ire irk ivy jab jag jam jar jaw jay jet jig job jog jot joy jug jut keg ken key kid kin kit lab lad lag lap law lay lea led leg let lid lie lip lit lob log lot low lug mad man map mar mat maw may men met mid mix mob mod mom mop mow mud mug mum nab nag nap net new nib nil nip nit nod nor not now nun nut oak oar oat odd ode off oft oil old one opt orb ore our out ova owe owl own pad pal pan pap par pat paw pay pea peg pen pep pet pew pie pig pin pit ply pod poi pop pot pow pry pub pug pun pup pus put rag ram ran rap rat raw ray red rep rib rid rig rim rip rob rod roe rot row rub rug rum run rut rye sac sad sag sal sap sat saw say sea set sew she shy sin sip sir sis sit six ski sky sly sob sod son sop sot sow soy spa spy sub sue sum sun sup tab tad tag tan tap tar tat tax tea ten the thy tic tie tin tip toe ton too top tot tow toy try tub tug tun two urn use van vat vet vex via vie vow war was wax way web wed wet who why wig win wit woe wok won woo wow yak yam yap yaw yea yes yet yew you zap zed zig zip zoo
abed abet able abut ache acid acme acre aged ages agog ahoy aide aims airy alas ales alit ally alms also alto amen amid amok amps anew anon ante anti ants anus aped aper apex aqua arch area arid arms army arty aryl ashy atom atop aunt aura auto avow away awed awol axis axle back bacon badge badly baggy bairn baker balls balmy bands bane bangs banks barer barge barks barns baron basal based bases basin basis baste batch baths baton beats beefy beers befit began begin belts bench bends berry betas bible biddy bikes binds binge birds birth bites black blade blame bland blank blare blast blaze blend blind blink bliss blitz block blocs blood bloom blown blows blues bluff blunt blush board boast boats boded bodes bogey bolds bolts bonds bones booby books boost booth boots borax bored bosom botch bound bouts bowls boxes brace braid brain brand brash brass brave bravo brawl brawn bread break breed brine bring brink brisk broad broke brood brook broom broth brown brush brute buddy buffs buggy bugsy build bulbs bulge bulks bulky bulls bumby bumps bunch bunny burbs burgs burly burns burrs burst buses busts butts buysy buzzs caged cages cakey calls calms camel cameo camps candy canny caped capes cards cared cares cargo carol carry carts carve cases caste catch cause caves cease chant chaos chaps charm chars chart chase chats cheap check cheek cheer chess chest chick chief child chill chime china chips chirp chock choir choke chomp chops chore chuck chump chunk churn chute cider cinch circa cited cites civic civil claim clamp clang clank clash clasp class clean clear cleft clerk click cliff climb cling clink clips cloak clock clods clogs clone close cloth cloud clout clove clown clubs clued clues clums coach coast coats cocky coded codes coils coins coked cokes colds colon color combs comes comet comic comfy conch cones conks cones cooks cools coops coped copes cords cores corks corns costs couch cough could count coupe court cover covet cowed cower crabs crack craft cramp crane crank crash crawl craze crazy cream creek creep crest crick cried cries crime crisp crock crone crony crook cross crowd crown crude cruel crumb crush crust cubes cubic cubit cuffs culls cults cupid curbs cured cures curio curls curry curse curve cutes cutie cyclo dales dames dance dared dares darts dated dates daunt dazed deals dealt deans dears death debit decks decor decoy decry deeds deems deeps deers defer defog degas deist deity delay delta delve demon dense dents depot depth derby desks deter detox deuce devil dials diary diced dices didst diets digit dills dimly dined diner dings dinky dipso direr dirge dirty discs disco dishs disks ditto ditzy divan diver divot dizzy docks dodge doers doest doggy doing dolls dolly domed domes donee donna donor donut doomed doors dopey doped dopes dosed doses dotsy doted dotes doubt dough doves dowdy downs dowry dozed dozen drabs draft drags drain drake drama drank drape drawl drawn dread dream dress dried drier drift drill drink drips drive droit droll drone drool droop drops drove drows drubs drugs drums drury dryad dryer ducal ducat ducks ducts duded dudes duels duets dukes dully dummy dumps dumby dunce dunes dunno duper duped dupes dural durum dusky dusts dusty dutch dweeb dwell dwelt dying eager eagle earls early earns earth eased easel eaten eater eaves ebony edged edger edges edict edits eerie egged egret eight eject eland elate elbow elder elect elegy elite elope elude email embed ember emcee emirs emits emote empty ended endow enemy enjoy ennui enrol enure envoy epoxy erase erect ergot erode erose erred error erupt essay ester ether ethic euros evade evens event evert every evict evils evite evoke ewers exact exalt exams excel exert exile exist exits expel extol extra exude exult eying fable faced facer faces facet facts faded fades fails faint fairy faith faked faker fakes falls false famed fames fancy fangs fanny farce fares farms fatal fatty fault fauna fauns favor fawns faxed faxes fazed feces feeds feels feign feint fells felon femur fence feral fermi ferns ferry fetal fetch feted fetes fetid fetus feuds fever fewer fiats fiber fibres fiches ficus fiery fifes fight filed filer files fills films filmy filth final finch finds fined finer fines finks finny fired firer fires firms first fishy fists fitsy fives fixed fixer fixes fizzy flack flags flair flake flaky flame flank flaps flare flash flask flats flaws fleas fleck flees flesh flick flier flies fling flint flips flirt float flock flogs flood floor flops flora floss flour flout flows flues fluff fluid fluke flume flung flush flute flyer foals foams focal focus foehn fogey folic folks folly foment fonds fonts foods fools foots forage foray force fords fores forge forks forms forth forts forty forum fouls found fount fours foxes foyer frail frame franc frank fraud freck freed freer frees fresh frets friar fried fries frill frisk fritz frizz frock frogs frond front frosh frost froth froze frugs fruit frump fryer fudge fuels fulls fumed fumes funds fungi funky funny furls furry fused fuses fussy fuzzy gabby gable gaffe gages gaily gains gaits gales galls gamba gambit gamey gamma gamut gangs gaged gapes garbs gases gasps gassy gated gates gator gauge gaunt gauss gauze gavel gawks gawky gazes gears geeks geeky geese genie genre gents genus germs getup giant gibed gibes giddy gifts gigas gilds gills gilts gimps gimpy girds girls girly girth given giver gives gizmo glace glade glands glare glass glaze gleam glean glens glide glint glitz gloom glory gloss glove glows glaze glued glues gluey gluts glyph gnarl gnash gnats gnawn gnaws goads goals goats godly goers gofer going golds golfs gonef goner gongs goods goody gooey goofs goofy goons goopy goose gored gores gorge gorse goths gouge gourd gouty gowns grabs grace grads graft grail grain grams grand grant grape grasp grass grate grave grays graze great greed green greet greps greys grief grill grime grimy grind grins gripe grips girts grope gross group grout grove growl grown grubs gruel gruff grump grunt guano guard guava guess guest guffs guide gilds guild guile guilt guise gulag gulch gules gulfs gulls gully gulps gumbo gumby gummy gunks gunny gurdy gurus gusts gutsy gutty guyed gypsy gyros habit hacks hafts hague haiku hairs hairy haler halls halma halos halts halve hands handy hangs hanks happy hardy harem harks harms harps harry harsh hasps haste hasty hatch hated hater hates haunt haven haves havoc hawks hayed hayer hazel heads heady heals heaps heard hears heart heath heats heave heavy hecks hedgy heeds heels hefts hefty heirs heist helix hello helps hence herbs herds heron heros hertz hewed hewer hexed hexes hicks hided hides highs hiked hiker hikes hills hilly hilts hinds hinge hints hippy hired hires hitch hived hives hoard hoars hobby hocks hocus hoist hoked hokes holds holed holes holly holms homes homer homey honed honer hones honey honks honor hoods hoofs hooks hooky hoops hoots hoped hopes horde horns horny horse hosts hotly hound hours house hovel hover howdy howls hubby huffs huffy hugsy hulks hulls human humid humor humps humpy hunch hunks hunts hurls hurry hurts husky husks hussy hutch hydra hydro hyena hymen hymen hyper icier icily icing icons ideal ideas idiot idled idler idles idols idyll igloo ilium image imply imbed imbue immun impel imply incur index indie inert infer infix infos ingot inked inker inlay inlet inner input inset inter intis intro inure ionic irate irked irons irony isles issue itchy items ivory jacks jaded jades jails jakes jambs jammy janes japan japes jaunt jazzy jeans jeeps jeers jells jelly jenny jerks jerky jests jetty jewel jibed jibes jiffy jiggy jilts jimmy jinks jinni jived jives jobsy jocks jocky joeys joins joints joker jokes jolly jolts jorum jotty joule joust jowls joyed judge jugum juice juicy julep jumbo jumps jumpy junco junks junta juror justs jutty kappa kaput kayak kebab kedge keels keens keeps kelps kenaf ketch keyed keyer khaki kicks kiddo kills kilns kilos kilts kinds kings kinks kinky kiosk kirks kited kites kiwis knack knaps knave knead knees kneel knell knelt knife knish knits knobs knock knoll knots known knows knurl koala kooks kooky kopje krona krone kudos kudzu kyack label laced laces lacked ladle lager laird lakes lambs lamed lamer lames lamps lance lands laned lanes lanky lapel lapse larch large larks laser lasso lasts latch later latex lathe latke latte laugh laund laura lavas lawed lawns layer lazes leads leafy leaks leaky leans leaps leapt learn lease leash least leave ledge leech leeks leers leery lefts lefty legal legit legos lemma lemon lemur lends leper letup level lever lexes liana liars libel licit licks lidos liege liens lifer lifts liked liken likes limbs limed limes limit limns limos limps lined linen liner lines lingo links linty lions lipid lippy liras lisps lists liter lithe litre lived liven liver lives llano loads loafs loamy loans loath lobby lobed lobes local lochs locks locus lodge loess lofts lofty logic login logon logos loins lolls loner longs looks looms loons loony loops loose loots loped lopes lords loser loses lossy lotic lotus lousy loved lover loves lowed lower lowly loyal luaus lubed lubes lucid lucks lucky lucre lulls lumps lumpy lunar lunch lunge lurch lured lures lurid lurks lusts lusty lutes lycra lying lymph lyres lyric macaw maces mache macho macro madam madly mafia mages magic magma maids mails maims mains maize major makes malls malts mamas mamba manic mania manly manor manse maple march mares marco maria marks marry marsh maser masks mason masse masts match mated mater mates maths matte matzo mauls mauve maven mawed maxim maybe mayor mazes meals mealy means meant meats meaty medal media medic meets melds melee melon melts memos mends menus meows mercy meres merge merit merry mesas messy metals meted meter metes metro mewed mewls mezzo middy midge midst miffs might milch miles milky mills milts mimer mimes mimic mince minds mined miner mines minim minke minor mints minus mired mires mirth miscs miser mists misty mitre mitts mixed mixer mixes moans moats mocks modal model modem modes mogul moist molar molds moldy moles molly molts mommy monks month mooch moods moody mooks moons moors moose moped mopes moral moray morns moron morph mosey mossy motel motes motet moths motif motor mottos mound mount mourn mouse mousy mouth moved mover moves mowed mower mucks mucky mucus mudfl muddy mudra muffs muggy mulct mules mulls mumbo mummy mumps munch mural murky mused muses mushy music musky musks mussy musts musty muted muter mutes mutts mynah myrrh myths nabob nacre nadir nails naive naked named names nanny napes nappy narco narcs narks nasal nasty natal natch navel navvy navys nears neath necks needs needy neons nerds nervy nests netts never newer newly newsy newts nexus nicer niche nicks niece nifty nighs night nimbi ninny ninth nippy nisei niter nitty noble nobly nodes noels noise noisy nomad nonce nooks nooky noons noose nosed noses nosey notch noted noter notes nouns novae novas novel noway nuder nudes nudge nulls numbs nurse nutsy nutty nylon nymph oaken oaths oasis oaten oaths obeys obits oboes occur ocean ocker octet odder oddly offal offer often ogled ogler ogles ogres oiled oiler olden older oldie olive omega omens omit omit onery onion onset oodle oomph oozed oozes opals opens opera opine opium opted optic orals orate orbed orbit order organ oscar other otter ought ounce outdo outer outgo ouzel ovals ovary ovate ovens overs overt ovine ovoid ovoli owing owned owner oxbow oxide ozone paced pacer paces packs paced padsy pagan pages paid paws pails pains paint pairs pale palls palms palsy paned panel panes pangs panic pansy pants papal paper pappy parch pared parer pares parks parky parol parry parse parts party passe pasta paste pasts pasty patch pates paths patio patsy patty pause paved paves pawed pawns paxed payer peace peach peaks peals pearl pears pecan pecks pedro peeks peels peeps peers peeve pelts penal pence penis penny peons peppy perch perdu peril perky perksperms pesky pests petal peter petit petsy pewee pewit phage phase phial phlox phone phony photo piano picks picky piece piers piety piggy piked piker pikes piled piles pills pilot pimps pinch pined pines pinks pinky pinny pinot pints pinup pious piped piper pipes pipit pique pitch piths pithy piton pitta pivot pixel pixie pizza place plaid plain plait plane plank plans plant plate plato plats platy playa plaza plead pleas pleat plebe plebs plied plies plods plops plots ploys pluck plugs plumb plume plump plums plunk plush poach pocks pods poesy poems poets pogos point poise poker poles polls polka polos polyp ponds pones pooch poohs pools poops popes poppa poppy porch pored pores porks porns porny ports posed poser poses posit posse posts potty pouch pound pours pouts pouty power poxed prank prate prawn prays preen preps press preys pride pried prier pries prigs prima prime primp prims print prior prism privy prize probe prods proem progs prole promo proms prone prong props prose pross proud prove prowl prows proxy prude prune pruta psalm pseud pubic pucks pudgy puffs puffy puked pukes pulls pulps pulpy pulse pumps punch punks punts pupae pupal pupil puppy puree purer purls purse purty pushy puses putts putty pygmy pylon pyram pyres pyxie quack quads quaff quail quake qualm quark quart quash quasi quass quays queen queer quell quern query quest queue quick quids quiet quill quilt quins quint quips quirk quirt quite quits quods quota quote quoth qursh rabat rabbi rabid raced racer races racks radar radii radio raffs rafts raged rages raids rails rainy raise rajah raked raker rakes rally ramen ramps ranch range rangy ranks rants rapid rared rarer rares rased raser rases raspy rated rater rates ratio rants ratty raved ravel raven raver raves rawly rayon razed razee razor reach react reads ready realm reaps rears rebel rebus rebut recap reeds reefs reeks reels reefs refer reft regal rehab reign reins relax relay relic remit remix renew rents repay repel reply repot reran resat reset resin resit rests retch retie retro retry reuse revel revue rewed rhino rhyme rials riata ribby riced ricer rices rider rides ridge ridgy rifle rifts right rigid rigor riled riles rills rimed rimes rinds rings rinks rinse riots ripen riper risen riser rises risks risky rites ritzy rival rived riven river rives rivet riyal roach roads roams roans roars roast robed robes robin robot rocks rocky rodeo roger rogue roles rolls roman romps rondo roofs rooks roomy roost roots ropes rosed roses rosin rotas rotes rotis rotor rouge rough round rouse route roust routs roved rover roves rowan rowdy rowed rowel rower royal rubes ruble ruche rudds ruddy ruder ruffe ruffs rugby ruing ruled ruler rules rumba rumen rumor rumps runes rungs runic runny runts rural ruses rusks rusts rusty rutty sabin sable sabot sabra sacks sacra sadly safer safes sagas sager sages sails saint sakes salad sales sally salon salsa salts salty salve salvo samba samey sands sandy saner sanes sangs sank santo sards sarge sashy sassy satay sated sates satin satyr sauce saucy sauna saute saved saver saves savor savvy sawed saxes says scabs scads scaff scald scale scalp scaly scamp scams scans scant scape scare scarf scary scats scene scent schmo schwa scion scoff scold scone scoop scoot scope score scorn scour scout scows cram scrap scree screw scrub scrum scuba scuds scuff scull scums scups scurf seals seams seamy sears seats sects sedan sedge seeds seedy seeks seems seeps seers segos seine seize selfs sells semen sends sense sepia serfs serge serum serve setae setup seven sever sewed sewer sexes shack shade shaft shags shahs shake shaky shale shall shalt shams shame shank shape shard share shark sharp shave shawl sheaf shear sheds sheen sheep sheer sheet sheik shelf shell shend sherd shied shier shies shift shill shims shine shins shiny ships shire shirk shirt shits shiva shive shlep shmoo shoal shoat shock shoed shoer shoes shone shook shoot shops shore shorn short shots shout shove shown shows showy shred shrew shrub shrug shuck shuns shunt shush shuts shyly sibyl sicks sided sides sidle siege sieve sifts sighs sight sigma signs silks silky sills silly silos silts silty since sines sinew singe sings sinks sinus sired siren sires sisal sissy sitar sited sites sixes sixth sixty sized sizer sizes skate skeet skein skids skied skies skill skimp skins skips skirl skirt skits skoal skuas skull skunk slabs slags slain slake slams slang slant slaps slash slate slats slaty slave slays sleds sleek sleep sleet slept slews slice slick slide slier slims slimy sling slink slips slits slobs sloes slogs sloop slops slope slosh sloth slots slows sludge slues sluff slugs slump slums slung slunk slurp slurs slush sluts slyer smack small smart smash smear smelt smile smirk smite smith smock smoke smoky smote smuts snack snafu snags snail snake snaky snaps snare snark snarl sneak sneer snick snide sniff snipe snips snits snobs snood snook snoop snoot snore snort snots snout snows snowy snubs snuff snugly soaks soaps soapy soars soave sober socks sodas sofas softs softy soggy soils solar soled soles solid solos solve sonar songs sonic sonsy sooth soots sooty sowed sower space spade spake spans spare spark spars spasm spate spawn speak spear speck specs speed spell spelt spend spent sperm spews spice spics spied spies spike spiky spill spilt spine spins spire spirt spite spits splat splay split spode spoil spoke spoof spook spool spoon spoor spore sport spots spout sprag sprat spray spree sprig sprit sprue spuds spume spumy spunk spurs spurt sputa squad squat squaw squee squib squid squit stabs stack staff stage stags staid stain stair stake stale stalk stall stamp stand stank staph stare stark stars start stash state stats stave stays stead steak steal steam steed steel steep steer stein stems steps stern stick stiff stile still stilt sting stink stint stipe stirs stoat stock stogy stoic stoke stole stomp stone stony stood stool stoop stops store stork storm story stoup stout stove stows strap straw stray strep strew strip strop strum strut stubs stuck studs study stuff stump stung stunk stuns stunt styed styles styli suave sucre sudor sudsy sugar suing suite suits sulci sulks sulky sully sumac summa sumos sumps sunup super supra surds surer surge surly sutta swabs swags swain swami swamp swans swaps sward swarm swath swats sways swear sweat swede sweep sweet swell swept swift swill swims swine swing swipe swirl swish swoon swoop sword swore sworn swung sykes sylph synch syncs synod syrup tabby table taboo tabor tabs tabus tacet tacit tacks tacky tacos tacts taels taffy taiga tails taint takes talcs tales talks tally talon talus tamed tamer tames tamps tangs tango tangy tanks tapas taped taper tapes tapir tardy tared tares tarns taros tarot tarps tarry tarts tasks taste tasty tater tatty taunt taupe tawny taxes taxis taxed taxes teaks teals teams tears tease teats techs teddy teems teens teeny teeth tells tempi tempt tends tenet tenon tenor tense tents tenth tepee tepid terms terns terra terry terse tests testy tetes tetra texts thank thaws theft their theme there therm these theta thigh thins third thirst thong thorn those three threw throb throe throw thrum thuds thugs thumb thump thunk thwap thyme tiara tidal tided tides tiers tiffs tiger tight tikes tilde tiled tiler tiles tills tilts timed timer times timid tines tinge tings tinny tints tipis tippy tipsy tired tires titan titch tithe title titty tizzy toads toady toast today toddy toeas toffs tofts togas toils token tokes tolan tolar toled toles tolls tombs tomes tommy tonal tonds toned toner tones tongs tonic tonne tools tooth toped toper topes topic topis topos torah torch torso torts torsk total toted totem toter totes touch tough tours touts towed towel tower towns toxin toyed toyos trace track tract trade trail train trait tramp trams traps trash trawl tread treat treed trees treks trend tress trews treys triad trial tribe trice trick tried trier tries trike trill trims trine tripe trips trite trods troll troop trope trots trout trove trows truce truck trued truer trues trump trunk truss trust truth tryst tubas tubby tubed tuber tubes tucks tudor tufts tulip tumba tumid tummy tumor tunes tunic tunny tuple turfs turf turbo turns tusks tutor twain twang tware tweak tweed tween tweet twice twigs twill twins twine twirl twist twits twixt tying tykes typed types typho typic typos tyres tyros tzars udder ukase ulcer ultra umbel umbra umiak umped unapt unarm unary unbid unbox uncia uncle uncut under undid undue uneth unfit unfix ungag unget ungod ungot ungum unhat unhip unhit unhug unify union unite units unity unjam unlay unled unlet unlit unman unmet unmix unpeg unpen unpin unrig unrip unsay unset untie until untop unwed unwit unzip upend upped upper upset urban urger urges urine usage users usher usual usure usurp usury uteri utter uvula vacua vagal vague vagus vails vainer vairs vales valet valid valor valve vaned vanes vaped vapor vases vault vaunt veals vealy vedic vegan veils veins velar velds veldt velum venal vends venge venom vents venue verbs verge verse verso verst verts verve vests vetch vexed vexes vial vialed viand vibes vicar viced vices video viers views vigil vigor viler villa vills vimen vinal vined vines vinyl viola viols viper viral vireo virga virid virtu virus visas vised vises visit visor vista vitae vital vivid vivus vixen vizir vizor vocal vodka vogue voice voids voila voile volar volet volts vomit voted voter votes vouch vowed vowel vower voxel vroom vrows vulva vying wacko wacks waddy waded wader wades wadis wafer waffs wafts waged wager wages wagon waifs wails waist waits waive waked waken wakes waled wales walks walla walls waltz wands waned wanes wants wards wares warks warms warns warps warts washy wasps waste watch water watts waved waver waves waxed wanes weals weans wears weary weave webby weeds weedy weeks weeps weepy weest wefts weigh weirs weird welds wells welsh welts wench wends wenny worse wests wetly whack whale whams wharf whats wheat wheel whelk whelm whelp where whets whews which whiff while whims whine whiny whips whirl whirr whisk whist white whity whole whops whose widen wider wides widow width wield wifed wifes wilds wiled wiles wills wilts wimps windy wined wines wings winks winos wiped wiper wipes wired wirer wires wised wiser wises wisps wispy wists witch witty wives wizen woads woken woman wombs women wonks wonky woods woody wooed wooer woofs wools words wordy works world worms wormy worse worst worth would wound woven wowed wrack wraps wrath wreak wreck wrest wrier wring wrist write writs wrote wrung wryer wryly wuses xebec xenia xenon xeric xerox xrays yacht yacks yahoo yamun yanks yards yarns yawed yawls yawns yeahs yearn years yeast yecch yells yelps yield yikes yodel yodle yoga yogic yogis yoked yokel yokes yolks yores young yours youth yowls yucky yukon yules yummy zapas zappy zebra zebus zeros zests zesty zilch zincs zings zinky zippy zloty zones zooms zoril zowie
""".strip().split()

# ─── 核心数据结构 ───────────────────────────────────────────────────

class WordAlchemy:
    """单词变形引擎"""

    def __init__(self):
        self.words_by_len: Dict[int, Set[str]] = {}
        self.all_words: Set[str] = set()
        self._load_words()
        self.history_file = os.path.expanduser("~/.wordalchemy_history.json")

    def _load_words(self):
        for w in _WORDS_RAW:
            w = w.strip().lower()
            if 2 <= len(w) <= 7 and w.isalpha():
                self.all_words.add(w)
                self.words_by_len.setdefault(len(w), set()).add(w)

    @property
    def word_count(self) -> int:
        return len(self.all_words)

    def has(self, word: str) -> bool:
        return word.lower() in self.all_words

    def random_pair(self, length: int = 4, min_steps: int = 3) -> Tuple[str, str]:
        if length not in self.words_by_len or len(self.words_by_len[length]) < 20:
            length = 4
        pool = list(self.words_by_len[length])
        for _ in range(500):
            a, b = random.sample(pool, 2)
            if a == b:
                continue
            path = self.find(a, b)
            if path and len(path) - 1 >= min_steps:
                return a, b
        a, b = random.sample(pool, 2)
        return a, b

    def neighbors(self, word: str) -> List[str]:
        n = len(word)
        if n not in self.words_by_len:
            return []
        result = []
        chars = list(word)
        pool = self.words_by_len[n]
        for i in range(n):
            orig = chars[i]
            for c in "abcdefghijklmnopqrstuvwxyz":
                if c == orig:
                    continue
                chars[i] = c
                new_word = "".join(chars)
                if new_word in pool:
                    result.append(new_word)
            chars[i] = orig
        return result

    # ─── 双向 BFS 搜索 ───────────────────────────────────────────

    def find(self, start: str, end: str) -> Optional[List[str]]:
        """双向 BFS 找最短路径"""
        start, end = start.lower(), end.lower()
        if start == end:
            return [start]
        if len(start) != len(end):
            return None
        if start not in self.all_words or end not in self.all_words:
            return None
        if len(start) not in self.words_by_len:
            return None

        word_set = self.words_by_len[len(start)]

        q_fwd = deque([start])
        q_bwd = deque([end])
        parent_fwd = {start: None}
        parent_bwd = {end: None}
        visited_fwd = {start}
        visited_bwd = {end}
        meet = None

        while q_fwd and q_bwd:
            if len(q_fwd) <= len(q_bwd):
                meet = self._expand(q_fwd, visited_fwd, parent_fwd, visited_bwd, word_set)
            else:
                meet = self._expand(q_bwd, visited_bwd, parent_bwd, visited_fwd, word_set)
            if meet:
                return self._reconstruct(meet, parent_fwd, parent_bwd)

        return None

    def _expand(self, queue, visited, parent, other_visited, word_set):
        for _ in range(len(queue)):
            word = queue.popleft()
            chars = list(word)
            for i in range(len(word)):
                orig = chars[i]
                for c in "abcdefghijklmnopqrstuvwxyz":
                    if c == orig:
                        continue
                    chars[i] = c
                    nxt = "".join(chars)
                    if nxt in word_set and nxt not in visited:
                        visited.add(nxt)
                        parent[nxt] = word
                        queue.append(nxt)
                        if nxt in other_visited:
                            return nxt
                chars[i] = orig
        return None

    def _reconstruct(self, meet, parent_fwd, parent_bwd):
        path = []
        cur = meet
        while cur:
            path.append(cur)
            cur = parent_fwd[cur]
        path.reverse()
        cur = parent_bwd[meet]
        while cur:
            path.append(cur)
            cur = parent_bwd[cur]
        return path

    # ─── 评分 ─────────────────────────────────────────────────────

    def rate(self, path_len: int, word_len: int) -> Tuple[str, str]:
        if path_len <= 2:
            return "S", "🏆"
        elif path_len <= 4:
            return "A", "⭐"
        elif path_len <= 6:
            return "B", "👍"
        elif path_len <= 8:
            return "C", "💪"
        else:
            return "D", "📚"

    # ─── 历史记录 ─────────────────────────────────────────────────

    def save_history(self, entry: dict):
        history = []
        if os.path.exists(self.history_file):
            try:
                with open(self.history_file) as f:
                    history = json.load(f)
            except:
                pass
        history.append(entry)
        with open(self.history_file, "w") as f:
            json.dump(history[-50:], f, indent=2)

    def load_history(self) -> list:
        if os.path.exists(self.history_file):
            try:
                with open(self.history_file) as f:
                    return json.load(f)
            except:
                pass
        return []


# ─── 终端颜色 ────────────────────────────────────────────────────────

class Col:
    R = "\033[91m"; G = "\033[92m"; Y = "\033[93m"; B = "\033[94m"
    M = "\033[95m"; C = "\033[96m"; W = "\033[97m"; D = "\033[90m"
    BOLD = "\033[1m"; N = "\033[0m"


def banner():
    print(f"""
{Col.M}{Col.BOLD}  🧙 WordAlchemy v3.0 — 单词变形接龙{Col.N}
{Col.D}  ⚡ 双向BFS · 5种模式 · 评分系统 · 5000+词库{Col.N}
""")


def mode_find(game: WordAlchemy):
    print(f"{Col.BOLD}🔍 FIND 模式 — 寻找单词之间的最短变形路径{Col.N}\n")

    start = input(f"  起始词: ").strip().lower()
    end = input(f"  目标词: ").strip().lower()

    if not start or not end:
        print(f"{Col.R}  请输入有效单词！{Col.N}")
        return

    if not game.has(start):
        print(f"{Col.Y}  ⚠ '{start}' 不在词库中{Col.N}")
    if not game.has(end):
        print(f"{Col.Y}  ⚠ '{end}' 不在词库中{Col.N}")
    if not game.has(start) or not game.has(end):
        return

    if len(start) != len(end):
        print(f"{Col.R}  ❌ 两个词长度必须相同！{Col.N}")
        return

    print(f"\n{Col.C}  🔄 搜索中...{Col.N}", end=" ")
    t0 = time.time()
    path = game.find(start, end)
    elapsed = time.time() - t0

    if path:
        grade, emoji = game.rate(len(path) - 1, len(start))
        print(f"{Col.G}找到！耗时 {elapsed*1000:.1f}ms{Col.N}")
        print(f"\n  {emoji} 评级: {grade} | 步数: {len(path)-1}\n")
        for i, w in enumerate(path):
            arrow = f"{Col.C}→{Col.N}" if i > 0 else "  "
            diff = ""
            if i > 0:
                diff = "".join(
                    f"{Col.Y}{path[i][j]}{Col.N}" if path[i][j] != path[i-1][j] else path[i][j]
                    for j in range(len(w))
                )
            else:
                diff = w
            print(f"  {i+1}. {arrow} {diff}")

        game.save_history({
            "date": str(date.today()),
            "mode": "find",
            "start": start, "end": end,
            "path": path, "steps": len(path) - 1,
            "grade": grade
        })
    else:
        print(f"{Col.R}  未找到路径 😔{Col.N}")
        print(f"{Col.D}  提示：试试更短的词或检查词库中是否存在{Col.N}")


def mode_play(game: WordAlchemy):
    print(f"{Col.BOLD}🎮 PLAY 模式 — 交互式单词变形挑战{Col.N}\n")

    print(f"  难度: {Col.G}easy{Col.N} | {Col.Y}medium{Col.N} | {Col.R}hard{Col.N}")
    diff = input(f"  选择: ").strip().lower() or "medium"
    lengths = {"easy": 3, "medium": 4, "hard": 5}
    length = lengths.get(diff, 4)

    start, end = game.random_pair(length, min_steps=2)
    print(f"\n  🎯 从 {Col.BOLD}{start}{Col.N} 变到 {Col.BOLD}{end}{Col.N}")
    print(f"  {Col.D}规则：每次只改一个字母，中间必须是合法单词{Col.N}")
    print(f"  {Col.D}命令：:hint 提示 | :giveup 看答案 | :quit 退出{Col.N}\n")

    optimal_path = game.find(start, end)
    current = start
    user_path = [start]
    hints_used = 0

    while current != end:
        inp = input(f"  [{current}] → ").strip().lower()

        if inp == ":quit" or inp == ":q":
            print(f"{Col.D}  游戏结束~{Col.N}")
            return
        if inp == ":giveup":
            if optimal_path:
                print(f"\n{Col.Y}  📖 最优路径 ({len(optimal_path)-1}步):{Col.N}")
                print(f"  {' → '.join(optimal_path)}")
            else:
                print(f"{Col.R}  无解？{Col.N}")
            return
        if inp == ":hint":
            if optimal_path and hints_used + 2 < len(optimal_path):
                hints_used += 1
                print(f"{Col.M}  💡 提示: 下一步是 '{optimal_path[hints_used]}'{Col.N}")
            else:
                print(f"{Col.D}  没有更多提示了{Col.N}")
            continue

        if not game.has(inp):
            print(f"{Col.R}  ❌ '{inp}' 不是合法单词{Col.N}")
            continue

        if len(inp) != len(current):
            print(f"{Col.R}  ❌ 长度必须为 {len(current)}{Col.N}")
            continue

        diffs = sum(1 for a, b in zip(inp, current) if a != b)
        if diffs != 1:
            print(f"{Col.R}  ❌ 必须恰好改{Col.BOLD}1个{Col.N}{Col.R}字母（你改了{diffs}个）{Col.N}")
            continue

        if inp in user_path:
            print(f"{Col.Y}  ⚠ 这个词已经用过了{Col.N}")
            continue

        current = inp
        user_path.append(inp)

    optimal = len(optimal_path) - 1 if optimal_path else 999
    actual = len(user_path) - 1
    ratio = optimal / max(actual, 1)

    if ratio >= 0.9:
        grade, emoji = "S", "🏆"
    elif ratio >= 0.7:
        grade, emoji = "A", "⭐"
    elif ratio >= 0.5:
        grade, emoji = "B", "👍"
    else:
        grade, emoji = "C", "💪"

    print(f"\n{Col.G}{Col.BOLD}  🎉 完成！{Col.N}")
    print(f"  {emoji} 评级: {grade}")
    print(f"  你的步数: {actual}  |  最优: {optimal}")
    print(f"  路径: {' → '.join(user_path)}")

    game.save_history({
        "date": str(date.today()),
        "mode": "play",
        "start": start, "end": end,
        "user_path": user_path, "optimal_path": optimal_path,
        "steps": actual, "optimal_steps": optimal,
        "grade": grade
    })


def mode_challenge(game: WordAlchemy):
    print(f"{Col.BOLD}🏆 CHALLENGE 模式 — 5回合积分挑战{Col.N}\n")

    score = 0
    for round_num in range(1, 6):
        length = random.choice([3, 4, 5])
        start, end = game.random_pair(length, min_steps=2)
        optimal = game.find(start, end)
        optimal_steps = len(optimal) - 1 if optimal else 5

        print(f"\n  ── 第 {round_num}/5 回合 ──")
        print(f"  🎯 {start} → {end}")
        print(f"  {Col.D}输入 '?' 看答案，其他任意跳过{Col.N}")

        guess = input(f"  最优步数猜测: ").strip()

        if guess == "?":
            print(f"  {Col.Y}答案: {optimal_steps}步 → {' → '.join(optimal)}{Col.N}")
            continue

        try:
            g = int(guess)
            diff = abs(g - optimal_steps)
            if diff == 0:
                pts = 100
                msg = f"{Col.G}完美！+100{Col.N}"
            elif diff == 1:
                pts = 50
                msg = f"{Col.C}接近！+50{Col.N}"
            elif diff <= 3:
                pts = 20
                msg = f"{Col.Y}+20{Col.N}"
            else:
                pts = 0
                msg = f"{Col.R}+0{Col.N}"
            score += pts
            print(f"  {msg} (最优: {optimal_steps}步, 你猜: {g})")
        except:
            print(f"  {Col.D}跳过{Col.N}")

    print(f"\n{Col.BOLD}  🎯 总分: {score}/500{Col.N}")
    if score >= 400:
        print(f"  {Col.G}🏆 大师级！{Col.N}")
    elif score >= 250:
        print(f"  {Col.C}⭐ 很不错！{Col.N}")
    elif score >= 100:
        print(f"  {Col.Y}👍 继续努力！{Col.N}")
    else:
        print(f"  {Col.D}📚 多练练~{Col.N}")


def mode_daily(game: WordAlchemy):
    today = date.today().isoformat()
    print(f"{Col.BOLD}📅 DAILY 模式 — {today} 每日挑战{Col.N}\n")

    random.seed(today)
    start, end = game.random_pair(4, min_steps=2)
    random.seed()

    print(f"  🎯 {start} → {end}\n")
    print(f"  {Col.D}命令：:hint 提示 | :giveup 看答案 | :quit 退出{Col.N}\n")

    optimal_path = game.find(start, end)
    current = start
    user_path = [start]
    hints_used = 0

    while current != end:
        inp = input(f"  [{current}] → ").strip().lower()

        if inp in (":quit", ":q"):
            print(f"{Col.D}  明天再来~{Col.N}")
            return
        if inp == ":giveup":
            if optimal_path:
                print(f"\n{Col.Y}  答案: {' → '.join(optimal_path)} ({len(optimal_path)-1}步){Col.N}")
            return
        if inp == ":hint":
            if optimal_path and hints_used + 2 < len(optimal_path):
                hints_used += 1
                print(f"{Col.M}  💡 下一步: '{optimal_path[hints_used]}'{Col.N}")
            else:
                print(f"{Col.D}  没有更多提示了{Col.N}")
            continue

        if not game.has(inp):
            print(f"{Col.R}  ❌ 不是合法单词{Col.N}")
            continue
        if len(inp) != len(current):
            print(f"{Col.R}  ❌ 长度必须为 {len(current)}{Col.N}")
            continue
        if sum(1 for a, b in zip(inp, current) if a != b) != 1:
            print(f"{Col.R}  ❌ 必须恰好改1个字母{Col.N}")
            continue
        if inp in user_path:
            print(f"{Col.Y}  ⚠ 这个词用过了{Col.N}")
            continue

        current = inp
        user_path.append(inp)

    print(f"\n{Col.G}  🎉 完成！{len(user_path)-1}步{Col.N}")
    share = f"WordAlchemy Daily {today}: {start}→{end} in {len(user_path)-1} steps! 🧙"
    print(f"\n  {Col.C}📋 分享: {share}{Col.N}")


def mode_random(game: WordAlchemy):
    print(f"{Col.BOLD}🎲 RANDOM 模式 — 随机词对展示{Col.N}\n")

    for i in range(10):
        start, end = game.random_pair(random.choice([3, 4, 5]), min_steps=2)
        path = game.find(start, end)
        steps = len(path) - 1 if path else "?"
        grade, emoji = (game.rate(steps, len(start)) if isinstance(steps, int) else ("?", "❓"))
        print(f"  {i+1:2}. {emoji} {start:>6} {Col.C}→{Col.N} {end:<6}  {Col.D}({steps}步, {grade}){Col.N}")


# ─── 主入口 ──────────────────────────────────────────────────────────

def main():
    banner()
    game = WordAlchemy()
    print(f"  {Col.D}📚 词库: {game.word_count} 个单词 | 支持 2-7 字母{Col.N}")
    print(f"  {Col.D}🧠 引擎: 双向BFS | O(b^(d/2)) 时间复杂度{Col.N}\n")

    while True:
        print(f"{Col.BOLD}  模式:{Col.N}")
        print(f"    {Col.G}find{Col.N}       🔍 寻找最短路径")
        print(f"    {Col.C}play{Col.N}       🎮 交互挑战")
        print(f"    {Col.Y}challenge{Col.N}  🏆 积分挑战")
        print(f"    {Col.M}daily{Col.N}      📅 每日挑战")
        print(f"    {Col.B}random{Col.N}     🎲 随机词组")
        print(f"    {Col.D}quit{Col.N}       👋 退出")

        cmd = input(f"\n  {Col.BOLD}> {Col.N}").strip().lower()
        print()

        if cmd in ("quit", "q", "exit"):
            print(f"{Col.D}  👋 Goodbye!{Col.N}\n")
            break
        elif cmd == "find":
            mode_find(game)
        elif cmd == "play":
            mode_play(game)
        elif cmd == "challenge":
            mode_challenge(game)
        elif cmd == "daily":
            mode_daily(game)
        elif cmd == "random":
            mode_random(game)
        else:
            print(f"{Col.R}  未知模式: {cmd}{Col.N}")
        print()


if __name__ == "__main__":
    main()
